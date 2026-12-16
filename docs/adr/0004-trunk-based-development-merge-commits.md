# ADR 0004: Trunk-based development with merge commits

- **Status:** Accepted
- **Date:** 2026-12-16

## Context
We need a branching approach that keeps merges small and easy, keeps `main` always deployable, and preserves a visible history of test-first development.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **GitFlow** (long-lived develop/release branches) | Structured release process | Long-lived branches drift apart, causing large, painful merges |
| **Trunk-based development** (short-lived branches off `main`) | Small, frequent merges; fewer conflicts; suits CI/CD | Unfinished features must be hidden (needs feature toggles) |

| Merge method | Effect on history |
|--------------|-------------------|
| Squash | Combines all branch commits into one, which **loses TDD test → feat → refactor evidence** |
| Rebase | Keeps commits, rewrites them onto `main` |
| **Merge commit** | Keeps every commit plus a record of the merge |

## Decision
- Use **trunk-based development**: short-lived branches named `<type>/<description>` (`feat/`, `fix/`, `test/`, `refactor/`, `docs/`, `chore/`, `ci/`), merged within a day or two.
- Use **Conventional Commits** for all commit messages.
- Allow **merge commits only**; squash and rebase merging are disabled.
- `main` is protected by the `protect-main` ruleset: PR required, no force-pushes, no deletion, no bypass.
- Unfinished work that must be merged is hidden behind **feature toggles** (see ADR 0001).

## Consequences
- ✅ Small merges with few conflicts (S20)
- ✅ TDD commit trail preserved and visible (S14)
- ✅ `main` is always in a releasable state (S15)
- ⚠️ Requires discipline to keep branches short-lived
- ⚠️ Feature toggles must be cleaned up after use
