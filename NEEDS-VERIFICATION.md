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

## New colleges from the Nov 13 check, not added yet (3)

The Nov 13, 2026 check found these programs at colleges that are not on the map. The Nov 28, 2026 check confirmed 4 of
the 10 from official pages, and they are on the map, and University of Arkansas Hope-Texarkana joined on Nov 30. Nash
and Wilson are left off by decision (below). The 3 below wait for a program page that shows the college offers it now
as a credit credential.

| # | College | Program | Why it waits | Current source |
|---|---|---|---|---|
| 1 | Black River Technical College, Pocahontas, AR | AI for Business | The official page is the college's career training site, which awards a certificate of completion for course hours. That is noncredit, and the map lists credit credentials only. | https://careertraining.blackrivertech.edu/artificial-intelligence-ai-programs/ |
| 2 | Saddleback College, Mission Viejo, CA | Artificial Intelligence (AI) Foundations certificate | Planned for 2027. Source is a committee agenda. Not in the 2026-27 catalog or its spring 2027 addendum, which list only AI courses. | https://www.saddleback.edu/sites/default/files/2026-02/2-24-26_cc_agenda.pdf |
| 3 | Spokane Falls Community College, Spokane, WA | Yearlong AI certificate | Source is a news article. The Nov 28 check found no official page. | https://www.govtech.com/education/higher-ed/spokane-falls-ccs-new-ai-certificate-focuses-on-cybersecurity-health |

## Left off the map by decision (not a data problem)

