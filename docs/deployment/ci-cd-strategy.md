# CI and future delivery

GitHub Actions checks pushes to main and pull requests with read-only repository permissions and time limits. The three jobs install from locks, run frontend and backend quality gates, then exercise Compose startup and browser smoke from a container-enabled runner. The container job checks development Swagger and OpenAPI through Nginx after the default startup smoke. Secrets are unnecessary. Dependabot monitors npm, uv, Docker and Actions.

```mermaid
flowchart LR
    Change["Push to main or pull request"] --> UI["Frontend lint, format, types, tests, build"]
    Change --> API["Backend lint, format, types, tests"]
    Change --> Runtime["Compose build and startup"]
    Runtime --> Smoke["Browser and API smoke with axe"]
```

npm installation includes dependency audit output. Use `npm audit --audit-level=high` from each npm project as a direct audit. Planned security gates include Gitleaks on changes, pip-audit against installed Python dependencies, Trivy for container images and a policy for findings and exceptions. Public hosting requires HTTPS and approved abuse/session controls.

GHCR publishing, release automation, Kubernetes/Helm, and production observability are future delivery capabilities. See [quality gates](../testing/quality-gates.md), [TS-06 and TS-07](../architecture/technology-stack.md) and [open risks](../decisions/open-decisions-and-risks.md).
