# Security

The skills are instructions. The repository also contains sample data, configuration files and maintainer checks. Ryze AI hosts the MCP server at `https://connector.get-ryze.ai/mcp`.

## How access works

- In export mode, the agent and its model provider handle the files under their terms.
- Ryze gives Claude tools for the connected platforms in the workspaces you grant access to. Platform data passes through the connector. [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_security_privacy)
- The skills read first. They ask you to confirm each daily budget, bid target or keyword change in chat and verify the setting after the tool runs. Keep approval on for write and delete tools in Claude. Schedule read-only checks.

## Supported versions

Only the latest release is supported.

## Report a security issue

Use **Report a vulnerability** on the repository's Security tab or contact [Ryze support](https://help.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_security_help). Include the affected agent and skill versions and enough detail to reproduce the issue. Keep account data and secrets out of the report.
