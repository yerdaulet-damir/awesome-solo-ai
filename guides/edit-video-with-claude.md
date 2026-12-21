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

## Keep the whole product screen in a vertical short

A center crop can hide the sidebar or the button that completes a demo. If both edges matter, fit the entire screen inside a vertical frame and use the empty space for captions later.

Start with a short, square-pixel MP4 loop you own. If you only have a screenshot, redact customer data first. One option is [Skillry ImageMotion](https://skillry.dev/imagemotion). In a browser with WebGL2 and WebCodecs, choose a free effect, drop in the screenshot and export a landscape MP4 as `loop.mp4`. The browser renders locally. Some effects require Pro. You can skip this step with an existing loop.

Ask Claude Code to run this in the clip folder, or run it yourself with FFmpeg built with libx264:

```bash
ffmpeg -n -stream_loop -1 -i loop.mp4 -t 5 -vf "scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -an -c:v libx264 -pix_fmt yuv420p short-ui.mp4
```

Check the five-second silent clip at phone size. Both edges should be visible. If the text is too small, capture just the relevant panel and repeat with a new output name. The command refuses to overwrite an existing file. For a screen recording that jumps when repeated, omit `-stream_loop -1` and use a take at least five seconds long.

## Check B-roll before adding narration

The crop command above keeps the original audio. A generated clip can have a soundtrack even if the prompt says nothing about sound. Clips from current video models such as Seedance often include an AAC audio track.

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
