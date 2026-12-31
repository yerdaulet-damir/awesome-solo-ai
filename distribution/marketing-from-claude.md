# Marketing and Copywriting Skills for AI Agents: Claude Code, Codex and Cursor

The fastest way to run growth work with a coding agent is to give it the same skills a marketing team would use, then wire in a couple of MCP servers for live data. These are the repos actually getting stars and commits right now, sorted from most battle tested to newer bets.

- [marketingskills](https://github.com/coreyhaines31/marketingskills) by [Corey Haines](https://github.com/coreyhaines31), the repo that kicked off the marketing skills as packages trend, with CRO, copywriting, SEO, and analytics skills you install with one CLI command. Claude Code skills, growth engineering, ~65k stars (December 2026), updated most weeks. `npx skills add coreyhaines31/marketingskills`.
- [ai-marketing-skills](https://github.com/ericosiu/ai-marketing-skills) by [Eric Siu](https://github.com/ericosiu), complete runnable workflows, not prompts, covering growth experiments, sales pipeline scoring, outbound, and content ops. Claude Code skills, scripts, SEO, ~3.1k stars.
- [openclaudia-skills](https://github.com/OpenClaudia/openclaudia-skills) by [OpenClaudia](https://github.com/OpenClaudia), 34 modular marketing skills that turn Claude Code into a full marketing department across SEO, content, email, ads, and analytics. Claude Code, Cursor, and any markdown instruction agent.
- [linkedin-skills](https://github.com/sergebulaev/linkedin-skills) by [Serge Bulaev](https://github.com/sergebulaev), writes human sounding LinkedIn posts, drafts comments, analyzes your feed, and builds a publishing cadence, all from the terminal with a draft and confirm step before anything ships. Claude Code and Codex skills, social media, ~420 stars.
- [seo-skills](https://github.com/seranking/seo-skills) by [SE Ranking](https://github.com/seranking), production SEO skills for content briefs, audits, backlink gaps, keyword clusters, schema, and GEO, documenting every API call so you can swap the data provider. Claude Agent Skills plus a remote MCP server.
- [kai-cmo-harness](https://github.com/cgallic/kai-cmo-harness) by [cgallic](https://github.com/cgallic), an AI CMO harness that starts from your repo, your product docs, pricing, and claims, rather than a blank chat box, spanning SEO, content, email, ads, and AI search visibility. Claude Code skills, newer project, ~25 stars.

## Copywriting and positioning skills

Skills that write and critique the words on your landing page, emails and ads. Checked on 2026-12-08.

- [boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills) by [boringmarketer](https://github.com/boringmarketer), 32 free skills for research, positioning, copy, landing pages, SEO, AI search, ads and email, plus a local-business pack. MIT, `npx skills add boringmarketer/boring-marketing-skills`.
- [ai-copywriter](https://github.com/mikiarlo3/ai-copywriter) by [mikiarlo3](https://github.com/mikiarlo3), a copywriting skill built on classic direct-response frameworks and a human-tone pass. MIT, `npx skills add mikiarlo3/ai-copywriter --global`.
- [redpen](https://github.com/yerdaulet-damir/redpen) by the maintainer of this list, an editing skill that rejects any headline or tagline line the reader cannot picture, cannot check, or that a competitor could also say. Use it after a writing skill, not instead of one.
- [wondelai/skills](https://github.com/wondelai/skills) by [Wondel.ai](https://github.com/wondelai), 50 skills that apply frameworks from well-known business, marketing and UX books to your own product. MIT.
- [founder-skill](https://github.com/Jakeschincariol/founder-skill) by [Jakeschincariol](https://github.com/Jakeschincariol), eleven skills that pressure-test an idea before launch: an advisory board, a marketing director, a CFO and a panel of simulated buyers. Treat simulated buyers as a brainstorm, not as market research. MIT.

## Skills for solopreneurs and app makers

- [opc-skills](https://github.com/ReScienceLab/opc-skills) by [ReScienceLab](https://github.com/ReScienceLab), agent skills for one-person companies: research user demand on Reddit, X and GitHub, compare domain prices, make banners, SEO/GEO and more, each installable as a separate plugin. The X skill uses the paid twitterapi.io service. Apache-2.0.
- [goose-skills](https://github.com/gooseworks-ai/goose-skills) by [Gooseworks](https://github.com/gooseworks-ai), growth and go-to-market skills for ads, social, content, lead generation, SEO and scraping. The skills are MIT, but most need the GooseWorks MCP server and an account with credits for live data and paid media.
- [aso-skills](https://github.com/appeeky/aso-skills) by [Appeeky](https://github.com/appeeky), App Store Optimization: keyword research, metadata and competitor analysis for indie apps. MIT.
- [app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots) by [Parth Jadhav](https://github.com/ParthJadhav), makes App Store screenshot sets end to end with AI. MIT.

For marketing videos and animated posts without footage, see [Claude animation skills](../skills/claude-animation-skills.md).

For live data, plug in an MCP server so the skills above can reach real numbers instead of guessing:

- [firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) by [Firecrawl](https://github.com/firecrawl), scrape, search, and crawl the open web into Claude for competitor teardowns and content research, with scrape and search working on the free tier without a key. MCP, ~7k stars.
- [mcp-server-typescript](https://github.com/dataforseo/mcp-server-typescript) by [DataForSEO](https://github.com/dataforseo), the official DataForSEO server exposing SERP positions, keyword volumes, backlinks, and on page data over MCP. Runs via npx, ~230 stars.

Prefer a menu over a single pick? Two curated lists stay current: [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) by [Composio](https://github.com/ComposioHQ) with a dedicated business and marketing section, and [awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) by [VoltAgent](https://github.com/VoltAgent) collecting 1000+ skills across Claude Code, Codex, Cursor, and Gemini CLI.

## FAQ

**What are the best repos for marketing with Claude?**
For a solo builder, start with [Corey Haines' marketingskills](https://github.com/coreyhaines31/marketingskills) for broad CRO, copy, and SEO coverage, then add [ericosiu/ai-marketing-skills](https://github.com/ericosiu/ai-marketing-skills) if you want full workflows for outbound and pipeline. Both install straight into Claude Code and are updated most weeks, so you get skills that match the current model behavior rather than stale prompts.

**Is there an SEO skill for Claude, and how does it get real data?**
Yes. [seranking/seo-skills](https://github.com/seranking/seo-skills) ships audit, keyword cluster, schema, and GEO skills, and it pairs with a remote MCP server so the skill can pull live rankings instead of estimating. If you already have a DataForSEO account, the official [DataForSEO MCP server](https://github.com/dataforseo/mcp-server-typescript) gives the same skills access to SERP, keyword, and backlink numbers.

**What is the best copywriting skill for Claude Code or Codex?**
For broad coverage, the copywriting skill inside [marketingskills](https://github.com/coreyhaines31/marketingskills) is the most installed. [boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills) adds positioning and page-level copy, and [ai-copywriter](https://github.com/mikiarlo3/ai-copywriter) focuses on direct-response frameworks. Run an editing pass such as [redpen](https://github.com/yerdaulet-damir/redpen) afterwards to cut vague claims.

**How do I automate social media content with Claude Code and MCP?**
For LinkedIn specifically, [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) drafts posts and comments and plans a cadence from your terminal, always showing a draft before anything goes out. Pair a writing skill with a scraping MCP like [Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server) to research what is working in your niche first, and keep a human in the loop on publishing, since most platforms restrict fully hands off automation.

---

_Part of [Awesome Solo AI](../README.md), curated by [Yerdaulet Damir](https://yerdaulet.xyz). Open-source tools, agent skills and guides for Claude Code, Codex, Gemini CLI and Cursor._
