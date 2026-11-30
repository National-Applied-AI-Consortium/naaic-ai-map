# Programs that need verification

From build 58c81b71 (Nov 2, 2026) the public map left out any AI program whose **launch year** had not been
confirmed from a public source. That hid 26 program rows. Since Nov 16, 2026, a program with an unknown launch year
is back on the map once its official program page shows the college offers it. It shows no launch year and is
counted in the note under the growth table.

A check of each program page on Nov 13, 2026 confirmed 19 of the 26 rows, and they are back on the map. A Nov 28,
2026 check of official catalog and program pages confirmed 5 more. The 2 rows below are still off. Neither is in
`data/naaic-map.json` or `site/index.html`.

## Still off the map (2 rows)

| # | College | Program | Why it is still off | Program source |
|---|---|---|---|---|
| 1 | Ocean County College, Toms River, NJ | Artificial Intelligence Certificate | The Nov 13 check found that the Computer Science AS page no longer lists an AI option. The Nov 28 check found AI courses but no certificate; it may be discontinued. | https://www.ocean.edu/area-of-study/artificial-intelligence-al |
| 2 | Texas Tech University, Lubbock, TX | Online Bachelor of Science in Human-Centered Artificial Intelligence | A university, so never a map dot. Its row only counted toward the growth table. | https://www.depts.ttu.edu/online/programs/bachelors/human-centered-ai/ |

## New colleges from the Nov 13 check, not added yet (6)

The Nov 13, 2026 check found these programs at colleges that are not on the map. The Nov 28, 2026 check confirmed 4 of
the 10 from official pages, and they are on the map. The 6 below wait for a program page that shows the college offers
it now as a credit credential, or for a decision on how the map treats it.

| # | College | Program | Why it waits | Current source |
|---|---|---|---|---|
| 1 | Black River Technical College, Pocahontas, AR | AI for Business | The official page is the college's career training site, which awards a certificate of completion for course hours. That is noncredit, and the map lists credit credentials only. | https://careertraining.blackrivertech.edu/artificial-intelligence-ai-programs/ |
| 2 | University of Arkansas Hope-Texarkana, Hope, AR | Certificate of Proficiency in Artificial Intelligence | The 2026-27 catalog shows a 12-credit Certificate of Proficiency stacked inside the Cybersecurity AAS, not a standalone certificate. Needs a decision on stackable certificates. | https://uaht.edu/academics/degree_plans/26-27%20AAS%20Cybersecurity%20Degree%20Plan.pdf |
| 3 | Saddleback College, Mission Viejo, CA | Artificial Intelligence (AI) Foundations certificate | Planned for 2027. Source is a committee agenda. Not in the 2026-27 catalog or its spring 2027 addendum, which list only AI courses. | https://www.saddleback.edu/sites/default/files/2026-02/2-24-26_cc_agenda.pdf |
| 4 | Nash Community College, Rocky Mount, NC | Artificial Intelligence Engineer AAS (A25710), with Wayne Community College | Nash's 2026-27 catalog lists it, but Wayne awards the degree, and Wayne's program is on the map. Needs a decision on whether a partner college gets its own dot. Nash stays the other end of a partnership line. | https://www.nashcc.edu/wp-content/uploads/NCC-Catalog-2026-2027-FINAL4.pdf#page=286 |
| 5 | Wilson Community College, Wilson, NC | AAS in Artificial Intelligence (A25710), with Wayne Community College | Wilson has a program page, but Wayne awards the degree. Same decision as Nash. | https://www.wilsoncc.edu/programs/artificial-intelligence/ |
| 6 | Spokane Falls Community College, Spokane, WA | Yearlong AI certificate | Source is a news article. The Nov 28 check found no official page. | https://www.govtech.com/education/higher-ed/spokane-falls-ccs-new-ai-certificate-focuses-on-cybersecurity-health |

## Left off the map by decision (not a data problem)

- **Bridgerland Technical College**, Logan, UT, is a less-than-2-year technical college. It is kept off the map by
  decision, not because its evidence is weak. It is still named in one public news item: the EDC "AI Across
  Careers" item on the News page (`site/news/index.html`) lists it among the five partner colleges, because EDC's
  own announcement names it. That mention is accurate to the source and was left in.

## Taken off because the program has not launched (3)

Checked Nov 4, 2026 (`naaic-ai-map-planning#1`). These programs were on the map as announced, approved or upcoming.

| College | Program | Status on the map | What the source says | Source |
|---|---|---|---|---|
| County College of Morris, Randolph, NJ | Certificate in AI & Data Science (registered apprenticeship) | Announced | Applications closed Nov 2, 2026. GovTech reports a January 2027 start. | https://www.ccm.edu/news/applications-are-open-for-ccms-ai-data-science-apprenticeship/ and https://www.govtech.com/education/higher-ed/new-jersey-community-colleges-offer-hands-on-data-science-ai-training |
| Casper College, Casper, WY | Artificial Intelligence Certificate | Launching fall 2027 | Starts in the fall 2027 semester. | https://caspercollege.edu/news/2026/10/artificial-intelligence-certificate/ |
| El Camino Community College District, Torrance, CA | AI Practitioner Certificate of Achievement | Approved | A NAAIC post says it was developed and approved, with no start term. No college source found yet. | https://www.naaic.ai/post/from-mentorship-to-momentum-a-look-at-naaics-2025-2026-institutional-mentorship-program |

County College of Morris stays in the Grants tab. El Camino stays as the other end of a partnership line.

## Announced, never on the map (1)

Checked Nov 5, 2026. This program stays off the map until a catalog entry or approved program shows its award type and units.

| College | Program | What the source says | Source |
|---|---|---|---|
| Moorpark College, Moorpark, CA | Applied Artificial Intelligence certificate | A $3,000,000 grant "will fund" the certificate. No start term, units or award type. Not in the 2026-27 catalog's program list. | https://www.moorparkcollege.edu/news/3-million-federal-grant-brings-applied-ai-training-moorpark-college-students |

Moorpark College stays in the Grants tab.

## How to verify a row and add it back

1. Open the program source above and confirm the college offers the program now, under that name. An approval, an
   announcement or a news story is not enough.
2. Add the program to the college's `programs` list in `data/naaic-map.json`, with `status: "offered"`, the program
   page as `source_url`, and `as_of`. For a college that left the map, set its `kind` back to `prog`.
3. If a public source gives the **first year the program was offered** (the earliest catalog that lists it, a class
   schedule or college page naming the first term, or an official announcement that it started enrolling), also add
   a growth row (`growth_progs`, with `conf: "high"`, `fy`, `fy_src` and `as_of`). Without one, the program shows no
   launch year.
4. Run `python3 scripts/site_data.py growth` (updates the growth table counts and its note), then
   `python3 scripts/site_data.py embed` and `python3 scripts/site_data.py check`, and look at the map locally.
5. Remove the row from this file.
