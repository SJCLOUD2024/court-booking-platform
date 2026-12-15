# Security Policy

## Reporting a vulnerability

Please **do not** open a public issue for security problems.

Report vulnerabilities privately using GitHub's
**Security → Report a vulnerability** button on this repository.

Please include:
- a description of the issue and its potential impact
- steps to reproduce it
- any suggested fix, if you have one

You can expect an acknowledgement within 5 working days.

## Security controls in this project

| Control | Tool | Where it runs |
|---|---|---|
| Dependency vulnerability alerts & automated fixes | Dependabot | GitHub, on every push |
| Secret detection & push blocking | GitHub secret scanning / push protection | GitHub, on every push |
| Branch protection (PR required, no force-push) | GitHub rulesets | GitHub |

_This table will be extended as further controls (static analysis, container image scanning, IaC scanning, threat modelling) are added._
