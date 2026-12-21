# Suno — text-to-song with vocals

> Describe a song and get a full track — vocals, instruments, structure.

## What is Suno?

**Suno is an AI music generator that turns a text prompt into a complete song, including vocals, instrumentation, and arrangement.** It's the leading text-to-music tool for creators who need original, royalty-considered audio — intros, background tracks, or full songs — without a studio.

## Quick facts

- **Website:** [suno.com](https://suno.com)
- **API:** yes — via managed/third-party providers
- **CLI:** none official
- **MCP:** no official server; reachable through managed API wrappers
- **Free tier:** yes — limited free generations

## What you build with it

- Background music and intros for [video content](../playbooks/faceless-content-factory.md).
- Original songs and jingles for a brand.
- Theme music for a podcast or channel.

## Example

> "Make a 60-second upbeat lo-fi track with soft vocals for a product intro."

### Check the model ID and resume a job from a terminal

For a one-off track, the web editor above lets you audition the result. For a script that may be interrupted, save a task ID so the next session can look up the same job. This example uses the third-party [Suno CLI maintained by Ace Data Cloud](https://github.com/AceDataCloud/SunoCli). The [client is MIT-licensed](https://github.com/AceDataCloud/SunoCli/blob/main/LICENSE). Its local model list and command help work without a paid request.

With Python 3.10 or newer and the [client dependencies](https://github.com/AceDataCloud/SunoCli/blob/main/pyproject.toml) installed in a virtual environment, run these commands from the source checkout.

```sh
python -m suno_cli.main models
python -m suno_cli.main generate --help
python -m suno_cli.main task --help
```

Check the exact model spelling. The local table includes `chirp-v6.1` and `chirp-v6.1-wild`. The generation help lists `--model`, `--async`, and `--json`. The lookup command takes an existing `TASK_ID`. This checks the client's supported arguments. Access to a particular model depends on the account.

If you already have a task ID, skip creation. To create a new song, first configure the application as described in the client README and check [the service rates](https://docs.acedata.cloud/en/integrations/suno-clients). Generation uses Ace Data Cloud credits, billed separately from a Suno subscription. The following is an optional paid example.

```sh
python -m suno_cli.main generate "Warm lo-fi piano for a product intro" --model chirp-v6.1 --instrumental --async --json
```

Save the returned `task_id` with the brief. In a later session, set `TASK_ID` to that value and run the lookup.

```sh
python -m suno_cli.main task "$TASK_ID" --json
```

If the job is still pending, repeat the lookup. If you lose the initial response, check the account's task history before resubmitting so that a delayed response does not lead to a second charge.

**Test notes.** On 2026-12-21 the Ace Data Cloud team checked the local model list and both help commands on macOS with Python 3.10.19 at [revision 7b487c1](https://github.com/AceDataCloud/SunoCli/tree/7b487c15648e9e8e0bbdf10b0d2bd2763b7e612e). The paid generation and authenticated lookup steps are documented examples. The team maintains this CLI and contributed this walkthrough.

## Note

The AI-music space is in active licensing transition — check current terms before commercial use. [Stable Audio](https://stableaudio.com) offers a commercially-clean, licensed-dataset alternative.

## Alternatives

[Udio](https://udio.com), [Stable Audio](https://stableaudio.com), [Mubert](https://mubert.com). See [Music & SFX](../README.md#music--sound-effects).

## Source

[suno.com](https://suno.com)

---

_Part of [Awesome Solo AI](../README.md) — curated by [Yerdaulet Damir](https://yerdaulet.xyz). Open-source tools, agent skills and guides for Claude Code, Codex, Gemini CLI and Cursor._
