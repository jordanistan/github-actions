# GitHub Actions library

## Reusable DevSecOps baseline

Review the [central security pipeline library](devsecops/README.md), [caller examples](devsecops/examples/), and [validation record](devsecops/validation.md). Ten opt-in `workflow_call` definitions cover Python, container, infrastructure, DAST, dependency review, CodeQL, SBOMs and release signing. Historical workflow archives remain separate.

A central collection of archived GitHub Actions workflows and existing examples. See the [workflow catalog](workflows/README.md) for the by-repository inventory and the [provenance manifest](workflows/manifest.json) for source paths and blob IDs.

**Archive contents:** 80 workflow files from 24 public source repositories (default branch snapshot). Archives are inert outside `.github/workflows/` and do not run in this repository. The existing examples and original guide are retained below.

---

Sure, here's an example README.md file to explain how to run the Github Action:

# Docker Build and Push Github Action

This Github Action builds and pushes a Docker image to a container registry.

## Usage

To use this Github Action in your workflow, add the following code to your `.github/workflows/main.yml` file:

```yaml
name: Docker Build and Push

on:
  push:
    branches:
      - main

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
      
    - name: Login to Docker Hub
      uses: docker/login-action@v1
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
      
    - name: Build Docker image
      run: docker build -t my-dockerhub-username/my-image:latest .
      
    - name: Push Docker image
      run: docker push my-dockerhub-username/my-image:latest
```

This Github Action performs the following steps:
1. Listens for pushes to the `main` branch of the repository.
2. Sets up a job to run on an Ubuntu machine.
3. Checks out the code from the repository.
4. Logs in to the container registry (Docker Hub in this case) using the `docker/login-action` Github Action.
5. Builds the Docker image using the `docker build` command and tags it with the desired repository and tag.
6. Pushes the Docker image to the container registry using the `docker push` command.

To use this Github Action, you'll need to:
- Replace `my-dockerhub-username/my-image` with the name of your Docker image and tag.
- Set up `DOCKER_USERNAME` and `DOCKER_PASSWORD` secrets in your Github repository to authenticate with Docker Hub.

You can customize this Github Action to suit your needs, such as by using a different container registry, adding additional build steps, or triggering the action on different branches or events.

## License

This Github Action is released under the [MIT License](LICENSE).