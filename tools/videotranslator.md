# VideoTranslator.org

VideoTranslator.org is a pay-as-you-go AI video translation, bilingual subtitle editor, and 31-language AI dubbing workspace for long-form recordings (up to 2 hours / 2 GB), paired with a hosted Remote MCP server for coding agents.

- Website: https://videotranslator.org/
- Remote MCP endpoint: `https://videotranslator.org/mcp` (Streamable HTTP, OAuth 2.1 + PKCE, 14 tools) · Docs: https://videotranslator.org/docs/mcp
- Free tier: Standalone browser-based [AI Subtitle Translator](https://videotranslator.org/tools/srt-translator) (up to 50 cues without sign-in, 500 cues with a free account) plus 60+ local `ffmpeg.wasm` media/subtitle converters at https://videotranslator.org/tools. New accounts get 100 free starter credits and a free 2-minute preview on longer video uploads.
- Costs: Pay-as-you-go from **$2 USD (1,200 non-expiring credits)** — no recurring subscription required (1 credit/sec for transcription + subtitle translation; 1.25 credits/sec with cloud burned-in MP4; 2 credits/sec for AI dubbing). Optional Pro plan at $9.90/month. Pricing details: https://videotranslator.org/plans.
- Disclosure: Submitted by the maintainer of VideoTranslator.org (self-submission).

## Use it when

- You translate 15–120 minute courses, lectures, interviews, or product demos occasionally and want non-expiring pay-as-you-go credits instead of a $17–$89/month seat.
- You need side-by-side bilingual subtitle review (reading-speed CPS checks, custom glossaries, ASS styling, and cloud RTL/CJK font shaping) before exporting SRT/VTT/ASS or burned-in MP4.
- You want an AI coding agent (Claude Code, Cursor, Codex, or other MCP clients) to run video translation, subtitle exports, and 31-language AI dubbing over Streamable HTTP MCP.

## Why choose it over HeyGen / Rask AI / ElevenLabs / AITrans.Video

- **Pay-as-you-go entry ($2 / 1,200 non-expiring credits)**: No monthly subscription lock-in for episodic publishing; $2 covers a 20-minute subtitled video.
- **31-language AI dubbing with 12 male & female voices**: Preserves original background music (~15% ducking) and lets you audition per-language voice previews before rendering.
- **First-party Remote MCP server (OAuth 2.1 + PKCE)**: Agents can check balances, upload files in chunks, poll workflows, export bilingual captions, and trigger dubbing without scraping a web UI.
- **Standalone no-login browser utilities**: Convert WebM/VOB/MTS/WAV locally via `ffmpeg.wasm` or translate up to 50 SRT/VTT/ASS cues before touching paid credits.

## Example workflow (Web & Remote MCP)

### Web Studio

1. Upload a local video (MP4, MOV, WebM, MKV — up to 2 hours / 2 GB via 5 MiB resumable chunked upload) and pick the target language.
2. Inspect the free 2-minute preview in the side-by-side editor, add brand/technical terms to the glossary, and adjust any dense cues flagged for reading speed.
3. Unlock the full file with credits, then export soft subtitles (SRT/VTT/ASS/TXT/DOCX), cloud-rendered burned-in MP4 (with RTL Arabic and CJK font support), or 31-language AI dubbed video/audio.

### Remote MCP client config

```json
{
  "mcpServers": {
    "videotranslator": {
      "type": "http",
      "url": "https://videotranslator.org/mcp"
    }
  }
}
```

## Limitations

- **No video lip-sync or AI avatar generation**: Replaces or mixes the audio track and burns/exports subtitles; it does not re-animate the speaker's mouth.
- **No direct YouTube URL downloading**: You upload local video/audio files or direct media links you own or have rights to localize.
- **2-hour / 2 GB cap per file**: Larger recordings need to be split before upload.
- **Temporary cloud media retention**: Source videos, extracted audio, voice tracks, and rendered outputs expire on a retention schedule, while subtitle task data remains in account history.

## Alternatives

- [HeyGen](heygen.md) — choose it when AI avatar generation or visual lip-sync is required.
- [AITrans.Video](aitrans-video.md) — choose it if you need CapCut/Jianying draft exports or single files up to 180 minutes on a monthly Pro plan.
- [ElevenLabs](elevenlabs.md) — choose it for custom voice cloning and studio voice-design pipelines.

## Do not use it for

- Re-animating lip movements to match dubbed audio (use HeyGen or Sync.so instead).
- Downloading third-party YouTube URLs directly without having the source media file.
- Full timeline NLE video editing (cuts, B-roll, motion graphics).

## Verification

Verified on 31 December 2026 against the live production deployment:

- `GET https://videotranslator.org/.well-known/oauth-protected-resource` returned HTTP 200 with RFC 9728 metadata advertising `resource: "https://videotranslator.org/mcp"`, `authorization_servers: ["https://videotranslator.org/api/auth"]`, and `scopes_supported: ["tasks:read", "tasks:write", "offline_access"]`.
- `GET https://videotranslator.org/docs/mcp`, `https://videotranslator.org/tools/srt-translator`, and `https://videotranslator.org/plans` all returned HTTP 200.

## Part of Awesome Solo AI

[Back to the Awesome Solo AI home page](../README.md)
