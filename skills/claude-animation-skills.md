# AI Animation Skills for Claude Code, Codex and Other Agents: anidoodle, Remotion and Motion Graphics

> Skills that let Claude Code, Codex and other coding agents draw illustrations, animate them and render video files, with every frame written as code. Checked against each repository on 2026-12-08.

These skills do not call an image or video model to make each frame. The agent writes code (SVG, canvas, three.js, Remotion or Manim), and a renderer turns that code into PNG, GIF, MP4 or HTML. You get the same output on every render, and you can edit any frame by editing the code. The tradeoff: the result looks like illustration, motion design or explainer animation, not like filmed footage. For photoreal clips use a [video generation tool](../README.md#video-generation) instead.

## Pick by task

| You want | Start with | Output |
| --- | --- | --- |
| Hand-drawn illustrations and short films in one consistent style | [anidoodle](#anidoodle) | PNG, GIF, MP4 with score, WebM, single HTML file |
| A product promo or launch video | [video-shotcraft](#video-shotcraft) or [motion-skills](#motion-skills) | Remotion project, MP4 |
| Faceless Shorts, Reels or TikTok story videos | [claude-animation-skills](#claude-animation-skills), [stickman-video-director](#stickman-video-director) or [claude-animated-shorts](#claude-animated-shorts) | Vertical MP4 |
| A narrated explainer on any topic | [anything2explainer](#anything2explainer) | MP4 with TTS voice and subtitles |
| Scroll- and mouse-driven website animation | [oil-motion](#oil-motion) | Web code (CSS/JS) |
| Copy an animation you saw on a site | [reanimate](#reanimate) | Web code plus a frame-by-frame comparison |
| A list of every video skill | [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 180 repos, security-graded |

## Skills

### anidoodle

[alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) (Apache-2.0, ~2.9k stars) draws illustrations, drawing time-lapses, loops, explainers and interactive web art in 32 styles: ballpoint, watercolour, risograph, pixel art, cut paper, rubber-hose cartoon, scratchboard and more. Each style also ships a film of its picture being drawn stroke by stroke. Pick one style for a brand and every later picture comes out in the same hand. It also writes music as code and checks each score for loudness, balance and similarity to known tunes.

Works in Claude Code, Codex and other agents that read skills. Install in Claude Code:

```text
/plugin marketplace add alexgreensh/anidoodle
/plugin install anidoodle@alexgreensh-anidoodle
```

Rendering runs on Node. The optional sound library is a 373 MB download, and the agent asks before fetching it.

**Solo use:** a hero illustration, feature spot art, empty states and a 404 page in one style; a launch film; a looping GIF for a social post.

### motion-skills

[iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) (MIT, ~2.8k stars) is 56 skills in 19 installable packs: kinetic typography, data animation, explainers, TikTok/Reels, WebGL and Manim. Install a single pack, for example `npx skills add iart-ai/tiktok-video-skills`. The skills are free and open source. iArt also sells a hosted MCP server that renders the whole video for you; that part needs an iArt account and API key.

### video-shotcraft

[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (Apache-2.0, ~26k stars) makes editable product promos in Remotion from 124 shot recipe cards, with beat sync and sound design. Install with `npx skills add Vincentwei1021/video-shotcraft`. The same author publishes [video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) for voiceover-driven explainers.

### claude-animation-skills

[artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) (MIT, ~2.2k stars) is eleven Claude Code skills for reels without footage: low-poly, voxel, 3D cartoon explainer, space explainer, line art, stick figure, 3D map route, exploded view and line graph.

```text
/plugin marketplace add artemnovitckii/claude-animation-skills
/plugin install animation-skills@claude-animation-skills
```

### stickman-video-director

[kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) (MIT, ~10k stars) turns a script into an animated stickman video for faceless YouTube, Shorts and TikTok, in 20+ styles with voiceover, captions and sound effects. The README's showcased samples were made with Codex and its built-in image model, so check which engine your agent can run before you plan around those samples.

### claude-animated-shorts

[mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) (MIT, ~6.5k stars) makes 55–70 second vertical story shorts: 2D characters in a 3D town, built with three.js and Remotion. It needs Remotion with `@remotion/three`, Node, Python 3 and ffmpeg. Each Remotion bundle copies about 1.3 GB of assets into the temp folder, so set `REMOTION_TMP` to a large drive.

### anything2explainer

[Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) (~4k stars) turns a topic into a motion-graphics explainer with TTS narration, subtitles and a chapter progress bar, every frame drawn in Remotion. English or Chinese. The repository does not declare a standard license; read its terms before commercial use.

### oil-motion

[oil-oil/oil-motion](https://github.com/oil-oil/oil-motion) (MIT, ~3.3k stars) adds scroll- and cursor-driven animation to web pages. Install with `npx skills add oil-oil/oil-motion`. Pair it with the [frontend motion libraries](../tools/frontend-motion.md) and the [anti-slop frontend guide](../guides/cinematic-frontend-not-slop.md).

### reanimate

[NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) (MIT, ~3.6k stars) reverse-engineers an animation frame by frame, rebuilds it, then compares frames to show the copy moves the same way. Install with `npx skills add NiazMorshed2007/reanimate -g`. Rebuild motion you have the right to reuse.

## Related

- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) (AGPL-3.0) — a full agentic video production system with 12 pipelines, if you need more than animation.
- [huashu-design](https://github.com/alchaincyf/huashu-design) (MIT) — HTML-native design skill that also outputs animations and infographics.
- [pixelfx](https://github.com/patch-gg/pixelfx) (MIT) — 244 pixel-art effects as code, plus a skill to write your own.
- [Edit video with Claude Code](../guides/edit-video-with-claude.md) and [AI video editing repos](../guides/ai-video-editing-repos.md) — when you start from existing footage.

## FAQ

**What is anidoodle?**
anidoodle is an open-source (Apache-2.0) agent skill by Alex Greenshpun that makes hand-drawn-style illustrations, animations and short films entirely in code. It ships 32 drawing styles, renders PNG, GIF, MP4 and HTML from one source, and installs as a Claude Code plugin with `/plugin marketplace add alexgreensh/anidoodle`.

**Can Claude Code or Codex make animations and videos?**
Yes. The agent writes the animation as code and a renderer such as Remotion, three.js or Manim turns it into an MP4. Skills like anidoodle, motion-skills and video-shotcraft give the agent the styles, shot recipes and checks that make the output look designed rather than generic.

**What is the best Remotion skill for Claude Code or Codex?**
For product promos, video-shotcraft has the largest library of shot recipes. For short vertical story videos, claude-animated-shorts uses Remotion with three.js. For a quick explainer, anything2explainer goes from a topic to a narrated video. The [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) list tested 16 video skills on the same brief on 2026-10-11.

**Do these skills need a paid video API?**
Most do not: they render locally from code, so cost is your agent's tokens plus local compute. Exceptions are noted above: iArt's hosted MCP renderer needs an account, and voiceover in some skills calls a TTS service.

---

> ⚠️ **Security:** skills are markdown plus scripts that run on your machine. Read each `SKILL.md` and any install script before running it.

_Part of [Awesome Solo AI](../README.md), curated by [Yerdaulet Damir](https://yerdaulet.xyz). Open-source tools, agent skills and guides for Claude Code, Codex, Gemini CLI and Cursor._
