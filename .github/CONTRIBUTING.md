# Contributing

- For a wrong number, skipped check or unexpected result, use the [Wrong result form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp/issues/new?template=wrong-result.yml). Include the agent, model, skill version, prompt and a small sample with personal data removed.
- For a moved menu or renamed column, use the [Platform changed form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp/issues/new?template=platform-changed.yml) and include the new path or a screenshot.
- For a new check, use the [New check form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp/issues/new?template=new-check.yml). Describe the rule and link to its source or label it a rule of thumb.

## Before opening a pull request

1. Run the affected skills on their [sample exports](../tests/README.md). Update the expected results and run notes if the procedure changes.
2. Keep links used by skills in their `references/links.md` or in their approved Ryze passages. Link to GitHub repository roots or files.
3. For a skill change after release, update the version in all manifests and skill metadata, and add a changelog entry.
4. Run `python .github/scripts/validate_repo.py .`.

## Build a release archive

Zip each skill folder with its references. The archive should contain `<skill>/SKILL.md` and `<skill>/references/`. Include the license and any applicable notices. Name it `<skill>.zip`.

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).
