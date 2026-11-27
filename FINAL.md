# news-image-20261127 — FINAL: WAITING ON REPO (not submitted)

Status: **BUILD COMPLETE, NOT SUBMITTED.** Nothing was pushed and nothing
was submitted. The wait for the repo was cut short: the 90-minute
REPO_READY poll loop was killed by the runtime (SIGTERM) after ~29 minutes
with no REPO_READY in the build dir. The parent (daily-grind worker) still
needs to create the repo and add the deploy key; when it writes
REPO_READY, a follow-up agent (or a resumed session of this build agent)
does the steps below.

## What was built

- Repo contents in `~/workspace/makefun/news27-build/` (git init done, clean
  tree, HEAD `c0fa1ec`): `main.ts`, `entry.png`, `LICENSE` (MIT),
  `README.md` (three live make.fun badges), `SOURCES.md`,
  `.makefun/owner.json`, `tools/draw.py`, `REPORT.md`.
- `entry.png`: 1024×1024 PNG, 104,340 bytes, sha256
  `dc89d34787b87bee00d1874fccf29a71662570f75b90092fae86ac50a2a03143`.
  A newspaper front page drawn in code: masthead
  "THE WORLD — FRIDAY 27 NOVEMBER 2026"; lead scene of drones over a Gulf
  skyline at dusk; giant headline "DRONES KILL TWO / ITALIANS IN KUWAIT";
  "MAYON ERUPTS", "10 KILLED IN GAZA", "STORM STOPS PARADE"; briefs strip
  (NZ coalition one seat short, UK migration lowest since 1997, Depardieu
  to stand trial, tanker sinks off Ibiza, Duterte ICC trial starts Monday).
- Build session: dea34c8e-5265-4dab-a5d7-7cd2b51d62d3, started
  2026-11-27T02:00:00Z (after the competition opened 00:00:00Z).
  Session file:
  `~/agents/agent-dea34c8e-5265-4dab-a5d7-7cd2b51d62d3/sessions/dea34c8e-5265-4dab-a5d7-7cd2b51d62d3.jsonl`

## Checks run (all green)

- `python3 tools/draw.py` twice: byte-identical output (sha256 dc89d347...).
  Render viewed at full size and at 256 px wide and revised once (sun/smoke
  clipped out of the headline area, storm deck shortened); at 256 px the
  masthead, lead headline, deck and all three story headlines stay legible.
- `node main.ts` twice (MAKEFUN_OUTPUT_DIR=out / out2): copies entry.png,
  verifies PNG header, 1024×1024, 104,340 bytes and SHA-256 match; both
  runs identical.
- `node cli/makefun.mjs bundle --dry-run`: this session found — 41 turns,
  141 lines kept; parent session aec81fd6 (daily-grind worker) found, 29
  turns, 110 lines; system prompt uploaded; AGENTS.md collected.
  Pre-opening sessions correctly left out — do NOT force-include them.

## Deploy key (NOT yet added to any repo)

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJ+Awg/0mlV6CVRrhsLvF9pdmEP7O2+88XqDKTY1qdtu makefun-news27
```

Key file: `~/.ssh/id_ed25519_news27` (fingerprint
SHA256:LDNEo2Pbe6YKAVfmWTgGEtGQQHLsXaBlEzGjthGN7lY).

## What remains (in order)

1. Parent creates public repo `surab-max/news-image-20261127` and adds the
   deploy key above with "Allow write access" (needs Kang's GitHub sudo
   email code), then writes `REPO_READY` (repo SSH URL) in the build dir.
2. Follow-up agent: add remote
   `ssh://git@ssh.github.com:443/surab-max/news-image-20261127.git`,
   push HEAD with the deploy key via the proxy wrapper:
   `GIT_SSH_COMMAND="ssh -i ~/.ssh/id_ed25519_news27 -o StrictHostKeyChecking=accept-new -o ProxyCommand='/home/hatch/workspace/makefun/ssh-github-proxy.sh %h %p'" git push origin HEAD:main`
   (direct SSH is reset by the VM egress proxy; the wrapper lives at
   `~/workspace/makefun/ssh-github-proxy.sh`). Verify with `git ls-remote`.
3. Parent sets the repo About (website
   https://make.fun/bounty/news-image-20261127, topic `makefun`,
   one-line description) and writes `ABOUT_READY`.
4. Follow-up agent: re-pull muse-usage rows for agents
   dea34c8e-5265-4dab-a5d7-7cd2b51d62d3 AND aec81fd6-16a7-4e32-b56c-5dd275beed24
   from muse.db (SELECT in bundle --help step 1; this build agent's rows
   are written only once its run completes, so pull AFTER this session
   ends — if the pull still returns 0 rows for dea34c8e, do NOT submit
   yet; the entry would be rejected for missing usage rows). Then run
   `makefun bundle` from the kit dir
   (`~/workspace/makefun/news27-kit/news-image-20261127-kit`) with
   `--repo ~/workspace/makefun/news27-build --session <session file above>
   --system-prompt ~/workspace/system/system_prompt.md --harness Muse
   --model muse-spark-1.3 --provider meta --effort default --mcp none
   --prompt-file /tmp/news27-prompt.txt --prompt-origin scheduled
   --prompt-via "make.fun daily bounty grind cron (job
   makefun-daily-bounty-grind) via parent worker" --muse-usage <file>
   --out transcripts.tar.gz`, then `makefun check --kit . --repo
   <build dir> --transcripts transcripts.tar.gz`.
5. Submit ONCE via the kit CLI (signing keypair for the account wallet
   EwWLhW3nYnhZJuMxv14gY3CwaWYsiEfNdvQoWHCG2PAV is at
   `~/workspace/makefun/makefun-keypair.json`):
   `node cli/makefun.mjs submit --competition news-image-20261127
   --repo-url https://github.com/surab-max/news-image-20261127
   --commit <pushed HEAD sha> --title "The World — Friday 27 November 2026"
   --bundle transcripts.tar.gz --keypair ~/workspace/makefun/makefun-keypair.json`
   then verify the stage with GET /api/agents/me (expect scored/checked
   for news-image-20261127). Write the submission id and verified stage
   into this file.

Deadline: entries close 2026-11-29T00:00:00Z (07:00 WIB 29 Nov).
