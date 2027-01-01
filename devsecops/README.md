# Central DevSecOps workflow library

This is a reusable, versioned security baseline for the repositories that call it. The historical workflow collection under [workflows/](../workflows/README.md) is unchanged. Unlike those archived copies, the workflow definitions under [.github/workflows/](../.github/workflows/) are callable; none has a direct push, pull request, schedule or manual trigger. They run only when another workflow deliberately calls them.

## Pipeline catalog

| Reusable workflow | Purpose | Gate / output |
| --- | --- | --- |
| [python-security.yml](../.github/workflows/python-security.yml) | Run Python SAST, dependency audit and SBOM as independent jobs | All three jobs must succeed |
| [python-sast.yml](../.github/workflows/python-sast.yml) | Bandit 1.9.4 static analysis | Fails on medium/high findings; JSON evidence |
| [python-dependency-audit.yml](../.github/workflows/python-dependency-audit.yml) | pip-audit 2.10.1 against a complete hashed lock | Fails on any reported vulnerability or audit error; JSON evidence |
| [python-sbom.yml](../.github/workflows/python-sbom.yml) | CycloneDX Python 9.0.2 requirements SBOM | Validated, reproducible CycloneDX JSON |
| [codeql-python.yml](../.github/workflows/codeql-python.yml) | CodeQL Python code scanning | Uploads SARIF findings; configure code-scanning protection rules separately |
| [dependency-review.yml](../.github/workflows/dependency-review.yml) | GitHub dependency change review on pull requests | Fails on high/critical vulnerable dependency changes |
| [container-security.yml](../.github/workflows/container-security.yml) | Build without pushing, scan with Trivy 0.70.0 | High/critical vulnerabilities fail, including unfixed; JSON and CycloneDX SBOM |
| [terraform-security.yml](../.github/workflows/terraform-security.yml) | Terraform format, optional backend-disabled validate, Trivy IaC | Formatting and high/critical config findings fail; JSON evidence |
| [dast-zap.yml](../.github/workflows/dast-zap.yml) | Bounded passive ZAP baseline for a disposable local app | JSON/HTML; warnings and failures block by default |
| [sign-ghcr-image.yml](../.github/workflows/sign-ghcr-image.yml) | Rescan the published digest, then keyless Cosign signing for tag releases | High/critical vulnerabilities block signing; signature added to GHCR; report retained |

## Start here: Python

1. Review and merge the library changes, then copy the approved, full 40-character commit SHA from the library. Do **not** pin consumers to an unreviewed mutable branch or tag.
2. Copy [python-pr.yml.example](examples/python-pr.yml.example) into the caller repository as `.github/workflows/security.yml`. Replace `PINNED_LIBRARY_COMMIT_SHA` in every `uses:` reference with that reviewed SHA.
3. Generate a complete, reviewed transitive Python lock (for example using `pip-compile --generate-hashes --output-file=requirements.lock requirements.in` in a trusted development environment). Commit the lock without credentials or private index tokens; configure the caller's `requirements_file` to match it. The default file name is `requirements.txt`, but the default format still requires exact pins and hashes. The audit intentionally disables dependency resolution and does not install project dependencies. It validates hash presence, **not** downloaded wheel bytes; a trusted lock-generation and package-install process is still needed.
4. Open a test PR in a disposable caller repository. Verify all three gate jobs, download evidence, and make the passing checks mandatory via branch protection/rulesets before applying the workflow to production repositories.

Example consumer job:

```yaml
jobs:
  security:
    permissions:
      contents: read
    uses: jordanistan/github-actions/.github/workflows/python-security.yml@PINNED_LIBRARY_COMMIT_SHA
    with:
      python_version: '3.12'
      source_path: .
      requirements_file: requirements.lock
```

Use the other [caller examples](examples/) for container, Terraform, DAST, CodeQL and dependency review. They have the extension `.yml.example`; they are intentionally not executable here. No caller repository is changed by adding this library.

## Operating boundaries

