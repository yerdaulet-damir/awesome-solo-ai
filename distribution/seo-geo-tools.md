# SEO and GEO Skills and Tools for AI Agents: Rank in Google and Get Cited by ChatGPT

Tools that help you rank in Google and get pulled into answers from ChatGPT, Perplexity, and Google AI Overviews. First checked in July 2026; the skills section was rechecked on 2026-12-08.

## SEO and GEO skills for coding agents

The most-installed open-source SEO skills right now. All are MIT-licensed; they were built for Claude Code and most also run in Codex, Cursor and Gemini CLI.

- [claude-seo](https://github.com/AgriciDaniel/claude-seo) by [AgriciDaniel](https://github.com/AgriciDaniel), the largest SEO skill (~35k stars): 29 sub-skills and 20 sub-agents for technical SEO, E-E-A-T, schema, GEO/AEO, llms.txt, backlinks, local and international SEO, with PDF, HTML and Excel reports. [Our reference page](../skills/claude-seo.md).
- [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) by [zubair-trabzada](https://github.com/zubair-trabzada), a GEO-first audit (~12k stars): citability scoring, AI crawler access, brand authority, platform-specific fixes for ChatGPT, Perplexity and AI Overviews, and a PDF report. Installs with a shell script, so read it first.
- [seo-skills](https://github.com/Illyism/seo-skills) by [Illyism](https://github.com/Illyism), 30 `SKILL.md` skills for technical SEO reviews, Ahrefs and DataForSEO SERP workflows, backlinks and GEO. `npx skills add Illyism/seo-skills`.
- [claude-blog](https://github.com/AgriciDaniel/claude-blog) by [AgriciDaniel](https://github.com/AgriciDaniel), a blog writer that researches current sources, writes answer-first posts for Google and AI answers, and scores each draft before publishing. `/plugin marketplace add AgriciDaniel/claude-blog`.
- [gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills) by [onvoyage-ai](https://github.com/onvoyage-ai), scores a site for AEO and GEO across 16 checks and suggests framework-specific fixes (Next.js, Astro and others).
- [elmo](https://github.com/elmohq/elmo) by [elmohq](https://github.com/elmohq), a self-hostable AEO/GEO tracker that records how ChatGPT, Claude, Perplexity, Gemini, Copilot, Grok and AI Overviews mention and cite your brand; also ships a skill (`npx skills add elmohq/elmo`) and a hosted MCP server.
- [GEOInflow](https://github.com/yaojingang/GEOInflow) by [yaojingang](https://github.com/yaojingang), self-hosted analytics for AI crawler visits and AI-search referrals, so you can see which bots read which pages.

Lists to go deeper: [awesome-generative-engine-optimization](https://github.com/amplifying-ai/awesome-generative-engine-optimization) and [awesome-geo](https://github.com/luka2chat/awesome-geo).

## Data, tracking and research tools

- [SE Ranking seo-skills](https://github.com/seranking/seo-skills) by [SE Ranking](https://github.com/seranking), seven Claude skills that pull live SE Ranking data to produce content briefs, backlink gap reports, keyword clusters, and AI search share of voice. claude skill, mcp, keyword research.
- [GEO Optimizer](https://github.com/Auriti-Labs/geo-optimizer-skill) by [Auriti Labs](https://github.com/Auriti-Labs), audits how visible your pages are to ChatGPT, Perplexity, Gemini, and AI Overviews, scores citability, and generates your llms.txt. cli, python, mcp, geo.
- [DataForSEO MCP](https://github.com/dataforseo/mcp-server-typescript) by [DataForSEO](https://github.com/dataforseo), the official MCP server that hands your agent live SERP positions, keyword volumes, backlinks, and on page data. mcp, serp, backlinks.
- [AutoGEO](https://github.com/cxcscmu/AutoGEO) by [CMU](https://github.com/cxcscmu), a research framework that learns what generative engines prefer and rewrites a page to get quoted more often without changing its meaning. python, cli, research.
- [GetCito](https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool) by [ai-search-guru](https://github.com/ai-search-guru), self hosted tracker that logs how ChatGPT, Perplexity, Gemini, and Copilot answer your prompts over time and whether they mention you or a competitor. api, web app, brand tracking.
- [LLM Pulse](https://llmpulse.ai/) by [LLM Pulse](https://github.com/LLM-Pulse), tracks brand mentions, citations, sentiment, and competitor share of voice across AI search engines. api, mcp, brand tracking.
- [llms-txt-generator](https://github.com/aircodelabs/llms-txt-generator) by [aircodelabs](https://github.com/aircodelabs), a CLI and MCP tool that reads your project and writes llms.txt and llms-full.txt so models can find the pages that matter. cli, mcp, llms txt.
- [Richie.js](https://github.com/cresteem/Richie.js) by [Cresteem](https://github.com/cresteem), maps existing page content to JSON-LD and outputs schema for articles, products, FAQs, and breadcrumbs in Node or the browser. schema, json ld, cli.

## FAQ

**What is the best SEO skill for Claude Code, Codex or Cursor?**
For a free, all-in-one audit, start with [claude-seo](https://github.com/AgriciDaniel/claude-seo): it covers technical SEO, schema, E-E-A-T and GEO and exports a report. If AI search is your main goal, [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) is built around citability. If you already pay for SE Ranking, Ahrefs or DataForSEO, use [SE Ranking's seo-skills](https://github.com/seranking/seo-skills) or [Illyism/seo-skills](https://github.com/Illyism/seo-skills) so the skill works from live ranking data instead of estimates.

**What is the difference between SEO, GEO and AEO?**
SEO aims for a ranked link in Google. GEO (generative engine optimization) and AEO (answer engine optimization) aim for a mention or citation inside an AI answer from ChatGPT, Perplexity, Gemini or Google AI Overviews. The work overlaps: crawlable pages, clear structure and schema help both. GEO adds direct answers near the top of a page, quotable facts with sources, an llms.txt file and allowing AI crawlers.

**How do I get cited by AI search engines like ChatGPT and Perplexity?**
Start with a GEO tool that measures citability rather than a guess. GEO Optimizer scores a page across dozens of methods and tells you which passages ChatGPT and Perplexity are likely to quote, and AutoGEO goes further by rewriting content to match what the engines pull from. Track whether it worked with GetCito, which logs how the models answer your target prompts week over week.

**What is the fastest way to generate an llms.txt file and schema markup?**
For llms.txt, point aircodelabs' generator or GEO Optimizer at your site and it crawls your pages and writes llms.txt and llms-full.txt, the plain text index that models read to understand your structure. For schema markup, Richie.js maps your existing page content to JSON-LD for articles, products, and FAQs, which is the same structured data that feeds Google rich results and AI citations. Validate the output in Google's Rich Results Test before you ship it.

---

_Part of [Awesome Solo AI](../README.md), curated by [Yerdaulet Damir](https://yerdaulet.xyz). Open-source tools, agent skills and guides for Claude Code, Codex, Gemini CLI and Cursor._
