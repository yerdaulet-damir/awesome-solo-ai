# Vibe Security Checklist

An MIT-licensed set of security rules and configuration templates for AI-built web applications, with a local scanner for secrets and risky artifacts in build output.

- Source: [zColdWater/vibe-security-checklist](https://github.com/zColdWater/vibe-security-checklist)
- License: [MIT](https://github.com/zColdWater/vibe-security-checklist/blob/main/LICENSE)
- Includes: coding-agent rules, framework and hosting headers, Supabase RLS templates, and a zero-dependency Node.js bundle scanner.
- Works with: Cursor rules and templates for Next.js, Vercel, Netlify, Cloudflare, Firebase and Supabase. The repository does not provide a Claude Code skill; the framework-neutral checklist and templates can still inform a Claude-assisted review.

## Local scanner

The source repository documents running `node scripts/check-bundle-secrets.mjs ./dist` against local build output. The scanner source reviewed here reads files locally and reports matching secret patterns and artifacts. It is a heuristic check: a clean result does not establish that a bundle or application is secure.

## Hosted scanner is separate

The optional hosted VibeShield scanner is a separate service operated by the submitter's team, not part of the MIT code. Its page sends the submitted target URL to the service for scanning and sends page-use telemetry, including scan and outbound-click counts, referrer, screen size, language and time zone. The service offers paid remediation options. Check its current privacy and pricing terms before submitting a site.

The upstream checklist is a starting point, not a security audit. Read the config and SQL before copying them, adapt them to the app, and verify the resulting behavior.

Reviewed 1 December 2026 against the linked source repository. The scanner was inspected but not executed.

[Tools index](README.md) · [Contribution guide](../CONTRIBUTING.md)
