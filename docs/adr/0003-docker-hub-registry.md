# ADR 0003: Use Docker Hub as the container registry

- **Status:** Accepted
- **Date:** 2026-12-16

## Context
GitHub Actions needs somewhere to push built container images, and the k3s cluster on EC2 needs to pull them.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **Amazon ECR** | Native to AWS; IAM-based access | Login tokens expire every 12 hours, requiring a refresh mechanism on self-managed k3s |
| **GitHub Container Registry (GHCR)** | Integrated with GitHub; free for public images | Less familiar to some teams |
| **Docker Hub** | Widely known; free public repositories; simple to use from CI and Kubernetes | Pull rate limits for anonymous users; public images |

## Decision
Use **Docker Hub** public repositories.
- CI authenticates with a **Docker Hub access token** stored as a GitHub secret, never an account password.
- The cluster pulls using an **imagePullSecret**, so pulls are authenticated and avoid anonymous rate limits.
- Images are tagged with the **git commit SHA** (not only `latest`), so every running version can be traced back to its exact source commit and rolled back if needed.

## Consequences
- ✅ Simple setup; no token-refresh mechanism needed
- ✅ Full traceability from running container → commit → pull request
- ⚠️ Images are public; acceptable because the code is already public and contains no secrets or sensitive data
- ⚠️ Access token must be rotated periodically
