# ugc-teardown

Analyze winning TikTok, Instagram Reels, and UGC ad videos with vision and audio to extract verbatim transcripts, second-by-second visual breakdowns, hook mechanics, payoff-first structure, pacing cadence, strengths, and caption/CTA notes — saved as clean JSON and Markdown cards your agent can merge across multiple ads. Works with Google Antigravity, Claude Code, Codex, Dusk Bot, Cursor, and any agent that reads `SKILL.md`.

## What's inside

- `SKILL.md` — full agent workflow for single-ad teardowns (native vision or API) and multi-ad pattern merging.
- `references/schema.md` — structured JSON schema, Markdown card format, system prompt with prompt-injection fencing, and multi-ad merge rubric.
- `scripts/teardown.py` — standalone Python 3 CLI (stdlib + `ffmpeg`/`ffprobe`, optional `yt-dlp` and Whisper) that prepares frames/transcripts for native vision agents or runs automated teardowns through VidLab (`/v1/chat/completions`) or Gemini.
- `LICENSE` — MIT license.

## Quick install

Ask your coding agent:

```text
Install the skill from this repository's `skills/ugc-teardown` folder
```

Or install via the Skills CLI:

```bash
npx skills@latest add ./ugc-teardown
```

Or drop the `ugc-teardown/` folder directly into your agent's skills directory (for example `.agents/skills/ugc-teardown/` or `~/.claude/skills/ugc-teardown/`).

## Standalone script usage

**Option A — Prep frames + transcript for a native vision agent (zero extra API cost, ideal in Antigravity with Gemini 4 Neon):**

```bash
python3 scripts/teardown.py path/to/ad.mp4 --prep-only --out-dir teardowns/
```

**Option B — Automated teardown via VidLab (`VIDLAB_API_KEY`):**

```bash
# Set VIDLAB_API_KEY through your system secure credential screen / secret manager. Never paste the key in chat, screenshots, or a plain terminal command (shell history). Local .env only outside the repo, chmod 600.
python3 scripts/teardown.py path/to/ad.mp4 --provider vidlab --out-dir teardowns/
```

**Option C — Automated teardown with native video + audio via Gemini (`GEMINI_API_KEY`):**

```bash
# Set GEMINI_API_KEY through your system secure credential screen / secret manager. Never paste the key in chat, screenshots, or a plain terminal command (shell history). Local .env only outside the repo, chmod 600.
python3 scripts/teardown.py path/to/ad.mp4 --provider gemini --out-dir teardowns/
```

**Render any teardown JSON to a Markdown card:**

```bash
python3 scripts/teardown.py --render-md teardowns/ad.teardown.json
```

You can also pass a TikTok or Instagram URL instead of a local file if `yt-dlp` is installed.

## Requirements

- Python 3.9+
- `ffmpeg` and `ffprobe` in `PATH`
- Optional: `yt-dlp` (for downloading URLs directly), `mlx_whisper` or `whisper` (for local transcripts when not using native audio vision)

## License

MIT — see [LICENSE](LICENSE).
