# Workflow catalog

Snapshot of workflow files from the default branches of public repositories owned by `jordanistan`.

- Repositories with archived workflows: **24**
- Workflow source files: **80**
- Distinct source blob IDs: **78**
- Snapshot date: 2027-01-01
- Source provenance: [manifest.json](manifest.json)

These files are archival references, not active workflows. Their location outside `.github/workflows/` deliberately prevents GitHub Actions from executing them in this repository. Identical files from different repositories remain separately traceable. Private repositories, Actions secrets, run logs, artifacts, and repository-specific supporting code are not included. The snapshot is not a verification that workflows succeed, are portable, or are security-hardened.

## Browse by source repository

| Source repository | Workflows |
| --- | ---: |
| [AstroBlog](AstroBlog/) | 2 |
| [astrophotography](astrophotography/) | 6 |
| [AutoTubeGPT](AutoTubeGPT/) | 7 |
| [aws-terraform](aws-terraform/) | 3 |
| [Civic-Accountability-Toolkit](Civic-Accountability-Toolkit/) | 3 |
| [cosmic-voyage](cosmic-voyage/) | 2 |
| [dockerfiles](dockerfiles/) | 1 |
| [golotto](golotto/) | 1 |
| [heb-meal-planner](heb-meal-planner/) | 1 |
| [hugo-profile](hugo-profile/) | 1 |
| [iambirdy](iambirdy/) | 2 |
| [iamjordanrobison](iamjordanrobison/) | 3 |
| [illnetwork](illnetwork/) | 18 |
| [mochi-the-cat](mochi-the-cat/) | 1 |
| [NightOps](NightOps/) | 2 |
| [PawfectWalks](PawfectWalks/) | 4 |
| [penny-protocol](penny-protocol/) | 2 |
| [spaceghostkilla](spaceghostkilla/) | 5 |
| [starfieldstudio](starfieldstudio/) | 3 |
| [terraform-certified-course](terraform-certified-course/) | 1 |
| [Terror_Dogs-Zuul_the_Gatekeeper-and-Vinz_Clortho-the_Keymaster](Terror_Dogs-Zuul_the_Gatekeeper-and-Vinz_Clortho-the_Keymaster/) | 1 |
| [vulnerability-dashboard](vulnerability-dashboard/) | 6 |
| [web-check](web-check/) | 4 |
| [WeWitness](WeWitness/) | 1 |

## Workflow files

Review relative paths, runners, permissions, third-party action references, secret/variable references, network destinations, and trigger behavior before copying any file into an active repository.

### AstroBlog

