# AHS recurring Codex task

## Schedule and project binding

Run every five elapsed hours, including overnight. Bind the task to the existing AHS Codex project, its current Cloud execution environment, and the original checkout at `/workspace/AHS`. Set the scheduler to skip a trigger if an earlier AHS session is running. Require the scheduler to serialize execution on the same workspace before enabling this task. Use the original files and ignore any option to make a worktree or a second checkout.

## Session instructions

1. Confirm the working directory and read `progress.md`, its editorial workflow, and any established project instructions. Confirm read access to the source and read/write access to the progress log and edition. If access fails, report the exact path and stop. Leave the original files in place.
2. Resume at the latest verified checkpoint in sequential order. Use only the official Hebrew source documented in `progress.md`. Read the relevant entries and nearby source only when needed. Use GPT-6.2 Sol medium by default and high for difficult interpretation, attribution, interacting conditions, or unresolved bilingual review.
3. Process at most **120 distinct new se’ifim per session**. Count each new se’if when first drafted during the session, even if unfinished, and never begin a 121st. Previously completed se’ifim undergoing review do not count. Report newly drafted and newly verified counts separately where they differ.
4. Preserve full bilingual source, formatting, and review standards. Save changes incrementally. Keep incomplete work pending. If approaching context or usage limits, choose a manageable stopping point, finish the current unit within the hard cap, save, and exit. Use this recurring schedule for continuation so the same workflow has only one scheduler.
5. Record the session’s newly completed and validated se’ifim, outstanding corrections, next exact section, siman and se’if, and any methodology changes with reasons in `progress.md`.
6. Report the starting and ending references, new entries completed, QA results, cumulative verified progress where reliably calculable, and any limitations or blockers. End when the batch finishes or a material blocker prevents continuing.
7. After every section is complete and the final QA passes, disable this recurring task through the scheduler and confirm the disabled state.

The scheduler must enforce the original-workspace binding and overlap behavior before activation. This file records the task definition and does not activate a schedule.
