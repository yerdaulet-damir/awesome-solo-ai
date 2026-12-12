# How to Edit Videos with Claude Code (No Manual Editing)

You can turn Claude Code into a video editor by giving it tools through [MCP](../README.md#mcp-servers) — then describing edits in plain English. No timeline, no mouse.

## The idea

Claude can't edit pixels by itself. You give it **tools** (MCP servers or a CLI like `ffmpeg`), and it orchestrates them. Two layers:

1. **Generation/voice/avatar** via MCP — [HeyGen MCP](../README.md#mcp-servers) for avatars, [ElevenLabs MCP](../README.md#mcp-servers) for voice and SFX.
2. **Cuts, crops, captions, concatenation** via `ffmpeg`, which Claude Code runs through the Bash tool.

## Quick start: caption + 9:16 crop for shorts

In a project folder with your `input.mp4`, just ask Claude Code:

> "Crop `input.mp4` to vertical 9:16, burn in subtitles from `captions.srt`, and export `short.mp4`."

It will run something like:

```bash
ffmpeg -i input.mp4 -vf "crop=ih*9/16:ih,subtitles=captions.srt" -c:a copy short.mp4
```

## Check B-roll before adding narration

The crop command above keeps the original audio. A generated clip can have a soundtrack even if the prompt says nothing about sound. For example, all four MP4s in [Kunavo's published Seedance comparison](https://kunavo.com/guides/seedance-2-mini-vs-fast-vs-2-vs-2-5) contained AAC audio.

Use a local clip you can edit. This check needs FFmpeg and ffprobe, with no API key or new render. Ask Claude Code to show the tracks and wait for your decision, or run the following command yourself.

```bash
ffprobe -v error -show_entries stream=index,codec_type,codec_name -of csv=p=0 input.mp4
```

A line like `1,aac,audio` means an audio track exists. Listen before deciding whether to keep it. For picture-only B-roll, copy the first video stream to a new file and check again.

```bash
ffmpeg -n -hide_banner -loglevel error -i input.mp4 -map 0:v:0 -c copy -an b-roll-muted.mp4
ffprobe -v error -show_entries stream=index,codec_type,codec_name -of csv=p=0 b-roll-muted.mp4
```

Expect one video row and no audio rows. The original stays intact. If the output already exists, `-n` stops the copy. Choose a new filename before checking the result.

## Quick start: script → voiced avatar clip

1. Add the [HeyGen MCP](../README.md#mcp-servers) and [ElevenLabs MCP](../README.md#mcp-servers) servers to Claude Code.
2. Ask: *"Write a 30-second hook about X, generate the voiceover with ElevenLabs, render it as my HeyGen avatar, and download the mp4."*
3. Claude calls the tools in sequence and hands you the file.

## Why this beats a GUI for solo creators

- **Batch it.** "Do this for all 12 clips in `/raw`" — one prompt, twelve outputs.
- **Reproducible.** The prompt *is* the edit recipe; rerun it next week.
- **Composable.** Chain generation → edit → publish in one playbook (see [Faceless Content Factory](../playbooks/faceless-content-factory.md)).

## Tools referenced

[HeyGen](../README.md#ai-avatars--talking-heads) · [ElevenLabs](../README.md#voice-tts--cloning) · [Runway / Kling / Higgsfield](../README.md#video-generation) for B-roll · `ffmpeg` for cuts.
