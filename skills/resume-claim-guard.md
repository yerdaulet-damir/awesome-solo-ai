# Resume Claim Guard

A reference for a skill that helps tailor a resume to a job description while keeping every claim within facts the candidate confirms.

## Source and supported agents

- Repository: [korey2028-prog/resume-claim-guard](https://github.com/korey2028-prog/resume-claim-guard)
- Skill source: [SKILL.md at the reviewed commit](https://github.com/korey2028-prog/resume-claim-guard/blob/aff5af787198ec2093e485b7041c79484ffd1ef5/SKILL.md)
- License: MIT
- Documented targets: Claude Code, Codex, WorkBuddy and web LLMs through `PROMPT.md`.

## What it does

It asks about the candidate's actual role, delivery stage, evidence for numbers and dates before drafting. The workflow maps resume claims to confirmed facts, flags unsupported or overstated claims, and prepares interview follow-up questions. It does not estimate hiring odds or contact employers.

## Install and privacy

The author documents cloning the repository into the agent's skills directory. Web-chat users can paste `PROMPT.md` and a job description. The skill says it makes no separate API calls; however, resume text, job descriptions and answers pasted into a chat are still sent to that model provider. Use redacted or fictional material when appropriate.

Read the `SKILL.md` and linked reference files before installing. The repository is MIT-licensed, but installing a skill gives its instructions influence over your agent's behavior.

## Example and limits

The upstream repository includes a fictional resume example where an unlaunched prototype and imported records had been overstated as a launched product serving 120 users. The skill author submitted this reference; the example is from the author's own repository, not an independent evaluation. Check its claims against your own records and confirm the final wording yourself.

## Review notes

Reviewed 1 December 2026 at upstream commit `aff5af787198ec2093e485b7041c79484ffd1ef5`. The skill's instructions emphasize user-confirmed facts and do not request credentials or external actions. This is a source review, not a guarantee about future changes.

[Skills index](README.md) · [Contribution guide](../CONTRIBUTING.md)
