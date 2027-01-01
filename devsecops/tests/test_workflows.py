"""Static contracts and isolated guard tests. No scanner, registry, or cloud calls."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
WF = ROOT / ".github" / "workflows"
FILES = {p.name: yaml.safe_load(p.read_text()) for p in WF.glob("*.yml")}
PINS = {a["repo"]: a["sha"] for a in json.loads(
    (ROOT / "devsecops/action-pins.json").read_text())["actions"]}
EXPECTED = {"python-sast.yml", "python-dependency-audit.yml", "python-sbom.yml",
            "python-security.yml", "codeql-python.yml", "dependency-review.yml",
            "container-security.yml", "terraform-security.yml", "dast-zap.yml",
            "sign-ghcr-image.yml"}

def steps(file, job=None):
    jobs = FILES[file]["jobs"]
    return [s for k, j in jobs.items() if job is None or k == job for s in j.get("steps", [])]

def named(file, prefix, job=None):
    return next(s for s in steps(file, job) if s["name"].startswith(prefix))

def run_script(script, env):
    return subprocess.run(["bash", "-e", "-o", "pipefail", "-c", script],
                          env={**os.environ, **env}, capture_output=True, text=True)

class WorkflowContracts(unittest.TestCase):
    def test_inventory_and_inert_entry_points(self):
        self.assertEqual(set(FILES), EXPECTED)
        for file, data in FILES.items():
            with self.subTest(file=file):
                self.assertEqual(set(data["on"]), {"workflow_call"})
                self.assertTrue(data["jobs"])
                self.assertNotIn("secrets", data["on"]["workflow_call"])

    def test_external_pins_local_calls_and_input_contracts(self):
        for file, data in FILES.items():
            for j in data["jobs"].values():
                if "uses" in j:
                    self.assertTrue(j["uses"].startswith("./.github/workflows/"))
                    target = j["uses"].split("/")[-1]
                    self.assertIn(target, FILES)
                    contract = FILES[target]["on"]["workflow_call"].get("inputs", {})
                    supplied = set(j.get("with", {}))
                    self.assertLessEqual(supplied, set(contract))
                    self.assertLessEqual({k for k,v in contract.items() if v.get("required")}, supplied)
                    self.assertNotIn("secrets", j)
                for s in j.get("steps", []):
                    if "uses" not in s: continue
                    name, sha = s["uses"].rsplit("@", 1)
                    repo = "/".join(name.split("/")[:2])
                    self.assertRegex(sha, r"^[0-9a-f]{40}$")
                    self.assertEqual(PINS[repo], sha)
                    if repo == "actions/checkout":
                        self.assertIs(s["with"]["persist-credentials"], False)

        for path in (ROOT / "devsecops/examples").glob("*.yml.example"):
            caller=yaml.safe_load(path.read_text())
            for job in caller["jobs"].values():
                target, ref=job["uses"].rsplit("@",1)
                self.assertEqual(ref,"PINNED_LIBRARY_COMMIT_SHA")
                file=target.split("/")[-1]
                self.assertIn(file,FILES)
                contract=FILES[file]["on"]["workflow_call"].get("inputs",{})
                supplied=set(job.get("with",{}))
                self.assertLessEqual(supplied,set(contract))
                self.assertLessEqual({k for k,v in contract.items() if v.get("required")},supplied)

    def test_permission_boundaries(self):
        for file, data in FILES.items():
            if file not in {"codeql-python.yml", "sign-ghcr-image.yml"}:
                self.assertEqual(data["permissions"], {"contents": "read"})
                for j in data["jobs"].values(): self.assertNotIn("permissions",j)
        self.assertEqual(FILES["codeql-python.yml"]["permissions"],
                         {"contents":"read","actions":"read","security-events":"write"})
        signing=FILES["sign-ghcr-image.yml"]["jobs"]
        self.assertEqual(signing["scan_digest"]["permissions"], {"contents":"read","packages":"read"})
        self.assertEqual(signing["sign"]["permissions"], {"contents":"read","packages":"write","id-token":"write"})
        self.assertEqual(signing["sign"]["needs"], "scan_digest")
        self.assertFalse(any("actions/checkout@" in s.get("uses","") for s in steps("sign-ghcr-image.yml")))

    def test_shell_scripts_parse_and_no_interpolation(self):
        for file in FILES:
            for s in steps(file):
                self.assertNotIn("continue-on-error",s)
                if "run" not in s: continue
                with self.subTest(file=file, step=s["name"]):
                    self.assertNotIn("${{",s["run"])
                    r=subprocess.run(["bash","-n"],input=s["run"],text=True,capture_output=True)
                    self.assertEqual(r.returncode,0,r.stderr)
        for data in FILES.values():
            for j in data["jobs"].values():
                if "runs-on" in j:
                    self.assertEqual(j["runs-on"],"ubuntu-24.04")
                    self.assertGreater(j["timeout-minutes"],0)

    def test_trivy_gates_and_report_requirements(self):
        for file, prefix in [("container-security.yml","Scan image"),
                             ("terraform-security.yml","Scan IaC"),
                             ("sign-ghcr-image.yml","Gate the exact digest")]:
            s=named(file,prefix)
            self.assertEqual(s["with"]["severity"],"HIGH,CRITICAL")
            self.assertEqual(s["with"]["exit-code"],"1")
            self.assertIs(s["with"]["ignore-unfixed"],False)
            self.assertIs(s["with"]["cache"],False)
            self.assertEqual(s["env"]["TRIVY_IGNOREFILE"],"/dev/null")
        self.assertIn("--strict --require-hashes --no-deps --disable-pip",
                      named("python-dependency-audit.yml","Audit pinned")["run"])
        self.assertIn("--ignore-nosec",named("python-sast.yml","Scan Python")["run"])

    def test_path_guard_accepts_relative_file_rejects_escape(self):
        s=named("python-dependency-audit.yml","Validate requirements_file")["run"]
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)/"workspace"; root.mkdir()
            (root/"requirements.txt").write_text("example==1.0\n")
            outside=Path(td)/"outside.txt"; outside.write_text("test\n")
            (root/"escape.txt").symlink_to(outside)
            base={"GITHUB_WORKSPACE":str(root),"GITHUB_OUTPUT":str(Path(td)/"output")}
            r=run_script(s,{**base,"LOCK_FILE":"requirements.txt"})
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual((Path(td)/"output").read_text(),f"lock={root/'requirements.txt'}\n")
            for bad in ["../outside.txt",str(outside),"escape.txt","missing.txt","bad\nname",""]:
                with self.subTest(bad=bad):
                    self.assertNotEqual(run_script(s,{**base,"LOCK_FILE":bad}).returncode,0)

    def test_zap_guard_rejects_external_images_mutable_tags_and_invalid_ports(self):
        script=named("dast-zap.yml","Validate scanner")["run"]
        image="ghcr.io/zaproxy/zaproxy@sha256:"+"a"*64
        self.assertEqual(run_script(script,{"ZAP_IMAGE":image,"APP_PORT":"8080"}).returncode,0)
        for image_,port in [("ghcr.io/zaproxy/zaproxy:stable","8080"),
                            ("ghcr.io/unknown/zap@sha256:"+"a"*64,"8080"),
                            (image,"0"),(image,"65536"),(image,"8080; id")]:
            with self.subTest(image=image_,port=port):
                self.assertNotEqual(run_script(script,{"ZAP_IMAGE":image_,"APP_PORT":port}).returncode,0)
        start=named("dast-zap.yml","Start app")["run"]
        scan=named("dast-zap.yml","Run bounded")["run"]
        self.assertIn("docker network create --internal",start)
        self.assertIn('http://app:$APP_PORT',scan)
        self.assertIn('test -s "$RUNNER_TEMP/zap-reports/zap.json"\ntest -s "$RUNNER_TEMP/zap-reports/zap.html"',scan)
        self.assertNotIn("target_url",FILES["dast-zap.yml"]["on"]["workflow_call"]["inputs"])

    def test_sign_guard_rejects_pr_branch_missing_opt_in_and_mutable_refs(self):
        s=named("sign-ghcr-image.yml","Require explicit","scan_digest")["run"]
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/"output"
            env={"GITHUB_EVENT_NAME":"push","GITHUB_REF_TYPE":"tag","CONFIRM_SIGNING":"true",
                 "IMAGE_DIGEST":"sha256:"+"a"*64,"GITHUB_REPOSITORY":"Jordanistan/Test",
                 "GITHUB_OUTPUT":str(out)}
            self.assertEqual(run_script(s,env).returncode,0)
            self.assertEqual(out.read_text(),"image=ghcr.io/jordanistan/test@sha256:"+"a"*64+"\n")
            for patch in [{"GITHUB_EVENT_NAME":"pull_request"},{"GITHUB_REF_TYPE":"branch"},
                          {"CONFIRM_SIGNING":"false"},{"IMAGE_DIGEST":"latest"},
                          {"IMAGE_DIGEST":"sha256:bad"},{"IMAGE_DIGEST":"sha256:"+"a"*64+"\nfoo=bar"}]:
                with self.subTest(patch=patch):
                    self.assertNotEqual(run_script(s,{**env,**patch}).returncode,0)
            gate=named("sign-ghcr-image.yml","Sign the verified","sign")["run"]
            self.assertIn('"$IMAGE" == "$GATED_IMAGE"',gate)
            self.assertIn('cosign sign --yes "$IMAGE"',gate)

if __name__ == "__main__":
    unittest.main(verbosity=2)
