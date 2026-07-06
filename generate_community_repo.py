#!/usr/bin/env python3
"""
Generate a sustainable open-source community repository: community-kit

Focus: Long-term sustainability, global contributor growth, governance, funding, events.
"""

from pathlib import Path
import json

ROOT = Path("/Users/clarenceetnel/bonanza-oss/community-kit")

def w(path: str, content: str):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

# README
w("README.md", """# community-kit

**Build sustainable, global open source communities that last.**

A toolkit + framework for project maintainers who want to grow a healthy, diverse, and self-sustaining contributor base.

## Why this exists

Most open source projects die from contributor burnout, unclear governance, or lack of funding. community-kit gives you battle-tested templates, processes, and tooling to avoid those traps.

## Quick start

```bash
git clone https://github.com/c6zks4gssn-droid/community-kit
cd community-kit
cat docs/ONBOARDING.md
```

## What's inside

- Contributor onboarding flow
- Good first issues + labels
- Governance model (benevolent dictator → council)
- Maintainer handbook
- Documentation site (Docusaurus-ready)
- Discord + event templates
- Release & sponsorship strategy
- GitHub Sponsors + Open Collective integration
- Issue/PR templates

## Philosophy

- **Sustainability over growth** — 50 engaged contributors > 5000 drive-by stars
- **Clear ownership** — every process has a DRI (Directly Responsible Individual)
- **Transparent money** — public budget, transparent spending
- **Inclusive by default** — accessibility, timezone-friendly events, clear code of conduct

## Roadmap

See [ROADMAP.md](ROADMAP.md)

## Contributing

We follow the processes in this repo. Start with:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md)
2. Pick a [good first issue](https://github.com/c6zks4gssn-droid/community-kit/labels/good%20first%20issue)
3. Join the Discord (link in README footer)

## License

MIT + Commons Clause (see LICENSE)

## Sponsors

This project is sustained by:

- GitHub Sponsors
- Open Collective
- Corporate partners (see SPONSORS.md)

---

**Built to last. Designed for the long game.**
""")

# Core governance & process files
w("GOVERNANCE.md", """# Governance Model

## Current model: Benevolent Dictator for Life (BDFL) with Council transition path

### Phase 1 (current)
- Project Lead: @c6zks4gssn-droid
- Final say on roadmap, releases, and major decisions
- Veto power on PRs that violate core values

### Phase 2 (target: 12+ active maintainers)
- Technical Steering Committee (TSC) of 5 elected maintainers
- Project Lead becomes "Chair" with tie-break vote
- Decisions by lazy consensus + 72h veto window

### Phase 3 (target: 50+ contributors)
- Elected Governing Council (7 members, 1-year terms)
- Annual community vote
- Project Lead role becomes largely ceremonial

## Decision records

All major decisions are recorded in `/decisions/` as ADRs.

## Code of Conduct

See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (Contributor Covenant v2.1)
""")

w("MAINTAINER_GUIDE.md", """# Maintainer Guide

## Responsibilities

| Role | DRI | Time commitment |
|---|---|---|
| Project Lead | @c6zks4gssn-droid | 8-10h/week |
| Community Manager | Open | 6h/week |
| Release Manager | Rotating | 4h/release |
| Documentation Lead | Open | 4h/week |

## Onboarding new maintainers

1. Consistent high-quality contributions for 3+ months
2. Demonstrated ability to review PRs kindly and clearly
3. Sponsorship by 2 existing maintainers
4. 30-day trial period with limited permissions

## Burnout prevention

- Mandatory 4 weeks off per year (recorded in calendar)
- No one is on-call 24/7
- Public "away" status in Discord + GitHub
- Budget for mental health / coaching if needed

## Conflict resolution

1. Private conversation with Project Lead
2. Mediation by 2 neutral maintainers
3. Community vote if unresolved
""")

