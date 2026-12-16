# Debugging & Problem-Solving Log (S11)

Each entry follows a systematic approach: observe → hypothesise → test → conclude → prevent.

---

## Template (copy for each new issue)

### Issue: <short title> — <date>
- **Symptom (what I observed):**
- **Hypothesis 1:** … **Test:** … **Result:** confirmed / ruled out
- **Hypothesis 2:** … **Test:** … **Result:** confirmed / ruled out
- **Root cause:**
- **Fix:**
- **Prevention (so it doesn't happen again):**
- **Evidence:** screenshot / commit link

---

## Entries

### Issue: Verifying that `main` cannot be changed without a PR — 2026-12-15
- **Symptom (what I observed):** After creating the `protect-main` ruleset, I needed to confirm it was actually enforced rather than assume it was.
- **Hypothesis 1:** The ruleset blocks direct pushes to `main`. **Test:** Created an empty commit on local `main` (`git commit --allow-empty`) and ran `git push`. **Result:** Confirmed: push rejected with `GH013: Repository rule violations found`.
- **Root cause:** N/A (verification test).
- **Fix:** Reset local `main` to match GitHub with `git reset --hard origin/main`.
- **Prevention:** Ruleset bypass list is empty, so the rule applies to everyone including the repo owner.
- **Evidence:** `19-direct-push-rejected-S15-S9.png`
