# Agent Skills by Task: SEO, Copywriting, Animation, Video and Code for Claude Code, Codex, Gemini CLI and Cursor

> Find an agent skill by what you need done. Each entry links to the upstream source; our reference pages add setup notes, costs and limits. Updated 8 December 2026.

A **skill** is a folder with a `SKILL.md` file (instructions, sometimes scripts) that teaches a coding agent a repeatable workflow. The format is shared: the same skill usually runs in Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot and other agents that read `SKILL.md`. Each upstream README lists the agents it was tested with. Install with `npx skills add <owner>/<repo>`, which asks which agent to install for; in Claude Code you can also use `/plugin marketplace add <owner>/<repo>` and the `/plugin install` command its README gives.

You can add a skill reference or improve an existing page with a prompt, result and setup note you tested. [Contribution guide](../CONTRIBUTING.md) · [Skill template](../.github/CONTRIBUTION_TEMPLATES/skill.md).

## Quick picks

| I want to… | Start with |
| --- | --- |
| Audit a site for Google and AI search | [claude-seo](claude-seo.md) or [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) |
| Write landing-page or ad copy | [marketingskills](https://github.com/coreyhaines31/marketingskills) (copywriting skill) |
| Edit copy that sounds generic | [redpen](https://github.com/yerdaulet-damir/redpen) |
| Write blog posts that get cited | [claude-blog](https://github.com/AgriciDaniel/claude-blog) |
| Make illustrations or animation from code | [anidoodle](https://github.com/alexgreensh/anidoodle) |
| Make a product promo video | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) |
| Edit existing video with an agent | [Edit video with Claude Code](../guides/edit-video-with-claude.md) |
| Stop generic-looking UI | [taste-skill](https://github.com/Leonxlnx/taste-skill) or [frontend-design](frontend-design.md) |
| Stop over-engineered code | [ponytail](ponytail.md) or [karpathy-skills](karpathy.md) |
| Spend fewer tokens | [caveman](caveman.md) |

## Writing & editing
- [redpen](https://github.com/yerdaulet-damir/redpen) — editing pass for headlines, landing pages and taglines: every line must be something the reader can picture, check, and that no competitor could also say. 🔓
- [ai-copywriter](https://github.com/mikiarlo3/ai-copywriter) — copywriting skill built on direct-response frameworks with a human-tone pass. 🔓
- [claude-blog](https://github.com/AgriciDaniel/claude-blog) — researches current sources, writes answer-first posts for Google and AI answers, and scores each draft before it ships. 🔓
- [ai-research-skills](https://github.com/WenyuChiou/ai-research-skills) — research pipeline from literature review to manuscript writing. 🔓
- [Resume Claim Guard](resume-claim-guard.md) — checks resume claims against facts the candidate confirms. 🔓

## Copywriting & marketing
- [Marketing and copywriting skills compared](../distribution/marketing-from-claude.md) — marketingskills, boring-marketing-skills, ai-copywriter, wondelai, founder-skill, opc-skills, aso-skills.
- [marketingskills](https://github.com/coreyhaines31/marketingskills) — CRO, copywriting, SEO, analytics and growth skills; the most-installed marketing pack. 🔓
- [boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills) — 32 skills for research, positioning, copy, pages, ads and email. 🔓
- [opc-skills](https://github.com/ReScienceLab/opc-skills) — skills for one-person companies: demand research, domains, banners, SEO/GEO. 🔓

## SEO & GEO (AI search)
- [SEO and GEO skills compared](../distribution/seo-geo-tools.md) — every option below plus trackers, llms.txt and schema tools, with an SEO vs GEO vs AEO FAQ.
- [claude-seo](claude-seo.md) — technical SEO, schema, E-E-A-T, GEO, backlinks and reports. 🔓
- [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) — GEO-first audit with citability scoring and AI-crawler checks. 🔓
- [seo-skills (Illyism)](https://github.com/Illyism/seo-skills) — 30 SEO skills with Ahrefs and DataForSEO workflows. 🔓
- [seo-skills (SE Ranking)](https://github.com/seranking/seo-skills) — briefs, audits and keyword clusters from live SE Ranking data. 🔓

## Animation & motion graphics
- [Claude animation skills compared](claude-animation-skills.md) — anidoodle, motion-skills, video-shotcraft, claude-animation-skills, stickman-video-director, claude-animated-shorts, anything2explainer, oil-motion, reanimate.
- [anidoodle](https://github.com/alexgreensh/anidoodle) — hand-drawn illustration, loops and scored films as code, 32 styles. 🔓
- [motion-skills](https://github.com/iart-ai/motion-skills) — 56 skills for kinetic type, data animation, explainers, Reels, WebGL and Manim. 🔓

## Video creation & editing
- [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) — Remotion product promos from 124 shot recipes. 🔓
- [Edit video with Claude Code](../guides/edit-video-with-claude.md) — connect video tools and describe edits to an agent.
- [AI video editing repos](../guides/ai-video-editing-repos.md) — open-source editors and pipelines an agent can drive.
- [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) — 180 video skills, security-graded.

## Design & frontend
- [Frontend design resource guide](../guides/cinematic-frontend-not-slop.md#frontend-skills-for-claude-code-and-codex) — how skills relate to libraries and a workflow for reviewing their output.
- [taste-skill](https://github.com/Leonxlnx/taste-skill) — art direction for websites: dealt palettes and heroes, real photographs and product UI, a hover layer, and a browser gate that fails generic layouts. Needs Node 22+ and Chrome. 🔓
- [frontend-design](frontend-design.md) — Anthropic's workflow for choosing a visual direction and implementing interfaces. 🔓
- [ui-ux-pro-max](ui-ux-pro-max.md) — design system from one prompt: 50+ styles, 161 palettes, 57 font pairings. 🔓
- [scroll-craft](https://github.com/nateherkai/scroll-craft) — scroll-driven website workflow, supporting tools and visual verification. 🔓
- [scroll-world](https://github.com/oso95/scroll-world) — generated scene/video chain scrubbed by scroll; check media requirements and costs. 🔓
- [oil-motion](https://github.com/oil-oil/oil-motion) — scroll- and cursor-driven web animation. 🔓

## Code quality & anti-slop
- [ponytail](ponytail.md) — makes the agent write ~54% less code by thinking like a lazy senior dev. 🔓
- [karpathy-skills](karpathy.md) — four rules from Andrej Karpathy that stop Claude from coding on wrong assumptions. 🔓
- [superpowers](superpowers.md) — plan-first, test-driven agentic workflow. 🔓
- [context7](context7.md) — injects up-to-date library docs so the agent stops hallucinating APIs. 🧩 🔓

## Security
- [claude-code-owasp](https://github.com/agamm/claude-code-owasp) — reviews code against OWASP Top 10:2025 and ASVS 5.0. 🔓
- [Vibe security checklist](../tools/vibe-security-checklist.md) — rules, config templates and a local scanner for AI-built web apps. 🔓

## Cost & session length
- [caveman](caveman.md) — cuts Claude output tokens by ~65% and shrinks CLAUDE.md by ~46% without losing technical accuracy. 🔓
- [context-mode](context-mode.md) — filters shell noise from context and survives Claude resets. 🔓

## Build, test & browse
- [webapp-testing](webapp-testing.md) — official Anthropic skill: tests your local app in a real Playwright browser. 🔓
- [mcp-builder](mcp-builder.md) — official Anthropic skill: guided workflow for shipping your own MCP server. 🔓
- [chrome-cdp-skill](https://github.com/pasky/chrome-cdp-skill) — lets the agent read your already-open Chrome tabs over CDP. 🔓

More: [skills that gained traction in 2026](trending-2026.md) · [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) · [awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills).

## FAQ

**What are agent skills (Claude skills)?**
An agent skill is a folder with a `SKILL.md` file that teaches a coding agent one repeatable workflow, such as an SEO audit or a video render. The agent loads it when a task matches the skill's description. Anthropic introduced the format for Claude; it is now an open format that Codex, Gemini CLI, Cursor, GitHub Copilot and other agents read too.

**Do Claude skills work in Codex, Gemini CLI or Cursor?**
Most do, because they are plain `SKILL.md` instructions. Skills that call Claude-only features (Claude Code plugins, hooks or subagents) may need changes. Check the agents named in the skill's README, and install with `npx skills add <owner>/<repo>` to choose the target agent.

**How do I install an agent skill?**
Run `npx skills add <owner>/<repo>` in your project and pick your agent, or in Claude Code run `/plugin marketplace add <owner>/<repo>` and then the `/plugin install` command from the skill's README. Restart the session if the skill does not appear.

**What is the best skill for copywriting and editing?**
Use the copywriting skill in marketingskills or ai-copywriter to draft, then an editing pass such as redpen to cut vague claims. For long-form posts aimed at Google and AI answers, claude-blog adds research and a review score.

**Are Claude skills safe to install?**
A skill can run scripts on your machine with your permissions. A 2026 Snyk study found about 13% of tested community skills had critical flaws. Read the `SKILL.md` and any install script first, and prefer skills from Anthropic or maintainers with a visible history.

Legend: 🔓 open source · 🧩 has an MCP server.

---

_Part of [Awesome Solo AI](../README.md). Found a skill that belongs here? [Contribute](../CONTRIBUTING.md)._
