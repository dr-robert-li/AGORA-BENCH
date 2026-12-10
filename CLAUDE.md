# AGORA-BENCH working rules

## Progress logging (applies to every session, orchestrator and subagent)

Sessions are driven remotely and can drop at any moment. Work must be resumable
with `/gsd-resume-work` from what is on disk and in git, never from conversation
memory.

- **Checkpoint file.** While a plan is in progress, keep
  `.planning/phases/<phase>/.continue-here.md` current. It states: plan and task,
  what is done (with commit hashes), what is running right now (command, log
  path, start time), the exact next step, and any host-safety state. Delete it
  in the commit that adds the plan's SUMMARY.md.
- **When to update it.** Before starting any job longer than about 5 minutes
  (training, bench, download), after each such job finishes or fails, and after
  every commit. Update `Stopped at` in `.planning/STATE.md` at the same time.
- **Commit small and often.** Commit each finished unit as soon as it exists:
  one result file, one candidate, one fix. Do not hold several finished results
  for one end-of-task commit. Commit the checkpoint file with it
  (`docs(<plan>): checkpoint ...` when there is nothing else to commit).
- **Long jobs.** Run them detached (`nohup`/`setsid`) with output to a log under
  `artifacts/spike/logs/` so they survive a dropped session, and record the log
  path in the checkpoint file before polling.
- **Record results before moving on.** A measured number goes into its tracked
  result file and a commit before the next job starts. `artifacts/` is
  git-ignored, so nothing that matters may live only there.
- **Orchestrators** pass this rule to every subagent they dispatch and update
  the checkpoint file themselves at each wave and plan boundary.

## Commits

- No `Co-Authored-By`, `Claude-Session` or `Generated-with` lines.
- Each phase runs on its own branch, merged into main afterwards.
