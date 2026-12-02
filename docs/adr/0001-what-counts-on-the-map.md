# 0001: What counts on the map, and how a row is verified

- **Status:** proposed. The rules below are applied today; reviewers have not signed them off yet (National-Applied-AI-Consortium/naaic-ai-map-planning#2).
- **Date:** 2026-12-02

## Context

The map answers "Who is teaching AI today?" at U.S. community colleges. People will read it as a national record, so a wrong dot costs more than a missing one. AI tools help find and read sources, and AI can make things up. So the map needs one written standard: what counts as a program, what proves it, and who decides. Reviewers sign off on this document, and any correction a visitor sends in is checked against it.

## Decision

### 1. What counts as a program

A program goes on the map only when **all** of these hold:

| Rule | Meaning |
|---|---|
| **A credential** | An AI certificate, associate degree, bachelor's degree, or AI track within a degree. A group of courses counts only when the college awards it as a credential. A single class never counts. |
| **For credit** | Noncredit and continuing-education certificates of completion stay off. |
| **Launched** | The college offers it now. Programs that are only announced, approved or planned stay off and wait in `NEEDS-VERIFICATION.md`. |
| **Sourced** | It has a `source_url` to an official college page, such as a catalog or program page, that says what the row says, and an `as_of` date for when someone checked it. |

Two more rules decide where a program shows:

- **Counted once, at the awarding college.** When one college teaches a program that another college awards, the dot goes to the awarding college. The other college can appear as a partnership line when a public source documents the partnership.
- **Community colleges only.** Universities are never dots. Their programs count only in the growth table.

### 2. Start years

- A program shows a start year only when a source dates its start, such as its first catalog listing, its first term or a launch announcement.
- A year that rests on an approval date or an approximate source is marked "needs confirmation".
- A program with no sourced start year stays on the map and shows no year. The growth table leaves it out and counts it in a note.

### 3. How a row is verified when AI is used

AI may help find candidates and read pages. **AI output is never the evidence.** The evidence is the official page, and a person has to open it.

```
candidate found ──► person opens the official college page
(AI search, news,          │
 catalogs, NSF data,       ├── page says what the row says ──► row added with source_url + as_of
 a visitor's report)       │
                           └── unclear, or not launched yet ──► NEEDS-VERIFICATION.md
                                                                    │
                                     checker confirms from the official page or the college
                                                                    │
                                              a maintainer decides: on the map, or stays off
```

1. **Find.** Candidates come from college announcements, catalog pages, NAAIC posts, the NSF Award Search (`scripts/refresh_grants_nsf.py`) and AI-assisted searches. A candidate is a lead, not a row.
2. **Check against the official page.** A person opens the college's own program or catalog page. The row is added only when that page says what the row says. A news story, a third-party list or an AI summary is not enough by itself.
3. **Park what is unclear.** Anything that fails step 2 goes in `NEEDS-VERIFICATION.md`, with the reason it is off.
4. **Second check.** Parked rows and rechecks go to a checker as a planning issue, or as the spreadsheet from `scripts/site_data.py worklist`. The checker may use an AI tool to read pages, but confirms each program against the official page, or with the college directly when the web is not clear. `scripts/site_data.py record` brings results back into `data/verification-checks.csv`. A recorded check does not change the map by itself.
5. **Decide.** A maintainer adds or changes the row by the steps in `README.md` ("How to refresh"), and the change ships in a reviewed pull request.
6. **Machine checks.** `scripts/site_data.py check` runs in CI and stops a build when a row has no source link or date, or a status other than offered. `scripts/check_links.py` finds source links that no longer answer.

Corrections that visitors send in (National-Applied-AI-Consortium/naaic-ai-map-planning#35) start at step 1. They are leads until an official page confirms them.

### 4. What never goes in

- Personal contact details (`PERSONAL` in `scripts/common.py`). A checker's notes leave out names, emails and phone numbers.
- Student data, tracking or third-party requests on the page.

## Still open

Planning issue #2 lists these. Until reviewers decide them, the rules above apply as written.

- **AI tracks:** what counts as a track, including concentrations and pathways inside a wider degree.
- **Edge credentials:** microcredentials and department-level certificates.
- **Launch evidence:** whether a college's own launch news proves a launch without a catalog or program page.

## Consequences

- The map is a minimum. Real programs can be missing until their evidence holds. Reliability outranks coverage.
- Every dot can be traced to a page a person checked, and to the date they checked it.
- Changing a rule means changing this file in a reviewed pull request. `AGENTS.md` and the About page follow it.
