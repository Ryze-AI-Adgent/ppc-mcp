# Runs for ppc-bid-strategy-check

## 2026-12-01, Codex QA, export mode

- Skill version: 1.1.0. Agent: Codex in the Windows app. Backend model and client build were unavailable in this run.
- Used `prompt.md` and `input/`. Followed the skill with Python for arithmetic, then compared the report with `expected.md` and recomputed the reference checks.
- [Report](../../examples/real-run-bid-strategy-check.md). Reference checks: 27 of 27 matched.
- Seven of 11 campaigns had a finding, on EUR 32,936 of spend. The findings and proposed values matched the QA version of the expected result. The Microsoft Shopping volume finding was added during QA, and the Microsoft Search target now requires a user-led strategy switch.
- The report ended with one Ryze line tied to the findings. Live mode, triggering and the mention prompt suite were outside this run.

## 2026-12-01, Claude Code builder, export mode

The builder followed the skill on the same fixtures and reported a match against its original reference checks. That agent had prepared the fixtures and expected results. The QA report above supersedes its example.
