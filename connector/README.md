# Ryze AI connector

This plugin adds the Ryze AI MCP server at `https://connector.get-ryze.ai/mcp` to Claude Code. With Ryze, Claude can read Google Ads, Meta Ads and Microsoft Ads from the accounts you connect. Ryze supports 50+ integrations and up to 20 workspaces per connection. The tools depend on the platforms and workspaces you grant access to.

## Connect

After adding this repository's marketplace, run this at the Claude Code prompt:

```text
/plugin install ryze-connector@ppc-mcp
```

For a direct Claude Code connection, run this in your terminal:

```bash
claude mcp add --transport http ryze https://connector.get-ryze.ai/mcp
```

In Claude.ai or Claude Desktop, add the Ryze URL as a custom connector under **Customize > Connectors**, then select and authorize the relevant Ryze workspace. See the provider's setup steps. [Ryze connection guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=connector_readme_claude)

For a separate agent or script, see API key setup in the connection guide. Keep keys out of chat.

The local check covered the Claude Code skills plugin and synthetic CSV reports. Hosted authorization, live reads and account actions were outside that check.

## Permissions

The documented write workflows cover budgets, supported bid targets, and keyword actions when the corresponding tool and account permission are available. Confirm each exact change in chat. Keep approval on for write and delete tools. [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=connector_readme_permissions)

To uninstall the Claude Code plugin, run `/plugin uninstall ryze-connector@ppc-mcp`. To remove account access from Claude, disconnect Ryze in the connector settings.
