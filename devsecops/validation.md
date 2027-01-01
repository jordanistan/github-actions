# DevSecOps library validation record

Snapshot: 2027-01-01. Scope: new reusable workflow definitions, examples and policy tests, not the 80 archived workflows.

| Check | Result | Evidence |
| --- | --- | --- |
| Static contract unit tests | PASS | 8 unittest cases, including multiple positive/negative guard inputs |
| Third-party actions pinned | PASS | Upstream Git tag refs resolved to full commit SHA; `action-pins.json` and pin contract test |
| Callable-only workflows | PASS | 10 YAML files parse; only `workflow_call`; no automatic triggers |
| Bash syntax | PASS | Every inline script passed `bash -n` |
| Least privilege / release guard | PASS | Scan-only job has package-read permission; sign requires tag push, opt-in, digest and successful scan |
| Negative paths | PASS | Missing/absolute/traversal/symlink/newline inputs rejected |
| DAST and signing guards | PASS | Alternate/mutable scanner refs, bad ports, PR/branch signing, malformed digests and unapproved signing rejected |
| GitHub Actions semantic lint / remote execution | NOT RUN | actionlint and a live runner were not available locally; no CI job initiated |
| Scanner positives and negatives | NOT RUN | No external tools installed or scanner services called in the staging environment |
| Registry signing / verification | NOT RUN | No registry writes or OIDC tokens requested |

## Sandbox acceptance checks (before production adoption)

1. Call the pinned Python gate from a disposable GitHub repository using a complete hash-locked requirements list. Verify all three jobs pass for a clean fixture; then introduce an insecure Python code pattern and a known vulnerable dependency into separate test commits. Confirm the applicable gate fails and the corresponding report persists. Confirm a missing lock fails, and check SBOM components against the lock.
2. Build a small reviewed container fixture. Verify scan/SBOM reports plus a high/critical vulnerable fixture's failing result. Check Terraform formatting, a known misconfiguration, optional validate against a committed lock, and passing variants.
3. Supply a reviewed official ZAP image digest and a simple local HTTP fixture. Confirm no public target or external network is used, reports are persisted, findings gate the workflow, and error/startup/timeout paths fail. Check false positives and explicit warning treatment.
4. With an authorized sandbox GHCR package, publish a reviewed image, manually arrange a protected tag-push caller, and verify a vulnerable digest never reaches signing. Test a clean digest, confirm its signature against the independently reviewed workflow identity and issuer, and confirm the exact digest in the evidence. Signing is a separate authorization and registry change.
5. Run CodeQL and dependency review in an eligible repository; configure required check/ruleset behavior. Test the caller's token limits and fork-PR behavior.

**Readiness: conditional.** Local static and guard results support review and controlled smoke testing; no claim of end-to-end workflow or tool execution is made. Merge and pilot only after human review. Keep caller repos pinned to an approved commit; rollback by restoring their prior workflow ref, or by reverting the library change without altering historical archives.