- **Nash Community College**, Rocky Mount, NC, and **Wilson Community College**, Wilson, NC, offer Wayne Community
  College's Artificial Intelligence Engineer AAS (A25710) to their students. Nash lists it in its 2026-27 catalog
  (https://www.nashcc.edu/wp-content/uploads/NCC-Catalog-2026-2027-FINAL4.pdf#page=286) and Wilson has a program page
  (https://www.wilsoncc.edu/programs/artificial-intelligence/), but Wayne awards the degree. The map counts a program
  once, at the college that awards it, so Wayne has the dot. Their partnership lines with Wayne came off on Dec 7, 2026, because they cited
  only Wayne news stories; they are listed under "Partnership lines taken off" below.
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

El Camino stays as the other end of a partnership line. County College of Morris's grant came off on Dec 7, 2026; see "Grants taken off" below.

## Announced, never on the map (2)

Moorpark checked Nov 5, 2026; Richmond checked Dec 11, 2026. Each stays off the map until an official catalog entry or program page shows the college offers it, with its award type.

| College | Program | What the source says | Source |
|---|---|---|---|
| Moorpark College, Moorpark, CA | Applied Artificial Intelligence certificate | A $3,000,000 grant "will fund" the certificate. No start term, units or award type. Not in the 2026-27 catalog's program list. | https://www.moorparkcollege.edu/news/3-million-federal-grant-brings-applied-ai-training-moorpark-college-students |
| Richmond Community College, Hamlet, NC | Associate in Applied Science in Artificial Intelligence | The Board of Trustees approved the degree on Dec 2, 2026. It "will be available starting in the 2027 Fall Semester". News story only; no college page yet. Check the 2027-28 catalog. | https://www.richmondobserver.com/stories/richmondcc-gets-green-light-to-offer-associate-degree-in-artificial-intelligence,117055 |

Moorpark College's grant came off on Dec 7, 2026; see "Grants taken off" below.

## Grants taken off until a funder source confirms them (28)

Taken off Dec 7, 2026 (`naaic-ai-map-planning#37`). Each cited only a college news story, a press release or a news
site. ADR 0001 section 4 says a grant needs the funder's own award record or page, such as the NSF Award Search, an
Education or Labor Department grantee list, or a state agency's award list. These grants are likely real; they wait
for that source. A college with no other grant, program or partnership line left the map with its grant.

A check on Dec 14, 2026 (`naaic-ai-map-planning#38`) looked for each funder source. The last column gives the result.
19 grants have a funder source. 2 (Northwest Vista and Saint Louis) have only a Labor Department news release, and
whether a funder's own release counts is not decided yet. 3 have a source with an open question, and 4 have none.
Nothing goes back on the map from this check yet: grants are not shown in the current release, and each amount still
needs checking against its source before a grant is added back.

| # | Recipient | Funder (as the source reports it) | Amount | Award date | Current source | Dec 14, 2026 check |
|---|---|---|---|---|---|---|
| 1 | Rockland Community College, NY | Title III Strengthening Institutions Program (U.S. Department of Education, administered by U.S. Department of Labor) | $3,000,000 | 2026-10-22 | https://sunyrockland.edu/2026/10/22/rockland-community-college-awarded-3-million-federal-grant-to-advance-artificial-intelligence-and-student-success/ | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 190) |
| 2 | Moorpark College, CA | Title III Strengthening Institutions Program (U.S. Department of Education, administered by U.S. Department of Labor) | $3,000,000 | 2026-10-22 | https://www.moorparkcollege.edu/news/3-million-federal-grant-brings-applied-ai-training-moorpark-college-students | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 141) |
| 3 | Santa Fe College, FL | Title III Strengthening Institutions Program (U.S. Department of Education, administered by U.S. Department of Labor) | $3,000,000 | 2026-10-19 | https://www.sfcollege.edu/news/3-million-federal-grant-to-advance-A1-education-at-santa-fe-college.html | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 275) |
| 4 | Norco College, CA | Title III Strengthening Institutions Program (U.S. Department of Education, administered by U.S. Department of Labor) | $2,995,954 | 2026-10-19 | https://www.norcocollege.edu/news/nc-human-centered-ai-grant.html | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 291) |
| 5 | St. Petersburg College, FL | Title III Strengthening Institutions Program (U.S. Department of Education, administered by U.S. Department of Labor) | $2,900,000 | 2026-10-06 | https://stpetecatalyst.com/zaps/spc-awarded-2-9-million-grant-to-advance-technology-education/ | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 4) |
| 6 | Snow College, UT | Federal grant (program not named in release) | $3,000,000 | 2026-10-05 | https://www.prweb.com/releases/snow-college-awarded-3-million-federal-grant-to-lead-rural-utahs-ai-future-302896915.html | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 84) |
| 7 | College of Southern Nevada, NV | Federal funding (program not named in release) | $2,998,756 | 2026-10-05 | https://news.csn.edu/csn-awarded-nearly-3-million-for-nexus-initiative/ | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 29) |
| 8 | Northwest Vista College, TX | U.S. Department of Labor (Strengthening Community Colleges Training Grants) | $10,400,000 | 2026-10-02 | https://www.alamo.edu/nvc/news/ccgrant/ | Decision pending: the only funder source is a Labor Department news release, https://www.dol.gov/newsroom/releases/eta/eta20260923. Whether a funder's own release counts is not decided yet. |
| 9 | Saint Louis Community College, MO | U.S. Department of Labor (Strengthening Community Colleges) | $10,800,000 | 2026-10-02 | https://stlcc.edu/insider/news/mopaact-workforce-training-grant.aspx | Decision pending: same Labor Department news release, https://www.dol.gov/newsroom/releases/eta/eta20260923. |
| 10 | Yavapai College, AZ | U.S. Department of Education (Title III SIP) | $2,700,000 | 2026-10-01 | https://www.yc.edu/v6/news/2026/10/yc-grant.html | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 268) |
| 11 | Stark State College, OH | Title III Strengthening Institutions Program (college release: U.S. Department of Labor) | $2,534,893 | 2026-09-24 | https://www.starkstate.edu/news/stark-state-receives-2-5-million-grant-to-leverage-ai-for-student-academic-and-career-success | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 298) |
| 12 | Del Mar College, TX | U.S. Department of Education (Title III Part A SIP) | $3,000,000 | 2026-09-16 | https://vikingnews.delmar.edu/del-mar-college-receives-3-million-federal-grant-to-strengthen-teaching-learning-and-workforce-preparation/ | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 58) |
| 13 | Austin Community College District, TX | Trellis Foundation | $875,000 | 2026-03-11 | https://students.austincc.edu/infohub/2026/03/11/acc-launches-ai-initiative-to-predict-student-needs-and-strengthen-workforce-training | Not found. The Trellis Foundation's site search, grant and news pages, and 2025 annual report don't mention ACC. Only the college's own post and news stories give the $875,000. |
| 14 | Dallas College, TX | U.S. Department of Education (FIPSE) | $3,300,000 | 2026-01-16 | https://www.dallascollege.edu/news/2026/fipse-grant-news-spring-2026 | Found: https://www.ed.gov/media/document/fy-2025-fipse-sp-awards-funding-summary-artificial-intelligence-112926.pdf (pp. 1, 7) |
| 15 | Columbia State Community College, TN | U.S. Department of Education (FIPSE) | $2,020,000 | 2026-01-16 | https://www.columbiastate.edu/news/details/2026/01/grant-helps-create-new-ai-division.html | Found: https://www.ed.gov/media/document/fy-2025-fipse-sp-awards-funding-summary-artificial-intelligence-112926.pdf (pp. 1, 6) |
| 16 | County College of Morris, NJ | U.S. Department of Labor via NJ Council of County Colleges | not stated | 2026-01-16 | https://www.ccm.edu/news/county-college-of-morris-awarded-ai-apprenticeship-grant-from-njccc/ | Open question: the NJ Council of County Colleges' page names CCM as pre-apprenticeship provider (https://www.njcommunitycolleges.org/news/new-jerseys-community-colleges-launch-states-first-usdol-registered-data-scientist-ai-apprenticeship-advancing-new-jerseys-innovation-economy/), but gives no amount. No Labor Department or NJ labor department award record found. |
| 17 | Central Georgia Technical College, GA | U.S. Department of Education (FIPSE) | $3,900,000 | 2026-01-06 | https://www.centralgatech.edu/cgtc-awarded-3-9-million-grant-to-enhance-education-through-artificial-intelligence | Found: https://www.ed.gov/media/document/fy-2025-fipse-sp-awards-funding-summary-artificial-intelligence-112926.pdf (pp. 1, 4) |
| 18 | Southern West Virginia Community and Technical College, WV | U.S. Department of Education (FIPSE) | $1,840,000 | 2026-01-06 | https://www.ccdaily.com/2026/01/new-fispe-awards-to-community-colleges/ | Found: https://www.ed.gov/media/document/fy-2025-fipse-sp-awards-funding-summary-artificial-intelligence-112926.pdf (pp. 1, 14) |
| 19 | Cochise County Community College District, AZ | U.S. Department of Education (FIPSE) | $1,880,000 | 2026-01-06 | https://www.ccdaily.com/2026/01/new-fispe-awards-to-community-colleges/ | Found: https://www.ed.gov/media/document/fy-2025-fipse-sp-awards-funding-summary-artificial-intelligence-112926.pdf (pp. 1, 5) |
| 20 | Eastern West Virginia Community and Technical College, WV | West Virginia Council for Community and Technical College Education (Technical Program Development Grant) | $169,440 | 2025-08-25 | https://easternwv.edu/news/eastern-wvctc-ai-grant/ | Found: https://wvctcs.edu/expanding-artificial-intelligence-training-while-meeting-other-critical-workforce-needs-in-west-virginia/ |
| 21 | Texas State Technical College, TX | Texas Higher Education Coordinating Board (TRUE 2025-27) | $198,000 | not stated | https://www.tstc.edu/blog/2026/03/30/tstc-program-bridging-creative-design-with-the-power-of-ai | Not found. The Coordinating Board's TRUE 2025-27 grantee list has 18 awards and none for TSTC. The 2024-25 list shows TSTC only in a $600,000 group award, not $198,000. |
| 22 | McLennan Community College, TX | Texas Higher Education Coordinating Board (TRUE) | not stated | not stated | https://www.mclennan.edu/news/MCC-Seeks-Employer-input-AI.html | Open question: McLennan is on the TRUE 2025-27 grantee list (https://reportcenter.highered.texas.gov/agency-publication/blank-forms-templates/texas-reskilling-and-upskilling-through-education-true-2025-27-grantees/, p. 1, row 12), but the award's field is Healthcare, not AI. Only McLennan's own page ties it to AI. |
| 23 | El Paso Community College, TX | National Science Foundation (IUSE: Innovation in Two-Year College STEM Education) | $372,377 | not stated | https://www.epcc.edu/Media/Lists/News/Article.aspx?ID=1794 | Found: https://www.nsf.gov/awardsearch/show-award/?AWD_ID=2610226 |
| 24 | Harford Community College, MD | National Science Foundation (CUE-P subaward via Education Development Center) | $99,892 | not stated | https://www.harford.edu/about/get-to-know-harford/news/2024/11-nov/nsf-subaward.php | Open question: NSF award 2436098 (https://www.nsf.gov/awardsearch/show-award/?AWD_ID=2436098) went to Education Development Center and names Harford as a partner. The $99,892 subaward is not shown on NSF. |
| 25 | Clark State College, OH | Ohio Department of Higher Education (AI Integration in Community Colleges) | $100,000 | not stated | https://www.clarkstate.edu/community/news/clark-state-earns-100-000-ai-grant/ | Not found. Searches of highered.ohio.gov and ohio.gov found no list of AI Integration in Community Colleges awards. Only college releases mention it. |
| 26 | CUNY LaGuardia Community College, NY | CUNY AI Innovation Fund | $164,181 | not stated | https://www.laguardia.edu/news/laguardia-community-college-receives-164181-in-cuny-a-i-innovation-fund-awards | Found: https://www.cuny.edu/news/cuny-awards-3-million-to-support-more-than-100-artificial-intelligence-initiatives/ |
| 27 | Northern Virginia Community College, VA | State Council of Higher Education for Virginia (SCHEV) | not stated | not stated | https://www.nvcc.edu/about/news/featured-articles/2025/AI-grant-computer-science.html | Not found. SCHEV's Fund for Excellence and Innovation page lists no recipients, and its news pages show nothing. NOVA has a separate NSF award, 2610162, for AI-assisted software development. |
| 28 | Fullerton College, CA | Strengthening Institutions Program (Title III) | $3,000,000 | not stated | https://news.fullcoll.edu/fullerton-college-and-nocccd-awarded-8m-in-federal-sip-grants/ | Found: https://www.ed.gov/media/document/fy-2026-84031a-sip-project-abstracts-114753.pdf (p. 31) |

## Partnership lines taken off until an official source confirms them (11)

Taken off Dec 7, 2026 (`naaic-ai-map-planning#37`), for the same reason: each cited only a news story. A line needs
an official source such as a signed agreement, a catalog transfer page or the funder's award record.

The Dec 14, 2026 check found an official source for 4 lines, an open question for 1, and none for 6. Partnership lines
are not shown in the current release, so nothing goes back on the map yet. Nash and Wilson stay off as map dots by
decision (see above); a source for their line doesn't change that.

| # | Colleges | Partnership as reported | Current source | Dec 14, 2026 check |
|---|---|---|---|---|
| 1 | Grand Valley State University and Henry Ford College | 17 articulation agreements: Henry Ford College computer science, software engineering and cybersecurity graduates transfer into GVSU College of Computing bachelor's degrees, including Artificial Intelligence. | https://www.gvsu.edu/gvnext/2026/gvsu-henry-ford-college-sign-first-transfer-agreement-with-17-options-for-in-demand-career-pathways.htm | Found: https://www.hfcc.edu/transfer-agreements |
| 2 | County College of Morris and Princeton University | CCM selected as one of two CCs to partner with the NJ AI Hub at Princeton and NJCCC on a DOL Registered Data Scientist AI Apprenticeship. | https://www.ccm.edu/news/county-college-of-morris-awarded-ai-apprenticeship-grant-from-njccc/ | Not found, and the line looks wrong. The NJ AI Hub and Council of County Colleges pages name CCM, but neither names Princeton University as a party. The partner is the NJ AI Hub, which is located in Princeton. |
| 3 | Central Piedmont Community College and Forsyth Technical Community College | Partnering to develop an AI robotics degree (reported by Spectrum News). | https://spectrumlocalnews.com/nc/charlotte/news/2026/10/02/forsyth-community-college-ai-program | Not found. The Spectrum article doesn't mention Central Piedmont. Forsyth's NSF award 2600140 doesn't name it as a partner either. |
| 4 | Johnston Community College and Wayne Community College | Instructional Service Agreement: JCC students complete WCC's online AAS AI Engineer. | https://www.waynecc.edu/news/wcc-partners-with-jcc-for-ai-degree | Open question: JCC's program page describes the arrangement (https://www.johnstoncc.edu/programs/artificial-intelligence-engineer.php), but JCC's 2026-27 catalog doesn't list the program, and no signed agreement was found. |
| 5 | Lenoir Community College and Wayne Community College | Instructional Service Agreement for WCC's AAS AI Engineer (WCC's fifth AI ISA). | https://www.waynecc.edu/news/wcc-to-offer-ai-program-to-lcc-students | Found: https://lenoircc.smartcatalogiq.com/en/2026-2027/lenoir-community-college-catalog/programs-of-study/aas-degrees-diplomas-certificates/artificial-intelligence-aas |
| 6 | Nash Community College and Wayne Community College | WCC extends its AAS AI Engineer degree to Nash CC students (ISA). | https://www.waynecc.edu/news/wcc-extends-ai-degree-to-nash-community-college-students/ | Found: https://www.nashcc.edu/wp-content/uploads/NCC-Catalog-2026-2027-FINAL4.pdf (pp. 286-287) |
| 7 | Wayne Community College and Wilson Community College | Partnership giving Wilson CC students access to WCC's AI (and biotechnology) programs. | https://www.waynecc.edu/news/wayne-wilson-community-colleges-partner-for-ai-biotechnology-programs/ | Found: https://www.wilsoncc.edu/wp-content/uploads/WCC-26-27-Catalog-AI-A25710.pdf (p. 1) |
| 8 | Clark State College and Southern State Community College | Co-recipients of one ODHE AI Integration in Community Colleges grant ("Implementing AI Competency into College Curriculum"). | https://www.edisonohio.edu/news/edison-state-awarded-grant-ai-integration | Not found. Same Ohio Department of Higher Education searches as grant 25. Only Edison State's news page names the shared grant. |
| 9 | Clark State College and Edison State Community College | Co-recipients of one ODHE AI Integration in Community Colleges grant. | https://www.edisonohio.edu/news/edison-state-awarded-grant-ai-integration | Not found. Same Ohio searches. Only Edison State's news page. |
| 10 | Brightpoint Community College and Virginia State University | SCHEV-funded AI-focused CS pathway (VSU lead; NOVA and Brightpoint partners). | https://www.nvcc.edu/about/news/featured-articles/2025/AI-grant-computer-science.html | Not found. Same SCHEV searches as grant 27. Only NOVA's article and an SSRN paper name Brightpoint. |
| 11 | Northern Virginia Community College and Virginia State University | SCHEV-funded AI-focused CS pathway between 2-year and 4-year institutions (VSU lead; NOVA and Brightpoint partners). | https://www.nvcc.edu/about/news/featured-articles/2025/AI-grant-computer-science.html | Not found. Same SCHEV searches. Only NOVA's article (Feb 21, 2025) and an SSRN paper. |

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

### Grants and partnership lines

1. Find the funder's own record of the award (for a line, an agreement, catalog page or award record that names both
   colleges). A college news story or press release is not enough.
2. Add the grant back to `grants` (and its id to the college's `grants` list) or the item back to `lines`, with that
   record as `source_url` and today's date as `as_of`. A college that left the map needs its `inst` entry back
   (step 3 of "How to refresh" in `README.md`) with `kind: "grant"` or `"ep"`. Add the grant's `<item>` back to
   `site/feed.xml`.
3. Run `embed` and `check`, then remove the row from this file.