- [astro.yml](AstroBlog/astro.yml) — [source](https://github.com/jordanistan/AstroBlog/blob/main/.github/workflows/astro.yml)
- [deploy-static-site.yml](AstroBlog/deploy-static-site.yml) — [source](https://github.com/jordanistan/AstroBlog/blob/main/.github/workflows/deploy-static-site.yml)

### astrophotography

- [codeql.yml](astrophotography/codeql.yml) — [source](https://github.com/jordanistan/astrophotography/blob/main/.github/workflows/codeql.yml)
- [docker-image.yml](astrophotography/docker-image.yml) — [source](https://github.com/jordanistan/astrophotography/blob/main/.github/workflows/docker-image.yml)
- [docker-publish.yml](astrophotography/docker-publish.yml) — [source](https://github.com/jordanistan/astrophotography/blob/main/.github/workflows/docker-publish.yml)
- [mdbook.yml](astrophotography/mdbook.yml) — [source](https://github.com/jordanistan/astrophotography/blob/main/.github/workflows/mdbook.yml)
- [python-publish.yml](astrophotography/python-publish.yml) — [source](https://github.com/jordanistan/astrophotography/blob/main/.github/workflows/python-publish.yml)
- [static.yml](astrophotography/static.yml) — [source](https://github.com/jordanistan/astrophotography/blob/main/.github/workflows/static.yml)

### AutoTubeGPT

- [apisec-scan.yml](AutoTubeGPT/apisec-scan.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/apisec-scan.yml)
- [bandit.yml](AutoTubeGPT/bandit.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/bandit.yml)
- [codeql.yml](AutoTubeGPT/codeql.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/codeql.yml)
- [dependency-review.yml](AutoTubeGPT/dependency-review.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/dependency-review.yml)
- [generator-generic-ossf-slsa3-publish.yml](AutoTubeGPT/generator-generic-ossf-slsa3-publish.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/generator-generic-ossf-slsa3-publish.yml)
- [snyk-container.yml](AutoTubeGPT/snyk-container.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/snyk-container.yml)
- [snyk-security.yml](AutoTubeGPT/snyk-security.yml) — [source](https://github.com/jordanistan/AutoTubeGPT/blob/main/.github/workflows/snyk-security.yml)

### aws-terraform

- [docker-image.yml](aws-terraform/docker-image.yml) — [source](https://github.com/jordanistan/aws-terraform/blob/main/.github/workflows/docker-image.yml)
- [snyk-infrastructure.yml](aws-terraform/snyk-infrastructure.yml) — [source](https://github.com/jordanistan/aws-terraform/blob/main/.github/workflows/snyk-infrastructure.yml)
- [terraform.yml](aws-terraform/terraform.yml) — [source](https://github.com/jordanistan/aws-terraform/blob/main/.github/workflows/terraform.yml)

### Civic-Accountability-Toolkit

- [daily-pipeline.yml](Civic-Accountability-Toolkit/daily-pipeline.yml) — [source](https://github.com/jordanistan/Civic-Accountability-Toolkit/blob/main/.github/workflows/daily-pipeline.yml)
- [docs.yml](Civic-Accountability-Toolkit/docs.yml) — [source](https://github.com/jordanistan/Civic-Accountability-Toolkit/blob/main/.github/workflows/docs.yml)
- [validate.yml](Civic-Accountability-Toolkit/validate.yml) — [source](https://github.com/jordanistan/Civic-Accountability-Toolkit/blob/main/.github/workflows/validate.yml)

### cosmic-voyage

- [static.yml](cosmic-voyage/static.yml) — [source](https://github.com/jordanistan/cosmic-voyage/blob/main/.github/workflows/static.yml)
- [update-index.yml](cosmic-voyage/update-index.yml) — [source](https://github.com/jordanistan/cosmic-voyage/blob/main/.github/workflows/update-index.yml)

### dockerfiles

- [make-test.yml](dockerfiles/make-test.yml) — [source](https://github.com/jordanistan/dockerfiles/blob/master/.github/workflows/make-test.yml)

### golotto

- [ci.yml](golotto/ci.yml) — [source](https://github.com/jordanistan/golotto/blob/master/.github/workflows/ci.yml)

### heb-meal-planner

- [ci.yml](heb-meal-planner/ci.yml) — [source](https://github.com/jordanistan/heb-meal-planner/blob/main/.github/workflows/ci.yml)

### hugo-profile

- [deploy.yml](hugo-profile/deploy.yml) — [source](https://github.com/jordanistan/hugo-profile/blob/master/.github/workflows/deploy.yml)

### iambirdy

- [review-pages.yml](iambirdy/review-pages.yml) — [source](https://github.com/jordanistan/iambirdy/blob/main/.github/workflows/review-pages.yml)
- [review-security.yml](iambirdy/review-security.yml) — [source](https://github.com/jordanistan/iambirdy/blob/main/.github/workflows/review-security.yml)

### iamjordanrobison

- [live-review.yml](iamjordanrobison/live-review.yml) — [source](https://github.com/jordanistan/iamjordanrobison/blob/master/.github/workflows/live-review.yml)
- [review-pages.yml](iamjordanrobison/review-pages.yml) — [source](https://github.com/jordanistan/iamjordanrobison/blob/master/.github/workflows/review-pages.yml)
- [review-security.yml](iamjordanrobison/review-security.yml) — [source](https://github.com/jordanistan/iamjordanrobison/blob/master/.github/workflows/review-security.yml)

### illnetwork

- [automation-pilot.yml](illnetwork/automation-pilot.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/automation-pilot.yml)
- [claim-audit.yml](illnetwork/claim-audit.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/claim-audit.yml)
- [dependency-security.yml](illnetwork/dependency-security.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/dependency-security.yml)
- [health-review.yml](illnetwork/health-review.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/health-review.yml)
- [hosting-preflight.yml](illnetwork/hosting-preflight.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/hosting-preflight.yml)
- [illnetwork-brand-review.yml](illnetwork/illnetwork-brand-review.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/illnetwork-brand-review.yml)
- [illnetwork-landing.yml](illnetwork/illnetwork-landing.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/illnetwork-landing.yml)
- [learning-labs.yml](illnetwork/learning-labs.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/learning-labs.yml)
- [pawsfect-inquiry-audit.yml](illnetwork/pawsfect-inquiry-audit.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/pawsfect-inquiry-audit.yml)
- [pawsfect-launch.yml](illnetwork/pawsfect-launch.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/pawsfect-launch.yml)
- [pawsfect-public-audit.yml](illnetwork/pawsfect-public-audit.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/pawsfect-public-audit.yml)
- [pawsfect-recruiting.yml](illnetwork/pawsfect-recruiting.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/pawsfect-recruiting.yml)
- [pawsfect-rehearsal.yml](illnetwork/pawsfect-rehearsal.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/pawsfect-rehearsal.yml)
- [portfolio-pages.yml](illnetwork/portfolio-pages.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/portfolio-pages.yml)
- [portfolio-security.yml](illnetwork/portfolio-security.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/portfolio-security.yml)
- [review-availability.yml](illnetwork/review-availability.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/review-availability.yml)
- [spaceghostkilla-consulting.yml](illnetwork/spaceghostkilla-consulting.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/spaceghostkilla-consulting.yml)
- [starfield-release.yml](illnetwork/starfield-release.yml) — [source](https://github.com/jordanistan/illnetwork/blob/main/.github/workflows/starfield-release.yml)

### mochi-the-cat

- [deploy.yml](mochi-the-cat/deploy.yml) — [source](https://github.com/jordanistan/mochi-the-cat/blob/main/.github/workflows/deploy.yml)

### NightOps

- [ci.yml](NightOps/ci.yml) — [source](https://github.com/jordanistan/NightOps/blob/main/.github/workflows/ci.yml)
- [docs.yml](NightOps/docs.yml) — [source](https://github.com/jordanistan/NightOps/blob/main/.github/workflows/docs.yml)

### PawfectWalks

- [codeql.yml](PawfectWalks/codeql.yml) — [source](https://github.com/jordanistan/PawfectWalks/blob/main/.github/workflows/codeql.yml)
- [live-integrity.yml](PawfectWalks/live-integrity.yml) — [source](https://github.com/jordanistan/PawfectWalks/blob/main/.github/workflows/live-integrity.yml)
- [prelaunch-boundary.yml](PawfectWalks/prelaunch-boundary.yml) — [source](https://github.com/jordanistan/PawfectWalks/blob/main/.github/workflows/prelaunch-boundary.yml)
- [secret-scan.yml](PawfectWalks/secret-scan.yml) — [source](https://github.com/jordanistan/PawfectWalks/blob/main/.github/workflows/secret-scan.yml)

### penny-protocol

- [ci.yml](penny-protocol/ci.yml) — [source](https://github.com/jordanistan/penny-protocol/blob/main/.github/workflows/ci.yml)
- [screenshots.yml](penny-protocol/screenshots.yml) — [source](https://github.com/jordanistan/penny-protocol/blob/main/.github/workflows/screenshots.yml)

### spaceghostkilla

- [codeql.yml](spaceghostkilla/codeql.yml) — [source](https://github.com/jordanistan/spaceghostkilla/blob/main/.github/workflows/codeql.yml)
- [live-review.yml](spaceghostkilla/live-review.yml) — [source](https://github.com/jordanistan/spaceghostkilla/blob/main/.github/workflows/live-review.yml)
- [pages.yml](spaceghostkilla/pages.yml) — [source](https://github.com/jordanistan/spaceghostkilla/blob/main/.github/workflows/pages.yml)
- [secret-scan.yml](spaceghostkilla/secret-scan.yml) — [source](https://github.com/jordanistan/spaceghostkilla/blob/main/.github/workflows/secret-scan.yml)
- [site-checks.yml](spaceghostkilla/site-checks.yml) — [source](https://github.com/jordanistan/spaceghostkilla/blob/main/.github/workflows/site-checks.yml)

### starfieldstudio

- [npm-quality.yml](starfieldstudio/npm-quality.yml) — [source](https://github.com/jordanistan/starfieldstudio/blob/main/.github/workflows/npm-quality.yml)
- [review-pages.yml](starfieldstudio/review-pages.yml) — [source](https://github.com/jordanistan/starfieldstudio/blob/main/.github/workflows/review-pages.yml)
- [review-security.yml](starfieldstudio/review-security.yml) — [source](https://github.com/jordanistan/starfieldstudio/blob/main/.github/workflows/review-security.yml)

### terraform-certified-course

- [tfsec-analysis.yml](terraform-certified-course/tfsec-analysis.yml) — [source](https://github.com/jordanistan/terraform-certified-course/blob/main/.github/workflows/tfsec-analysis.yml)

### Terror_Dogs-Zuul_the_Gatekeeper-and-Vinz_Clortho-the_Keymaster

- [pylint.yml](Terror_Dogs-Zuul_the_Gatekeeper-and-Vinz_Clortho-the_Keymaster/pylint.yml) — [source](https://github.com/jordanistan/Terror_Dogs-Zuul_the_Gatekeeper-and-Vinz_Clortho-the_Keymaster/blob/main/.github/workflows/pylint.yml)

### vulnerability-dashboard

- [checkmarx-one.yml](vulnerability-dashboard/checkmarx-one.yml) — [source](https://github.com/jordanistan/vulnerability-dashboard/blob/main/.github/workflows/checkmarx-one.yml)
- [codeql.yml](vulnerability-dashboard/codeql.yml) — [source](https://github.com/jordanistan/vulnerability-dashboard/blob/main/.github/workflows/codeql.yml)
- [docker-image.yml](vulnerability-dashboard/docker-image.yml) — [source](https://github.com/jordanistan/vulnerability-dashboard/blob/main/.github/workflows/docker-image.yml)
- [docker-publish.yml](vulnerability-dashboard/docker-publish.yml) — [source](https://github.com/jordanistan/vulnerability-dashboard/blob/main/.github/workflows/docker-publish.yml)
- [mdbook.yml](vulnerability-dashboard/mdbook.yml) — [source](https://github.com/jordanistan/vulnerability-dashboard/blob/main/.github/workflows/mdbook.yml)
- [scout.yaml](vulnerability-dashboard/scout.yaml) — [source](https://github.com/jordanistan/vulnerability-dashboard/blob/main/.github/workflows/scout.yaml)

### web-check

- [credits.yml](web-check/credits.yml) — [source](https://github.com/jordanistan/web-check/blob/master/.github/workflows/credits.yml)
- [deploy-aws.yml](web-check/deploy-aws.yml) — [source](https://github.com/jordanistan/web-check/blob/master/.github/workflows/deploy-aws.yml)
- [docker.yml](web-check/docker.yml) — [source](https://github.com/jordanistan/web-check/blob/master/.github/workflows/docker.yml)
- [mirror.yml](web-check/mirror.yml) — [source](https://github.com/jordanistan/web-check/blob/master/.github/workflows/mirror.yml)

### WeWitness

- [ci.yml](WeWitness/ci.yml) — [source](https://github.com/jordanistan/WeWitness/blob/main/.github/workflows/ci.yml)

## How to reuse

1. Pick an archived workflow and review its source repository and source blob ID in `manifest.json`.
2. Review dependencies and required files, runner compatibility, permissions, and secrets. Pin trusted external actions to reviewed full commit SHAs where practical.
3. Adapt the copy for the target repository in a feature branch. Add the necessary non-secret settings and configure secrets through GitHub's protected settings where appropriate.
4. Only place the adapted workflow under `.github/workflows/` when it is ready to run. Test in a controlled environment first.
