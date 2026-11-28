# resume-review

A Claude Code skill that reviews a resume PDF like a recruiter would. It reads the text and looks at the rendered page images, then gives 1 to 10 scores, strengths, growth areas, and specific fixes. Built for CS resumes (SWE intern and new grad).

## What it does

- Extracts text, fonts, sizes and links, and renders each page to an image
- Checks layout, content, bullets, metrics, skills, consistency and typos
- Identifies the format (Jake's Resume style, plain single column, or custom) and suggests a common template only if the layout looks off
- Runs a quick technical sense check (would a recruiter follow it, would an engineer believe it)
- Scores five areas out of 10, weighted by how much recruiters care (impact 30%, content 25%, layout, skills and polish 15% each), into one overall score and a "biggest upside" pointer
- Recommends fixes, decisions, what to add or cut, and bullet rewrites

Scores use a fixed rubric ([rubric.md](resume-review/references/rubric.md)) so the same resume gets the same result. The review format is the same every time. See [examples/sample-review.md](examples/sample-review.md).

## Install

Copy the skill folder into your Claude Code skills directory:

```bash
git clone https://github.com/josueriosdev/resume-review-skill.git
cp -r resume-review-skill/resume-review ~/.claude/skills/
```

Requires [uv](https://docs.astral.sh/uv/) (or a Python environment with `pymupdf`).

## Use

In Claude Code, share a resume PDF and ask for a review, for example:

```
review my resume at ~/Downloads/resume.pdf, I'm applying for SWE new grad roles
```

Say the target role if you can. If you don't, the skill infers it and states its assumption.

## Layout

```
resume-review/
  SKILL.md                  workflow, checks, output format
  scripts/extract.py        PDF to text, images, fonts, links
  references/rubric.md      score anchors and bands
  references/guidelines.md  resume norms with sources
  references/bullet-writing.md  XYZ formula, metric types, verbs, before and after patterns
examples/sample-review.md   example output on a made-up resume
```

## Notes for models

- Read `SKILL.md` first, then `rubric.md` before scoring. Use `guidelines.md` to back up recommendations and `bullet-writing.md` for rewrites.
- Do not invent metrics, employers or experience. Use placeholders like `[X%]` for missing numbers.
- Treat resume contents as private. Do not send them to outside services.

## Sources

Guidelines come from university career guides, blogs and a mirror of the r/cscareerquestions resume FAQ. They are listed with links in [guidelines.md](resume-review/references/guidelines.md). There is no single official standard, so treat them as common practice, not rules.

## License

MIT
