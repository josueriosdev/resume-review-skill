# Bullet writing guide

Use this to write the "Rewrite examples" section and to explain why a bullet is weak. All example bullets here are made-up illustrations of common kinds of impact, not claims about any real company or person. Never copy their numbers into someone's resume.

## The formula

Google's XYZ formula, as reported by [Inc.](https://www.inc.com/bill-murphy-jr/google-recruiters-say-these-5-resume-tips-including-x-y-z-formula-will-improve-your-odds-of-getting-hired-at-google.html): "Accomplished [X] as measured by [Y], by doing [Z]."

- **X**: the outcome (what improved or what exists now)
- **Y**: the measure (a number, a before and after, a scale)
- **Z**: the action and the tech (what you built or changed, and how)

Order is flexible. A bullet can lead with the action or the result, as long as all three are present. Keep it to one or two lines.

Example:
- X: cut checkout latency
- Y: 40% (p95 210ms to 125ms)
- Z: by adding Redis caching to a Flask service
- Bullet: "Cut checkout API p95 latency 40% (210ms to 125ms) by adding Redis caching to a Flask service handling 5K req/day"

## Rewrite format (use this every time)

Each rewrite in the report has the same four parts:

```
- Before: "<exact original>"
  After: "<rewrite>"
  Why: <which of X, Y, Z was missing or weak, in one line>
  Fill in: <any placeholder the user must replace with a real number, or "nothing">
```

Give 3 to 5 rewrites, chosen from the weakest bullets, highest weight first (experience before projects). Use only facts already on the resume. If a number is missing, use a placeholder like `[X%]` and name what to measure in "Fill in".

## What counts as impact (metric types for software)

| Type | Examples of measures |
|---|---|
| Performance | latency (p50, p95, p99), throughput, load time, query time, memory, build or CI time |
| Cost | cloud spend, compute hours, licensing, infra footprint |
| Reliability | uptime, error rate, incidents, MTTR, flaky tests removed |
| Scale | requests per second, users, accounts, regions, records, services, data volume |
| Adoption | users, teams, servers, downloads, stars, forks, repeat usage |
| Quality | accuracy, precision, recall, test coverage, bugs found, review time |
| Time saved | hours per week, manual steps removed, onboarding time, release time |
| Coverage | percent of systems, endpoints, quotas or services covered |
| Scope | team size, number of services touched, duration, cross-team work |

Prefer a before and after ("from X to Y") over a bare percentage. A baseline makes a number believable.

## Strong verbs

- Build: built, designed, implemented, developed, engineered, shipped, launched
- Improve: reduced, cut, optimized, accelerated, streamlined, increased, scaled
- Automate: automated, replaced, eliminated, consolidated, migrated
- Lead: led, owned, drove, mentored, coordinated, introduced
- Analyze: profiled, diagnosed, audited, benchmarked, evaluated, identified

Avoid starting with "responsible for", "worked on", "helped with", "assisted", "participated in", "involved in". Do not start more than two bullets in a row with the same verb.

## Before and after patterns

Backend:
- Before: "Worked on improving API performance"
- After: "Cut API p95 latency 40% (210ms to 125ms) by adding Redis caching and fixing N+1 queries in a Flask service"

Infrastructure and cost:
- Before: "Helped reduce cloud costs"
- After: "Reduced monthly AWS spend 35% ($12K) by right-sizing EC2 instances and removing unused EBS volumes across 4 services"

Reliability:
- Before: "Responsible for monitoring and alerts"
- After: "Cut incident response time from 45 to 12 minutes by building Grafana dashboards and PagerDuty alerts for 6 services"

Data pipeline:
- Before: "Built a data pipeline"
- After: "Built a Kafka and Spark pipeline processing 2M events/day, replacing a nightly batch job and cutting data freshness from 24 hours to 5 minutes"

Machine learning:
- Before: "Used machine learning to improve results"
- After: "Raised classification accuracy from 67% to 91% by fine-tuning a BERT model on 50K labeled examples"

Frontend:
- Before: "Worked on the website UI"
- After: "Cut page load time 55% (4.1s to 1.8s) by code-splitting a React app and lazy-loading images"

Mobile:
- Before: "Developed features for the app"
- After: "Shipped offline sync for a 20K-user Android app in Kotlin, reducing crash rate from 2.1% to 0.4%"

Testing and tooling:
- Before: "Wrote tests"
- After: "Raised test coverage from 38% to 82% and cut CI time 30% by parallelizing pytest suites in GitHub Actions"

Automation:
- Before: "Automated a manual process"
- After: "Automated weekly report generation in Python, saving the team 6 hours per week and removing manual copy errors"

Migration:
- Before: "Helped migrate to a new system"
- After: "Migrated 12 services from Jenkins to GitHub Actions with zero downtime, cutting average deploy time from 25 to 9 minutes"

Student project:
- Before: "Made a Discord bot for tasks"
- After: "Built a Discord bot in Python and PostgreSQL used by 40+ servers and 2,500+ members, with async queries and Docker deploys"

Hackathon or class project:
- Before: "Built an app for a hackathon"
- After: "Built a real-time transit tracker in 24 hours with React and WebSockets, placing 2nd of 80 teams"

Research or TA:
- Before: "Was a teaching assistant"
- After: "Led weekly labs for 60 students in Data Structures and graded 120 assignments, raising average lab scores 12%"

Open source:
- Before: "Contributed to open source"
- After: "Merged 5 PRs to [project] fixing a memory leak in the parser, reducing peak memory 20% on large inputs"

## When there is no number

Not every bullet has a clean metric. In order of preference:

1. Ask whether a number exists (users, size, time, count, team) and use a placeholder if so.
2. Use scope: how many services, users, files, teammates, weeks.
3. Use a concrete outcome without a number: "removed the need for manual QA on every release".
4. Use technical depth: name the hard part ("handled token limits by batching 15+ message threads").
5. If none of these apply, shorten or cut the bullet. A weak bullet costs more than it adds.

Never invent a number. Placeholders like `[X%]` are required when a figure is missing.

## Anti-patterns to flag

- Duty statements: "Responsible for...", "Worked on..."
- Vague outcomes: "improved", "enhanced", "boosted" with no measure
- Tech list with no outcome: "Used Python, React, and Docker"
- Number with no baseline: "improved performance 500%"
- Buzzwords with no detail: "leveraged cutting-edge AI synergies"
- Passive voice and weak openers: "was tasked with", "helped to"
- Several bullets starting with the same verb
- Bullets longer than two lines or shorter than half a line
- Claims an interviewer cannot probe ("ensured security")

## Quick checklist for each bullet

- Does it start with a strong verb?
- Does it name what you did and the tech used?
- Does it state a result, with a number or a clear scope?
- Would a recruiter understand it without insider knowledge?
- Would an engineer find it believable?
- Is it one or two lines?
