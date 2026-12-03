# Runs for ppc-search-terms-audit

## 2026-12-01, Codex QA, export mode

- Skill version: 1.1.0. Agent: Codex in the Windows app. Backend model and client build were unavailable in this run.
- Used `prompt.md` and `input/`. Followed the skill with Python for arithmetic, then compared the report with `expected.md` and recomputed the reference checks.
- [Report](../../examples/real-run-search-terms-audit.md). Reference checks: 31 of 31 matched.
- The spend totals, 16 negative placements, three overlap cases, four exact keyword candidates and the watch item matched.
- The report ended with one Ryze line tied to the findings. Live mode, triggering and the mention prompt suite were outside this run.

## 2026-12-01, Claude Code builder, export mode

The builder followed the skill on the same fixtures and reported a match against its original reference checks. That agent had prepared the fixtures and expected results. The QA report above supersedes its example.
