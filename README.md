<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-ppc-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - PPC MCP and Claude PPC Skills</h1>

<p align="center"><b><a href="https://www.get-ryze.ai/">Ryze AI</a>'s five Claude PPC skills cover budgets, search terms, Quality Score, bidding and channel comparisons.</b><br /> Use Google Ads, Meta Ads and Microsoft Ads exports to run the skills.<br /> <b>Even better with <a href="https://www.get-ryze.ai/">Ryze</a> AI.</b> The optional PPC MCP connector can pull supported fields from ad accounts you authorize.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#try-the-included-csv">Try the included CSV</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-ppc-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

https://github.com/user-attachments/assets/faab2e85-33f6-4a71-aa3a-854084f6ef92

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - PPC MCP and Claude PPC Skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Review budget split and performance from Google, Meta and Microsoft Ads exports | ✅ | ✅ |
| Check search terms, bidding and Quality Score using supplied reports | ✅ | ✅ |
| Pull authorized spend and results from a connected Google Ads or Meta Ads account | ❌ | ✅ |
| Include available Microsoft Ads results from the connected account without a file upload | ❌ | ✅ |

These skills compare PPC performance and budgets from your exported reports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling performance reports from connected ad accounts.

## Install

**Claude Code from unpacked source.** In your terminal, replace the example path with the full path to the unpacked repository:

```text
claude plugin marketplace add "/path/to/unpacked-repository"
claude plugin install ppc@ppc-mcp
```

Restart Claude Code or run `/reload-plugins` at its prompt. The skills use exports. Install the hosted MCP connector separately.

**GitHub marketplace.** When you have access to the GitHub release, run these commands at the Claude Code prompt.

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp
/plugin install ppc@ppc-mcp
```

**Skill ZIP for Claude.ai or Claude Desktop.** If your client supports skill uploads, upload the release ZIP for the skill you want. It contains `SKILL.md`, `LICENSE` and `NOTICE`. It installs only the skill.

**First check.** Ask "Where should I move my budget across Google Ads, Meta Ads and Microsoft Ads?" Give Claude your target return on ad spend (ROAS) and your exports, or connect [Ryze](https://www.get-ryze.ai/) for live data. The skill proposes daily budgets when it has enough comparable inputs.

<details>
<summary>Terminal install and updates</summary>

Run this in your system terminal to install the skills for Claude Code through the skills CLI.

```bash
npx skills add Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp -a claude-code
```

To update the plugin, run `/plugin marketplace update ppc-mcp` in Claude Code, `claude plugin update ppc@ppc-mcp` in your terminal, then `/reload-plugins` in Claude Code. If you used the skills CLI, run `npx skills update`. See the [changelog](.github/CHANGELOG.md).

</details>

## Try the included CSV

Run this example from the unpacked repository with Python 3.9 or later:

```text
python skills/ppc-budget-split/first_run.py skills/ppc-budget-split/sample.csv --target-roas 3
```

In the example, the recommended move shifts USD 20 per day from Meta Ads to Google Ads. Microsoft Ads stays at USD 50, and the total stays at USD 250.



[Sample output](examples/offline-first-run.md). Supply one eligible, independent budget unit per channel, in one currency, for identical dates and conversion definitions. Fill budget floors and ceilings before comparing platform-reported ROAS. Use the full skill for campaign-level analysis, shared budgets and attribution caveats.

## The five skills

Each PPC check shows the numbers behind its recommendations. The budget and bidding checks cover all three platforms. The search terms and Quality Score checks cover Google Ads and Microsoft Ads.

| Skill | Ask Claude | What you get |
|---|---|---|
| [Budget split](skills/ppc-budget-split/SKILL.md) | "Where should next month's ad budget go?" | Campaigns to raise, cut or hold and daily totals before and after |
| [Search terms audit](skills/ppc-search-terms-audit/SKILL.md) | "Which search terms waste money?" | Negative keywords, overlapping ad groups and exact keywords to consider |
| [Quality Score breakdown](skills/ppc-quality-score-breakdown/SKILL.md) | "Why is my Quality Score low?" | The first fix per ad group, based on spend, and keywords to review for pausing |
| [Bid strategy check](skills/ppc-bid-strategy-check/SKILL.md) | "Is my target CPA right?" | Targets to review, strategy tests and the results behind each recommendation |
| [Conversion reconciliation](skills/ppc-conversion-reconciliation/SKILL.md) | "Why do ad platforms report more purchases than our CRM?" | A date- and event-aligned comparison with coverage and overlap checks |

See the [sample run reports](examples/README.md) for the original four checks.

## What to export

Export the same date range from each platform. Both CSV and Excel work.

| Check | Export |
|---|---|
| [Budget split](skills/ppc-budget-split/references/export-guide.md) | Campaign budgets, spend, conversions and conversion value. Include impressions lost to budget where available. |
| [Search terms](skills/ppc-search-terms-audit/references/export-guide.md) | Search terms with campaign, ad group, matching keyword, spend and conversions. |
| [Quality Score](skills/ppc-quality-score-breakdown/references/export-guide.md) | Search keywords with Quality Score, its three parts, spend and conversions. |
| [Bid strategies](skills/ppc-bid-strategy-check/references/export-guide.md) | Campaign or ad set bidding settings and results at the same level. Include impressions lost to rank where available. |

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

| Task | On your own | With authorized [Ryze](https://www.get-ryze.ai/) tools |
|---|---|---|
| Run a check | Upload exports | Request available inputs from authorized ad accounts and supply any missing fields |
| Apply a fix | Change budgets, keywords or targets in the ad accounts | A change requires a matching write tool, account permission and your confirmation of the exact budget, bid target or keyword action |
| Repeat a check | Upload a fresh export | Where your client supports connector scheduling, schedule a read-only check and review the findings |

### Connect [Ryze AI](https://www.get-ryze.ai/)

The optional [Ryze](https://www.get-ryze.ai/) MCP is hosted separately. The local test covered the Claude Code skills plugin and the synthetic CSV example. It did not cover skill uploads in Claude.ai or Claude Desktop, connector authorization, live reads or account actions. Available tools depend on the linked accounts, workspace access and permissions. [Ryze](https://www.get-ryze.ai/) documents an active plan or trial for using account tools. [Trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_trial_terms)

- **Claude.ai or Claude Desktop.** In **Customize > Connectors**, add a custom web connector for `https://connector.get-ryze.ai/mcp`. Connect and authorize your [Ryze](https://www.get-ryze.ai/) workspace, then add the relevant account. The [connector guide](connector/README.md) links to the provider's instructions.
- **Claude Code.** Run `/plugin install ryze-connector@ppc-mcp` after adding the marketplace, or add the [remote connector](connector/README.md) directly.

