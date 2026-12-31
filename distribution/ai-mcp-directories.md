# Where to submit AI tools, MCP servers and awesome lists

Choose a destination that accepts what you built. A product directory takes a website listing. An MCP registry needs a callable server or package. An awesome list has a narrower scope and a maintainer who decides what belongs.

Submission routes checked on 16 October 2026. Check the linked page again before paying or preparing a submission; intake and prices change.

## AI product directories

- [Toolify submission](https://www.toolify.ai/submit) has a paid listing form for AI tools. Review the current price and terms on that page before submitting. Its advertising and guest-post offers are separate products.
- [aitools.fyi](https://aitools.fyi) lists AI tools by category. Its Submit link currently opens [Boost My Tool](https://boostmytool.com), a paid directory-submission service. Check which destinations the service includes before buying it.
- [Stepthrough submission](https://ynteractive.com/content/ai-tools/submit) is a free form for AI tools: name, website, one-line description, category and contact, with no account or CAPTCHA. Free listings are reviewed by hand and appear in about 30 days with a followed link; an optional one-time $9 fast-track lists within 24 hours and is marked `rel="sponsored"`. The same page documents a submit API for agents.
- [Tool Index](https://toolindex.net/submit) lists AI tools, SaaS and developer software. A free listing needs a link back to Tool Index and waits about eight weeks; paid listings start at $19.99 one-time. Check the current terms on that page.

None of these listings establishes how much relevant traffic your product will receive. If budget is limited, start with the registry or curated list that matches your tool and measure visits before buying placements.

## MCP registries

- [Official MCP Registry publishing guide](https://modelcontextprotocol.io/registry/quickstart): publish metadata with `mcp-publisher` and verify your namespace. Package servers and remote-only servers have different setup steps; follow the section for your transport. The registry stores metadata rather than hosting your server.
- [Smithery publishing guide](https://smithery.ai/docs/build/publish): publish a public HTTPS server through [smithery.ai/new](https://smithery.ai/new), or distribute a local server as an MCPB bundle. The guide explains Streamable HTTP, OAuth, scanning and the metadata fallback when a scan cannot complete.
- [Glama MCP directory](https://glama.ai/mcp/servers): use Add Server in the directory and follow the requirements for your server type. Keep authentication and installation details available in your own repository or docs so readers can assess the listing.

Prepare the server name, a working setup guide, transport, authentication method, repository or package URL, and any usage costs. Check each registry's schema; they do not all ask for identical metadata.

## Curated lists and list trackers

- [Awesome MCP Servers contribution rules](https://github.com/punkpeye/awesome-mcp-servers/blob/main/CONTRIBUTING.md): accepts servers with a public GitHub repository that users can install and run. Read its scope before opening a PR, especially for a hosted-only server. Match the category, format and alphabetical order.
- [Awesome Claude Code contribution rules](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md): recommendations use its web issue form. The maintainer requires humans to submit recommendations and currently asks for a project at least 14 days old with continued development, or at least 100 stars. Check the current rules before submitting.
- [Track Awesome List](https://www.trackawesomelist.com/#contribution): request tracking by editing [config.yml](https://github.com/trackawesomelist/trackawesomelist-source/blob/main/config.yml) in a PR, or opening an issue in the source repository. Inclusion requires a request; it is not automatic.
- [Sindre Sorhus's Awesome index](https://github.com/sindresorhus/awesome): the repository currently says pull requests are temporarily disabled. Recheck its banner and [contribution rules](https://github.com/sindresorhus/awesome/blob/main/contributing.md) before preparing an application.

## Before submitting

Check for an existing listing or open submission. Give the maintainer one factual sentence, a working link, setup instructions and an accurate explanation of free access, trials and paid requirements. Disclose your affiliation with the project.

Before you write an entry for an awesome list, check that it still adds entries from outsiders. Open its closed pull requests and look for new entries from other people that were merged in the last month. If you find none, look at how the latest entries got in. Some lists take issues, and some maintainers close the pull request and add the entry themselves. In [57 LinkBunny submissions](https://getlinkbunny.com/articles/saas-github-lists) up to 30 December 2026, 23 were added, and the slowest took 17 days. Another 20 were still open after waiting longer than that.

For a tool submission, include an example someone can reproduce. For an awesome list, make sure readers can navigate the categories and reach the linked resources. After publication, compare referral visits and new stars with your previous baseline; a merged submission alone does not measure readership.

[Back to Awesome Solo AI](../README.md)
