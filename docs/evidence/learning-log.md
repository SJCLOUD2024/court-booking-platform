# Learning Log (S16)

| Date | What I learned | Source | How I applied it | Shared with others? |
|------|----------------|--------|------------------|---------------------|
| 2026-12-15 | Trunk-based development and short-lived branches reduce merge conflicts | Atlassian / trunkbaseddevelopment.com | Created branch naming convention (`feat/`, `fix/`, `chore/` …) and work on one branch per change | |
| 2026-12-15 | Conventional Commits standard for commit messages | conventionalcommits.org | All commits use `type: description` so TDD cycles are visible in history | |
| 2026-12-15 | GitHub rulesets (newer replacement for branch protection rules); "Require linear history" blocks merge commits | GitHub Docs | Created `protect-main` ruleset; kept merge commits to preserve TDD evidence | |
| 2026-12-15 | Shift-left security: enabling Dependabot, secret scanning and push protection before any code exists | GitHub Docs | Enabled all free security features; added `SECURITY.md` | |
