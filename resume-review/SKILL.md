---
name: resume-review
description: Review a resume PDF the way a recruiter would, checking both the extracted text and the rendered page images, then give 1-10 scores, strengths, growth areas, and concrete recommendations. Built for CS, SWE intern and new grad resumes. Use whenever the user shares a resume or CV PDF, asks to review, critique, rate, score, roast, or improve a resume, or asks what to add or cut, even if they never say "review".
---

# Resume Review

Recruiters spend seconds on a first pass and judge the page as an image before they read the words. So review both: the text for content and errors, the rendered pages for layout and impression. Be honest and specific, never generic.

Read these when you need them:
- `references/rubric.md`: what each score from 1 to 10 means. Read it before scoring so scores stay consistent between reviews.
- `references/guidelines.md`: the resume norms this skill is based on, with sources. Read it when a recommendation needs backing.
- `references/bullet-writing.md`: the XYZ formula, metric types, strong verbs, and before and after patterns. Read it before writing any rewrite example or explaining why a bullet is weak.

## Step 1: Extract

```bash
uv run --with pymupdf python <skill-dir>/scripts/extract.py "<resume.pdf>" /tmp/resume-review
```

If `uv` is missing, use a virtualenv with `pip install pymupdf`. The script prints page count, fonts, font sizes and links, and writes `page-N.png` and `page-N.txt`. Look at every PNG and read the text. If the PDF has no extractable text, say so (ATS parsers can't read it either) and review from the images.

Target role: use what the user said, otherwise infer it (intern if graduation is more than 6 months away and no full-time role is mentioned, new grad if graduating soon). State the target in the output. If it is truly unclear, assume SWE new grad and say so.

Resume paths: never guess between several versions silently. If many resume files exist, pick the newest, say which, and offer to run another.

## Step 2: Check

Visual (from the images):
- One page unless 10+ years of experience
- Clear hierarchy, readable in 10 seconds
- Margins, whitespace, density, alignment, text running past margins, large empty areas
- Number of fonts, body text about 10pt or more
- Consistent bolding, italics, bullet style and spacing
- Columns, icons, graphics, tables, or images that hurt parsing

Format check (light, not strict):
- Compare the layout to the common CS template, Jake's Resume (single column, centered name with one contact line, small-caps section headings with a rule under each, bold org with right-aligned dates, italic role with right-aligned location, round bullets, skills as labeled lines). Other plain single-column templates are fine too.
- Name the format in the output: "Jake-style", "plain single column", or "custom". Close variants count as matching.
- A custom format is not a flaw if it is clean and parses well. Only recommend switching when the layout looks off or weird: multiple columns, sidebars, skill bars, icons, photos, text boxes, heavy color, decorative fonts, dates or headings placed inconsistently, or an unusual section order.
- When recommending a switch, point to Jake's Resume and keep it to one line in "Decide". Mention that the same content moves over easily. Do not require it.

Content (from the text):
- Header: name, email, phone, LinkedIn, GitHub or portfolio, working links, no unneeded items (full address, photo)
- Section order suits their stage (students and new grads: Education near the top)
- Bullets: strong verb, specific outcome, number, tech named, 2 to 4 per entry, one or two lines each
- Weak phrasing: "responsible for", "worked on", "helped with", unexplained buzzwords
- Skills: grouped, relevant, believable, every skill backed somewhere on the resume, tools used in bullets also appear in Skills
- Projects and experience: relevance to the target role, depth, evidence of impact
- Objective statement (outdated for students; a one-line summary is optional)
- GPA only if strong, dates and gaps, tense (current role present, past roles past)

Consistency and errors:
- Typos and grammar, capitalization of tech names (GitHub, JavaScript, PostgreSQL)
- Date, location and punctuation format, bullet endings, repeated opening verbs
- Same pattern in every entry

Technical sense check (quick and light, not an audit):
- Ask whether a recruiter would follow each bullet and whether an engineer would find it believable
- Flag unexplained jargon, acronyms or internal project names that only the author understands
- Flag combinations that do not make sense (a tool used for something it does not do, a technology that does not fit the stated task, a version or product name that is wrong)
- Flag metrics that look implausible or have no baseline ("improved performance 500%")
- Flag skills that are listed under the wrong category
- Treat these as questions to confirm, not accusations. Say "check this" and suggest wording. Do not spend more than a few lines on it, and skip it if everything reads fine.

## Step 3: Output

Use exactly this structure every time. Keep it short and scannable. Do not add other sections.

```
# Resume Review: <name or filename>
Target: <role> | Pages: <n> | Format: <Jake-style, plain single column, or custom>

## Scores (out of 10)
| Area | Weight | Score | Reason |
|---|---|---|---|
| Impact and metrics | 30% | x/10 | <one line> |
| Content and bullets | 25% | x/10 | <one line> |
| Layout and first impression | 15% | x/10 | <one line> |
| Skills and relevance | 15% | x/10 | <one line> |
| Consistency and polish | 15% | x/10 | <one line> |
| **Overall (weighted)** | **100%** | **x.x/10** | <band name> |

Biggest upside: <area, and the one change that would raise it most>

## Strengths
- <2 to 5 specific things that work, quoting the resume>

## Growth Areas
- <2 to 5 biggest gaps, most important first>

## Recommendations
### Fix now (typos and consistency)
- "<exact original>" -> "<fix>" (location)

### Decide
- <choice the user must make, with a recommended option and why>

### Add or cut
- <what to add and what to trim, tied to their stage>

### Technical check
- <items to confirm, or "Nothing unclear.">

### Rewrite examples
- Before: "<exact original>"
  After: "<rewrite>"
  Why: <which of X, Y, Z was missing or weak>
  Fill in: <placeholder to replace with a real number, or "nothing">
```

Rules:
- The overall score is the weighted sum: score times weight, added up over the five areas, rounded to one decimal (half rounds up). Weights are fixed and listed in `references/rubric.md`. Do the arithmetic, do not estimate it.
- Biggest upside is the area with the largest (10 minus score) times weight. If tied, pick the higher weight. Name one concrete change that would raise it.
- Use whole numbers for area scores. Use the rubric anchors, not gut feeling.
- Every strength and issue cites something concrete from the resume.
- Rewrite examples use only facts already on the resume. If a metric is missing, write a placeholder like `[X%]` and tell the user to fill in the real number. Never invent numbers, employers, or experience.
- Give 3 to 5 rewrite examples, from the weakest bullets, experience before projects, using the Before, After, Why, Fill in format from `references/bullet-writing.md`. If the user asks how to write a better bullet, answer from that file with the XYZ formula and one matching pattern.
- Omit a Recommendations subsection only if it has nothing in it, except Technical check, which always appears.
- Be kind but direct. Do not inflate scores to be nice and do not invent flaws.

## Add or cut by stage

- Little or no experience: add 2 to 4 strong projects (stack, problem, measurable result), a GitHub link with READMEs, relevant coursework. Other options: hackathons, open source, research, TA or tutoring, club leadership. Put Projects right after Education.
- Some internships: lead with Experience, keep the best 2 or 3 projects, drop weak or old ones, make bullets outcome focused.
- Too much: cut high school, irrelevant jobs, duplicate skills, bullets with no outcome, keep one page.
- Weak skills section: remove anything they could not discuss in an interview and add tools their bullets rely on.
- Whitespace is better than filler. Only suggest adding content that is real and strong.

## Privacy

Resumes contain personal data. Review locally and do not post the resume text or contact details anywhere unless the user asks.