w("CONTRIBUTING.md", """# Contributing to community-kit

Thank you for your interest! We want contributing to feel welcoming and sustainable.

## Before you start

1. Read the [Code of Conduct](CODE_OF_CONDUCT.md)
2. Check the [Roadmap](ROADMAP.md) and [Good First Issues](https://github.com/c6zks4gssn-droid/community-kit/labels/good%20first%20issue)
3. Join the [Discord](https://discord.gg/community-kit) (optional but recommended)

## How to contribute

### Documentation & templates
- Improve onboarding docs
- Add new issue templates
- Translate docs

### Code & tooling
- Improve the CLI (`community-kit` command)
- Add new generators
- Write tests

### Community
- Answer questions in Discord
- Mentor new contributors
- Organize events

## Pull Request Process

1. Create an issue first (unless trivial)
2. Use the PR template
3. All PRs require 1 approving review from a maintainer
4. CI must pass (lint, tests, docs build)
5. Merge only after 24h "cool down" period (except hotfixes)

## Recognition

Every merged contribution is celebrated in:
- Monthly "Contributor Spotlight" post
- Hall of Fame in the docs site
- Special Discord role + badge
""")

w("ROADMAP.md", """# Roadmap 2026–2027

## Q3 2026
- [ ] v1.0 release of community-kit CLI
- [ ] 100 good first issues across 10 projects using the templates
- [ ] First Community Summit (virtual, 4h)

## Q4 2026
- [ ] Governance transition to TSC
- [ ] 5 corporate sponsors
- [ ] Documentation site in 5 languages

## 2027
- [ ] 500+ contributors
- [ ] 3 regional in-person events
- [ ] Self-sustaining budget (€50k+/year)
- [ ] Open source project incubator program
""")

# Onboarding
w("docs/ONBOARDING.md", """# Contributor Onboarding

## Day 0 – First contact
- Star the repo
- Read README
- Join Discord

## Day 1 – First contribution
1. Pick a `good first issue`
2. Comment "I'd like to work on this"
3. Maintainer assigns the issue
4. Follow the PR template

## Week 1
- Get your first PR merged
- Receive "First Contribution" badge
- Get invited to the private "Active Contributors" channel

## Month 1
- Mentor 1 new contributor
- Join a working group (docs, events, tooling, governance)

## Ongoing
- Monthly contributor sync (recorded)
- Quarterly contributor survey
""")

# Templates
w(".github/ISSUE_TEMPLATE/good_first_issue.yml", """name: Good first issue
description: Create a beginner-friendly task
title: "[good first] "
labels: ["good first issue", "help wanted"]
body:
  - type: textarea
    id: task
    attributes:
      label: Task description
      placeholder: "What needs to be done?"
    validations:
      required: true
  - type: textarea
    id: why
    attributes:
      label: Why is this good for new contributors?
""")

w(".github/ISSUE_TEMPLATE/bug_report.yml", """name: Bug report
description: Report a problem with the toolkit
labels: ["bug"]
body:
  - type: textarea
    id: steps
    attributes:
      label: Steps to reproduce
    validations:
      required: true
""")

w(".github/pull_request_template.md", """## Summary

## Type of change
- [ ] Documentation
- [ ] New feature / template
- [ ] Bug fix
- [ ] Community process

## Checklist
- [ ] I have read the [CONTRIBUTING.md](CONTRIBUTING.md)
- [ ] My PR targets the `main` branch
- [ ] I have added tests or updated docs
- [ ] I have run `community-kit lint` locally

## Screenshots / recordings (if UI or docs)

## Related issues
Closes #
""")

# Labels (documented)
w("docs/LABELS.md", """# Label System

| Label | Color | Meaning |
|---|---|---|
| `good first issue` | #7057ff | Beginner friendly, < 2h |
| `help wanted` | #008672 | Looking for contributors |
| `documentation` | #0075ca | Docs only |
| `governance` | #d93f0b | Process / decision changes |
| `funding` | #0e8a16 | Money / sponsorship related |
| `event` | #5319e7 | Community events |
| `breaking` | #b60205 | Requires major version bump |
| `needs discussion` | #cfd3d7 | Needs community input |
""")

