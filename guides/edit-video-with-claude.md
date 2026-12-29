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

## Check caption timing after a cut

A sidecar SRT often uses the original recording's clock. For a clip cut from 00:04 to 00:16, ask Claude Code to export a 12-second clip and rebase the SRT to the clip's clock. Give it two acceptance checks. A cue crossing the start should begin at zero, and a cue crossing the end should stop at 12 seconds.

Try this with a synthetic clip first. It uses [FFmpeg and ffprobe](https://ffmpeg.org/documentation.html) and Python 3 in an empty folder. The fixture requires no API key or account. On a real clip, use your editor's audio settings and check the first and last words against the audio.

```bash
ffmpeg -n -v error -f lavfi -i 'testsrc2=size=160x90:rate=10' \
  -t 20 -c:v libx264 input.mp4
cat > captions.srt <<'SRT'
1
00:00:02,000 --> 00:00:05,000
At the opening boundary

2
00:00:06,200 --> 00:00:10,500
Inside the clip

3
00:00:14,500 --> 00:00:18,000
At the closing boundary

4
00:00:18,000 --> 00:00:19,000
Outside the clip
SRT
ffmpeg -n -v error -ss 4 -i input.mp4 -t 12 -an -c:v libx264 clip.mp4
```

Save the following as `rebase-captions.py` and run `python3 rebase-captions.py`. Use integer milliseconds. Intersect each cue with the source interval, then subtract the clip start.

```python
from pathlib import Path
import re

clip_start, clip_end = 4_000, 16_000

def parse_time(value):
    hours, minutes, seconds, milliseconds = map(int, re.split(r"[:,]", value))
    return (((hours * 60 + minutes) * 60 + seconds) * 1_000 + milliseconds)

def format_time(value):
    seconds, milliseconds = divmod(value, 1_000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"

source = Path("captions.srt").read_text(encoding="utf-8-sig").strip()
rebased = []
for block in re.split(r"\n[ \t]*\n", source):
    _, timing, *caption = block.splitlines()
    start, end = map(parse_time, timing.split(" --> "))
    start, end = max(start, clip_start), min(end, clip_end)
    if start < end:
        times = f"{format_time(start - clip_start)} --> {format_time(end - clip_start)}"
        rebased.append("\n".join([str(len(rebased) + 1), times, *caption]))

with Path("clip.srt").open("x", encoding="utf-8") as output:
    output.write("\n\n".join(rebased) + "\n")
```

Run `ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp4` and inspect `clip.srt`. The fixture produced a 12.000000-second clip and three cue intervals.

```text
00:00:00,000 --> 00:00:01,000
00:00:02,200 --> 00:00:06,500
00:00:10,500 --> 00:00:12,000
```

If the source contains styled captions or embedded subtitle streams, export a plain SRT before using this small script. For variable-frame-rate footage, check that the exported cut lands on the frames you intended. Use the new SRT next to `clip.mp4` or in the burn-in step above.

For a desktop workflow, [VideoStudio in Orkas](https://orkas.ai/agents/video-studio/?source=gh_soloai) supports trimming supplied footage and creating timed subtitles. The desktop workspace runs on macOS and Windows. Model use and optional services may incur charges. The boundary checks above work as a handoff to an editor.

Tested on 15 December 2026 with FFmpeg and ffprobe 8.0.1 and Python 3.9.6 on macOS. The fixture verifies the FFmpeg and Python commands. Editor and agent behavior remains a separate check. This example was contributed on behalf of Orkas.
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
