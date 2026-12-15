# Lessons learned (real incidents, cycle #568651, Dec 2026)

1. **Leftover "Apply immediately"** in the policy (set for another test) turned a scan automation into an extra update → run invalid. Before every test: schedules not under test = None, Apply immediately off, conditions deleted.
2. **Stopped the agent before it received the new schedule** (saved 17:05, stopped 17:06) → agent still held the old time, on restart computed tomorrow, no makeup. Always `findstr` the `Next Scheduled … (T)` line first.
3. **Restarted within 5 min of T** → normal on-time run, not a missed run. Wait ≥ T+6.
4. **Changed policy while agent was stopped** → agent took the new future time on start. Never edit the policy during the "off" window.
5. **Previous job still IN_PROCESS** (interrupted by stop) completes later with "Agent went offline during software patch update. Job stopped" — wait for it before starting the next attempt; don't confuse it with the test job.
6. **TTL Info Requested (12641478)**: "Each of the steps is missing a screenshot for the actually triggered job" — log excerpts alone are not enough; every step that triggers a job needs an Activities screenshot of that job.
7. **Screenshots at 0.6 scale** produced a 909 px wide image — always scale 1 for evidence.
8. **Raw window captures** carry the orange frame + label — only composites pass.
9. **findstr on a token that also appears in JSON** (`updates`) flooded the CMD with policy JSON → use `3ppupdatetime:3pp`-style tokens.
10. **RDP focus loss**: once only the first character reached CMD and the rest opened WinRAR/Explorer windows on the VM desktop → re-click CMD before typing, verify with a zoom, close stray windows at clean-up.
11. **OS update -1001 NinjaWPM execution timeout** repeats on the VM — don't wait for it; simulate pending reboot (user-approved) and disclose it.
12. **MFA secret pasted in chat** — refuse to generate codes, advise rotating the secret.
13. Waiting: chrome `computer wait` max 10 s per action and long batches time out — use batches of ≤ 7 waits and check `date -u` between them.
14. **QA mode restart works** (`?mode=qa` → QA → Restart agent) — closer to the test text than CMD; the QA menu closes when the mouse leaves, so open it via JS click and capture before clicking the item.
15. **RDP key `shift+minus` typed `-` instead of `_`** — avoid underscores in typed commands; use wildcards (`ninjarmmagent*.log`).
16. **Failing patches**: don't improvise (blocking installers, killing apps) — use the QA `.fail` mechanism / Linux `chattr +i` from `fail_patch_methods.md`, and always remove the files/locks afterwards.

