# Images in this folder

No drawn or generated pictures: only the files below.

| File | What it is | Source |
|---|---|---|
| `ryze-logo-light.png`, `ryze-logo-dark.png` | Ryze mark, black for light theme, white for dark theme | Unchanged copies of `logo/light.png` and `logo/dark.png` from Ryze's public help-centre source, github.com/Ryze-AI-Adgent/mintlify-docs, commit eb9644b (2026-11-27), served at `help.get-ryze.ai` |
| `ryze-wordmark-light.png`, `ryze-wordmark-dark.png` | The Ryze mark plus the words "Ryze AI" | Made by a script from the two files above and the DejaVu Sans Bold font, no other drawing |
| `icon.png` (also `connector/.claude-plugin/icon.png`) | Plugin icon, 512 x 512 | The Ryze mark from `ryze-logo-dark.png`, scaled and centred on black by a script, no other drawing |
| `social-preview.png` | Social preview, 1280 x 640: "PPC MCP for Claude" and the four skills | Plain HTML text with `ryze-wordmark-light.png`, rendered by headless Chrome |
| `logos/*.svg`, `tiles/*.svg` | Platform and agent logos; tiles are the same logos in white on the brand colour | simple-icons 16.38.1 (CC0-1.0), see `logos/SOURCE.txt` and `logos/SIMPLE-ICONS-LICENSE-CC0.md`. Brand marks remain trademarks of their owners. simple-icons has no Microsoft Advertising or Bing icon, so none is included |

Permission to reuse the Ryze logo is not stated on the Ryze pages.

`features/offline-first-run.gif` shows the included synthetic CSV processed through the local first-run script. The archived side-by-side connector simulation remains in Git history.