# Milestones
w("docs/MILESTONES.md", """# Milestones

- v0.5 – Core templates + CLI skeleton (current)
- v1.0 – Production-ready toolkit + docs site
- v1.5 – Governance transition + first paid contributors
- v2.0 – Self-sustaining community (2027 target)
""")

# Discord & events
w("docs/DISCORD.md", """# Discord Integration

## Channels
- #welcome
- #general
- #good-first-issues
- #showcase
- #governance
- #events
- #maintainer-chat (private)

## Bot commands
- `/good-first` – list open good first issues
- `/mentor` – request a mentor
- `/event` – propose or RSVP to events

## Moderation
- 3-strike system
- Public ban log
- Appeals go to Project Lead + 2 maintainers
""")

w("docs/EVENTS.md", """# Community Events

## Cadence
- Monthly contributor sync (1h, recorded)
- Quarterly "State of the Community" (2h)
- Annual Community Summit (full day, hybrid)

## Formats that work
- "Office hours" with maintainers
- "Build with me" live streams
- Regional meetups (sponsored)
- Hackathons with prizes from sponsors

## Post-event
- Recording + transcript published within 48h
- Summary blog post
- Thank-you thread in Discord
""")

# Funding & sponsorship
w("SPONSORS.md", """# Sponsorship Model

## Tiers

| Tier | Amount | Benefits |
|---|---|---|
| Backer | €5–49/mo | Thank you + Discord role |
| Supporter | €50–199/mo | Logo on website + quarterly shoutout |
| Partner | €200–999/mo | Case study + priority feature input |
| Champion | €1000+/mo | Advisory board seat + co-marketing |

## GitHub Sponsors

https://github.com/sponsors/c6zks4gssn-droid

## Open Collective

https://opencollective.com/community-kit

## Transparency

- Public budget dashboard (updated monthly)
- All expenses > €200 require 2 approvals
- Quarterly financial report published
""")

w("FUNDING.yml", """github: [c6zks4gssn-droid]
open_collective: community-kit
custom: ["https://community-kit.org/donate"]
""")

# Documentation site (Docusaurus ready)
w("docs-site/docusaurus.config.js", """module.exports = {
  title: 'community-kit',
  tagline: 'Build sustainable open source communities',
  url: 'https://community-kit.org',
  baseUrl: '/',
  organizationName: 'c6zks4gssn-droid',
  projectName: 'community-kit',
  themeConfig: {
    navbar: {
      title: 'community-kit',
      items: [
        {to: 'docs/intro', label: 'Docs', position: 'left'},
        {to: 'blog', label: 'Blog', position: 'left'},
        {href: 'https://discord.gg/community-kit', label: 'Discord', position: 'right'},
      ],
    },
  },
};
""")

w("docs-site/docs/intro.md", """# Welcome to community-kit

This is the official documentation site.
""")

# Release strategy
w("RELEASE_STRATEGY.md", """# Release Strategy

## Versioning
- Semantic Versioning (MAJOR.MINOR.PATCH)
- Every merged PR gets a changelog entry via Changesets

## Cadence
- Patch releases: as needed (hotfixes)
- Minor releases: every 4–6 weeks
- Major releases: when breaking changes or major features land

## Pre-release
- 7-day release candidate period
- Community testing encouraged
- Final release only after 3+ positive reports

## Post-release
- Announcement in Discord + Twitter/X + LinkedIn
- "What's new" blog post
- Contributor thank-you thread
""")

# CI / automation
w(".github/workflows/community.yml", """name: Community Health
on:
  schedule:
    - cron: '0 9 * * 1'  # Every Monday
jobs:
  health:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Check stale issues
        uses: actions/stale@v9
        with:
          days-before-stale: 60
          days-before-close: 14
""")

w(".github/dependabot.yml", """version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
""")

print("community-kit repository generated successfully.")
print(f"Location: {ROOT}")