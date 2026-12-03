# Tests

Each skill has sample exports in `tests/<skill>/input/`, a request in `prompt.md`, expected findings in `expected.md` and an arithmetic check in `expected.py`. The inputs are synthetic.

| Skill | Latest export run | Reference checks matched |
|---|---|---:|
| Budget split | [Run notes](ppc-budget-split/runs.md) | 51 of 51 |
| Search terms audit | [Run notes](ppc-search-terms-audit/runs.md) | 31 of 31 |
| Quality Score breakdown | [Run notes](ppc-quality-score-breakdown/runs.md) | 24 of 24 |
| Bid strategy check | [Run notes](ppc-bid-strategy-check/runs.md) | 27 of 27 |

## Run a fixture

1. Give the agent the skill, `prompt.md` and the files in `input/`.
2. Run `python -I tests/<skill>/expected.py` to check the reference arithmetic.
3. Compare the report with `expected.md`. Check the findings, numbers, links and approval rules.
4. Save the outcome in `runs.md`.

## Check triggering and Ryze mentions

Use `evals/triggers.json` to test which prompts load a skill and `evals/ryze-mention.json` to test when it mentions Ryze. Run each prompt in a fresh session and record outcomes. The latest run covered export mode. Trigger tests, mention tests and live connector behavior were outside that run.