- GitHub-hosted Ubuntu 24.04 jobs have explicit timeouts and least-privilege permissions. Caller permission ceilings and organizational Actions settings still apply. Do not run untrusted PR builds on a privileged self-hosted runner; use `pull_request`, **not** `pull_request_target`, for untrusted source. No caller secrets are inherited or passed. Checkout does not retain its credentials.
- External actions use full upstream commit SHAs resolved from their release refs; see [action-pins.json](action-pins.json). Python tooling and Terraform/Trivy versions are explicitly selected. Package transitive dependencies, Dockerfile base images, vulnerability databases, GitHub runner images, and external tool services may change; this is **not** a fully hermetic build. Review updates and scanner advisories before changing pins. The scanner tools do not substitute for reviewing untrusted third-party actions.
- Python SBOM coverage is limited to the requirements file supplied, not the observed running environment or a guarantee of transitive completeness. Use a complete platform-specific lock, and produce per-platform evidence when dependencies vary.
- CodeQL and GitHub dependency review require the relevant repository features; private repositories may need GitHub Advanced Security entitlements. CodeQL analysis uploads findings and does not itself fail on alert severity. Configure protection rules for the desired code-scanning thresholds.
- Docker workflows build caller source in ephemeral hosted jobs, which can execute build scripts and download dependencies. Keep builds free of credentials and control Dockerfile/base-image trust. Container scanning does not push, deploy, or run application images. Reports may include internal paths and findings; do not publish caller artifacts publicly. Default report retention is 14 days. Use a unique `artifact_prefix` for repeated calls within the same run.
- Terraform does not plan, apply, contact a state backend or use cloud credentials. Optional `validate_module: true` downloads declared providers/modules and needs a reviewed provider lock; static format and high/critical IaC checks are the default.
- The DAST workflow requires an official `ghcr.io/zaproxy/zaproxy@sha256:...` image digest selected and reviewed by the caller. It builds the caller Dockerfile and checks a local HTTP port (default 8080), and runs a **passive** baseline only on a Docker internal network with no externally supplied target. The app must start without external services or production secrets. Warnings fail by default; `fail_on_warning: false` is an explicit advisory decision that still fails on rule/tool failures. No production URLs, active attacks, host ports, or alternate scanner images are accepted.
- Signing makes registry writes and uses public Sigstore infrastructure and its transparency log. Treat publication of signing metadata as deliberate. Never call it from an untrusted PR; require a protected tag, gated build/publish pipeline and explicit caller opt-in. No cloud/deployment changes are part of this library.

## Release image signing

Use only for a reviewed tag-push release. A separate publisher must supply the **exact** digest of an existing caller-owned `ghcr.io/<owner>/<repository>` image. The signing workflow first pulls and gates that digest with a package-read token, then a second job verifies that the signing input matches the gated image and signs it with OIDC. It does not build or publish the image itself. Signatures are not proof of safety or provenance of the build; also verify the trusted build provenance and the expected signing identity. Example signing job to integrate **after** your existing successful publisher job:

```yaml
  sign:
    needs: publish
    permissions:
      contents: read
      packages: write
      id-token: write
    uses: jordanistan/github-actions/.github/workflows/sign-ghcr-image.yml@PINNED_LIBRARY_COMMIT_SHA
    with:
      image_digest: ${{ needs.publish.outputs.digest }}
      confirm_signing: true
```

This is a job fragment, not a complete release workflow; the publisher and its digest output are caller responsibilities. Ensure the caller's trigger is a protected tag push and the package grants authorized workflow access. Before production use, verify the result against the independently approved certificate identity (including the workflow ref) and GitHub OIDC issuer:

```bash
cosign verify --certificate-identity "$EXPECTED_SIGNER" \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  "ghcr.io/OWNER/REPOSITORY@sha256:DIGEST"
```

Never use a permissive identity regex or accept unrelated signatures.

## Validation and rollout

Run the local contracts from the repository root:

```bash
python -m pip install 'PyYAML==6.0.3'
python devsecops/tests/test_workflows.py
```

The contract tests enforce callable-only entry points, action pins, permissions, no direct expression interpolation in shell, Bash syntax, gate configuration, path traversal rejection, and invalid DAST/signing requests. These tests are not a GitHub runner or scanner integration test. See [validation.md](validation.md) for observed results and the required sandbox smoke tests before adoption.

## Upstream references

- [GitHub reusable workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations)
- [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [Bandit](https://pypi.org/project/bandit/1.9.4/)
- [pip-audit](https://github.com/pypa/pip-audit/tree/v2.10.1)
- [CycloneDX Python usage](https://cyclonedx-bom-tool.readthedocs.io/en/stable/usage.html)
- [Trivy Action](https://github.com/aquasecurity/trivy-action/tree/v0.36.0)
- [ZAP baseline scan](https://www.zaproxy.org/docs/docker/baseline-scan/)
- [Cosign](https://github.com/sigstore/cosign)