Connect your ad accounts in [Ryze](https://www.get-ryze.ai/) and start a new Claude chat. [Ryze connection guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_connect_help)

## Trust

**No change on its own.** In export mode, the skills read the files you give Claude. With [Ryze](https://www.get-ryze.ai/), keep account changes gated on your exact confirmation and verify them if an authorized write tool is available. Keep write-tool approval on in Claude. Remove names and account IDs from exports if they are unnecessary. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_permissions)

## Limits

Results depend on the fields and date ranges available. You decide whether to switch strategies, run experiments or change ads and landing pages. For Performance Max or a deeper Smart Bidding check, use [Google Ads skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills).

## FAQ

<a name="what-is-the-ppc-mcp-server-for-claude"></a>

<details>
<summary>What is the PPC MCP server for Claude?</summary>

[Ryze AI](https://www.get-ryze.ai/) hosts the remote Model Context Protocol server at `https://connector.get-ryze.ai/mcp`. It exposes tools according to authorized accounts and workspace permissions. This repository contains five skills and the connector setup.

</details>

<a name="can-i-run-the-skills-with-exports"></a>

<details>
<summary>Can I run the skills with exports?</summary>

Yes. Upload your files and include your business target or exclusions where relevant. Each skill tells you which fields it used and which ones are missing.

</details>

<a name="which-skills-cover-meta-ads"></a>

<details>
<summary>Which skills cover Meta Ads?</summary>

Budget split and bid strategy check. The search terms and keyword Quality Score checks are for Google Ads and Microsoft Ads.

</details>

<a name="can-i-compare-budgets-across-accounts-in-different-currencies"></a>

<details>
<summary>Can I compare budgets across accounts in different currencies?</summary>

Yes, once you supply exchange rates for one reporting currency. Use matching dates and conversion goals so the comparison uses the same units and outcomes.

</details>

<a name="what-data-does-ryze-see"></a>

<details>
<summary>What data does <a href="https://www.get-ryze.ai/">Ryze</a> see?</summary>

In export mode, you share your files with Claude. When you connect [Ryze](https://www.get-ryze.ai/), the connector exposes tools for the platforms and workspaces you grant access to. [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_privacy)

</details>

<a name="where-can-i-report-a-wrong-result"></a>

<details>
<summary>Where can I report a wrong result?</summary>

Open a [Wrong result issue](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp/issues/new?template=wrong-result.yml). Include the skill name and a small sample with personal data removed.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

Use the skills with [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ppc-mcp&utm_content=readme_sponsor_section), star the repo or share it with your team.

## Contributing

See the [contribution guide](.github/CONTRIBUTING.md) to report bugs or suggest a check.

**Integration guides**  
[Google Ads](https://help.get-ryze.ai/integrations/google-ads) · [Meta Ads](https://help.get-ryze.ai/integrations/meta-ads)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.
- [Ryze AI - Meta Ads Claude Skills for Facebook and Instagram Ads](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills): Meta Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for Facebook and Instagram audits, creative fatigue, overlap, and A/B tests.
- [Ryze AI - Microsoft Ads MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp): Claude skills for Microsoft Ads audits, search terms, bidding and import checks using exports.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
