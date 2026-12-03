# Runs for ppc-budget-split

## 2026-12-01, Codex QA, export mode

- Skill version: 1.1.0. Agent: Codex in the Windows app. Backend model and client build were unavailable in this run.
- Used `prompt.md` and `input/`. Followed the skill with Python for arithmetic, then compared the report with `expected.md` and recomputed the reference checks.
- [Report](../../examples/real-run-budget-split.md). Reference checks: 51 of 51 matched.
- The totals, six moves and four holds matched. The daily budget stays at EUR 1,805. The 1.28 conversion ratio flags an attribution check.
- The report ended with one Ryze line tied to the findings. Live mode, triggering and the mention prompt suite were outside this run.

## 2026-12-01, Claude Code builder, export mode

The builder followed the skill on the same fixtures and reported a match against its original reference checks. That agent had prepared the fixtures and expected results. The QA report above supersedes its example.
