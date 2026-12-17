# Changelog

Public builds of the map at https://naaic-ai-map.vercel.app/, newest first. Each build is named by the first
8 characters of its content hash. The hash is the SHA-256 of the sorted list of file hashes, run inside the
build folder:

```sh
cd site && find . -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum | sha256sum
```

The `site/` folder in this repo is build a93c7d7b, which is the live build.

## Unreleased (in the repo, not yet live)

- One page per college at `college/<unitid>/` (177 pages), built from the data by `site_data.py pages`. Each lists the
  college's programs with credential, source link and checked date, and has a LinkedIn share link, copy-ready post
  text, a "Copy link" button and "Info wrong? Tell us". Every page has its own title, description, canonical link and
  link-preview tags, with one shared preview card. The map's college popup and each college in the list link to the
  college's page. `sitemap.xml` lists the map and every college page (the hidden News page is no longer listed).
  `robots.txt`, the sitemap and the canonical links now use the GitHub Pages address instead of the old one; one
  setting (`BASE`) changes them all. `check` fails if the pages don't match the data.
- Program names no longer show the college's own program code in brackets, such as "(2150)" or "(AAS 3891)", in the
  college card and the list. A code stays when it is the only thing that tells two of a college's programs apart.
  Search still matches codes, and the data keeps the full names.
- The header says "Data updated" instead of "Updated", because the date is when the map's data last changed.
- Launch years are hidden until they are verified: no year next to programs in the list, no amber "needs
  confirmation" dots or count, and About no longer describes launch years. The years stay in `data/naaic-map.json`, and
  `SHOW_YEARS` in `site/index.html` brings them back. This replaces "Each program still shows its sourced launch year"
  in the review round 2 entry below.
- The "Dot color shows…" legend card is gone. Its sentence now heads the credential filter card, and each credential
  chip carries its dot color. On phones the chips wrap to a second row instead of scrolling sideways.
- Map page, review round 2: the college list is sorted by college name, not by state, and each college in it has an
  "Info wrong? Tell us" link to the feedback form with the college filled in. "Send feedback" is now a button under
  the how-to steps. After a state is clicked, its colleges list directly under the map at every window width (wide
  screens put them beside the map before). The launch-year and IPEDS completions table is removed, and About no
  longer refers to it. Each program still shows its sourced launch year in the list.
- Phones: all four credential chips above the map fit on one row at 360 px wide (they scrolled sideways before),
  and the list search box uses 16 px text so iPhones no longer zoom in when it is tapped.
- List heading: "All states · 177 colleges" no longer ends in "by 2026", left over from the removed year slider.
- Feedback form: a "Send feedback" link in the intro and About, and an "Info wrong? Tell us" link on each college card
  that opens the form with the college's name filled in.
- Map page, review round 1: the release is the map only. The Grants and News tabs and the RSS link are gone from
  the page (the pages stay in `site/` for a later release), and college cards show programs only. Partnership lines,
  their toggle and their legend entry are removed. The title names community colleges ("AI Programs at U.S. Community
  Colleges"). A short intro with three how-to steps sits above the map, the legend moves above the map and is larger,
  dots are larger (radius 2.6 → 3.6 px), and the zoom hint moves to the top centre of the map. The college list gets
  a search box (college, city, state or program), its own credential filter (kept in step with the one above the
  map), and shows 25 colleges with a "See all" button. About drops the grants and partnership-line text.
- Data: Houston City College's AI AAS no longer shows an "Also" news link (CC Daily) next to its start-year source,
  which is still its 2020-21 catalog. ADR 0001 section 4 does not accept news as evidence, and this was the only
  such link, so the site code that displayed these links is gone too
  (National-Applied-AI-Consortium/naaic-ai-map-planning#37).
- Data: the 31 start years that were dated by launch news now follow ADR 0001 section 2
  (National-Applied-AI-Consortium/naaic-ai-map-planning#37). 30 cite the first catalog that lists the program, or its
  first term. 27 of those keep their year. Three move later because the first catalog or term is later than the
  announcement: Santa Ana AI for Business 2025 → 2026, Miami Dade Applied AI (AS) 2023 → 2024, and Miami Dade AI
  Practitioner 2023 → 2024. Florida State College at Jacksonville's AI Systems Technology (AS) has no official source
  for its start yet, so it shows no year; the program stays on the map. Growth table: 2023 goes from 10 to 8 programs,
  2024 from 22 to 21, 2025 from 36 to 34, 2026 from 65 to 64.
- About: "What counts as a program" adds the credit rule (noncredit certificates and graduate programs do not count)
  and says a press release or news story is not enough. Method: launch years come only from a first catalog listing
  or first term, never a launch announcement; grants come from the NSF Award Search and funders' own award pages.
  Data sources drops press-release announcements. Follows ADR 0001
  (National-Applied-AI-Consortium/naaic-ai-map-planning#37).
- Data: 28 grants and 11 partnership lines are off the map until an official source confirms them
  (National-Applied-AI-Consortium/naaic-ai-map-planning#37). Each cited only a college news story, a press release or
  a news site, which ADR 0001 section 4 no longer accepts. They are listed in `NEEDS-VERIFICATION.md` for a checker.
  The Grants tab goes from 51 to 23 grants, the feed from 51 to 23 items, and partnership lines from 35 to 24. 18
  institutions that had nothing else on the map left it with them. The Brunswick and Wayne line stays, now citing
  Brunswick's Instructional Service Agreement. Programs are unchanged: 177 colleges, 274 programs.
- Data: four partnership lines and one grant no longer cite Miami Dade College press releases
  (National-Applied-AI-Consortium/naaic-ai-map-planning#37). The two CUE-P lines cite NSF award 2433939, whose
  abstract names the three partner colleges. The two consortium lines cite naaic.ai/about ("Led by Miami Dade
  College, Houston City College and Maricopa Community Colleges"), and their text now says just that. The $324,326
  supplement cites NSF award 2350120, where it is the difference between obligated and estimated funds.
- Data: three programs now cite an official college page instead of a press release, per the rule that press
  releases are never evidence (ADR 0001, section 4; National-Applied-AI-Consortium/naaic-ai-map-planning#37). Santa
  Ana College's AI for Business AS cites the 2026-27 catalog (program code SAC.BAAI.AS). Harper College's AI and
  Cloud Computing AAS and its Computer Vision/Deep Learning Specialist certificate (renamed to the college's title)
  cite Harper's program pages. All three stay on the map; counts are unchanged. Their start years still rest on
  launch news and are part of the same cleanup.
- Map page: the timeline is tabled for now. The play button, year slider and year ticks are gone, and the map
  always shows today's view. The new-in-year ring, which only worked with the slider, never went live and is removed
  with it (National-Applied-AI-Consortium/naaic-ai-map-planning#34, #8). The growth table is unchanged.
- Map page: the college list no longer labels programs "start year not found". A program with no sourced start
  year shows no year. The counter drops the matching count.
- Repo: `docs/adr/0001-what-counts-on-the-map.md` records what counts as a program, what proves it, and how a row
  is verified when AI is used. `AGENTS.md` points to it (National-Applied-AI-Consortium/naaic-ai-map-planning#2).
- About: opens with the question the map answers, "Who is teaching AI today?", and what it offers faculty and
  government and industry leaders. A new "What counts as a program" section publishes the inclusion rules: AI
  credentials a college awards, launched and shown by an official college source, each with a source link and a
  checked date. The Method text now matches how launch years work (programs with no sourced year stay on the map;
  the old text said they were left off) and how dot color works while a credential
  filter is on. The page title and description lead with the same question
  (National-Applied-AI-Consortium/naaic-ai-map-planning#10).
- Repo: `scripts/site_data.py worklist` exports a verification worklist, a CSV with one row per program on the map
  and per program row in `NEEDS-VERIFICATION.md`, for someone without repo access to check. `site_data.py record`
  brings the filled-in results back into `data/verification-checks.csv` (outcome, method and date of each check, no
  personal contact details), and `check` validates that file (National-Applied-AI-Consortium/naaic-ai-map-planning#5).
  The live map doesn't change.

## Dec 1, 2026

### a93c7d7b: 9 programs from the Nov 28 check, UA Hope-Texarkana, Hennepin catalog names, one-row chips on phones (current)

- Map: University of Arkansas Hope-Texarkana joins the map with its AI Certificate of Proficiency (12 credits,
  2026-27 catalog). It is a stackable certificate inside the Cybersecurity AAS, with its own state award code, so it
  counts like NorthWest Arkansas's Certificate of Proficiency. The map now shows **177 colleges and 274 programs**,
  and the note under the growth table counts 211 programs with no sourced launch year.
- `NEEDS-VERIFICATION.md`: Nash and Wilson move to "Left off the map by decision". They offer Wayne's AI Engineer AAS,
  which Wayne awards, so they stay partnership lines.
- Map: 9 programs join the map after a Nov 28, 2026 check of official catalog and program pages
  (National-Applied-AI-Consortium/naaic-ai-map-planning#33). 5 colleges join the map: Long Beach City College and
  Southeast Community College (new), and Mississippi Gulf Coast, UCNJ Union College and Central Georgia Technical
  College (already shown for a partnership or a grant). Northwest Vista, Daytona State (2) and West Los Angeles gain a
  program. The map now shows **176 colleges and 273 programs**, and the note under the growth table counts 210
  programs with no sourced launch year. 3 rows stay in `NEEDS-VERIFICATION.md` for lack of an official page, and
  Black River Technical College's certificate stays off because it is noncredit.
- Map: Hennepin Technical College's AAS and certificate take their 2026-27 catalog names, "Artificial Intelligence
  Associate of Applied Science" and "Artificial Intelligence Occupational Certificate". All 3 Hennepin programs,
  including the Diploma, now link to their own catalog pages.
- Growth table: Tallahassee State College's AI Practitioner row is dated Nov 13, 2026, the check that updated its link.
- Map page: on screens narrower than 600px, the credential filter chips use short labels ("All", "Certificate",
  "Associate", "Bachelor's") on one row, so they no longer push south Florida below the first screen. Below about
  340px the row scrolls sideways. "Updated" moves to Nov 30, 2026.

## Nov 18, 2026 (2)

### 5b52939c: Hillsborough, Hennepin, UH Maui, Houston, Bristol and St. Petersburg fixes

- Map: Hillsborough Community College is renamed Hillsborough College, its current name, and its program links to the
  college's new site (hcfl.edu). Tallahassee State College's AI Practitioner certificate links to the 2026-27 catalog.
  Hennepin Technical College's 3 programs, all named "Artificial Intelligence", are now named by award: AAS, Diploma
  and Certificate.
- Map page: "Updated" moves to Nov 18, 2026.
- Map: University of Hawaiʻi Maui College leaves the map. Its ABIT BAS is real, but the program page lists AI/Machine
  Learning only as an interest, not as a focus area the college awards. The map now shows **171 colleges and 264
  programs**, and the note under the growth table counts 201 programs with no sourced launch year.
- Map: Houston City College's noncredit "AI Essentials" is removed, because the map lists credit credentials only.
- Map: Bristol Community College's associate degree is renamed "Artificial Intelligence, AAS" (was "Applied Artificial
  Intelligence"), and St Petersburg College is now "St. Petersburg College", in the map, Grants tab and RSS feed.

## Nov 18, 2026

### d579118d: 121 programs back or added, 67 new colleges, state-level hover and zoom, new heading
- Map: 19 of the 26 programs hidden since build 58c81b71 for an unconfirmed launch year are back, after a Nov 13, 2026
  check of each program page. 11 colleges return to the map, and 6 colleges already on it gain a program. The map now
  shows **105 colleges and 164 programs** (was 94 and 145). The restored programs show no launch year, so the note
  under the growth table now counts 101 programs with no sourced launch year (was 82). The growth table's yearly
  counts don't change.
- Map: the restored programs link to their current program pages, and some names follow those pages.
- `NEEDS-VERIFICATION.md` now lists the 7 rows still off the map and why. A program no longer needs a sourced launch
  year to be on the map, only an official page showing it is offered.
- Map: 18 more programs at 16 colleges already on the map, from the same Nov 13 check: 1 bachelor's (Broward's Data
  Analytics & AI BAS), 4 associate degrees or AI tracks, and 13 certificates. The map now shows **105 colleges and 182
  programs**. 4 colleges move up a credential type in the map filter: Broward (to bachelor's), and Davidson-Davie,
  Estrella Mountain and Stark State (to associate). The new programs show no launch year, so the note under the
  growth table now counts 119.
- Map: 67 colleges join the map with 84 programs, from the same Nov 13 check. 57 are new to the data and 10 were
  already in it as grant or partner colleges. The map now shows **172 colleges and 266 programs**. The new programs
  show no launch year, so the note under the growth table now counts 203. New Mexico State University-Dona Ana is
  renamed Doña Ana Community College, its current name.
- `NEEDS-VERIFICATION.md` lists 10 more programs from the check, at colleges not on the map, that wait for a program
  page.
- Map page: "Updated" moves to Nov 16, 2026.
- Both pages: the heading is now "AI Program Momentum Across the U.S.", and the map page adds the line "AI programs at
  community colleges nationwide. Not a measure of NAAIC's impact." Page titles follow.
- Map, national view: pointing at a state highlights the whole state and shows one tooltip with its college count by
  highest credential. A click anywhere in a state zooms to it. College dots open only after zooming in. Before, dots
  caught the pointer, so a state full of dots, such as Florida, could not be zoomed.
- Map: stronger fills for the hovered state and the zoomed state, and the other states fade while zoomed. The zoomed
  state's college list is grouped by highest credential.
- Repo: a manual GitHub Pages deploy workflow (`.github/workflows/pages.yml`). It changes nothing live until a
  maintainer runs it.

## Nov 11, 2026

### 8c4e8669: Atlantic Cape and NWACC program names
- Map: 2 programs are renamed to match their sources. Atlantic Cape's is now "Computer Programming AAS, Artificial
  Intelligence & Machine Learning Option" (was "Associate Degree in Applied Science, Artificial Intelligence and Machine
  Learning"), in the map and the growth table. NorthWest Arkansas's is now "Certificate of Proficiency in Artificial
  Intelligence" (was "Artificial Intelligence in the Workplace - Certificate of Proficiency"). Nothing else changes.

## Nov 10, 2026

### 260603c3: 5 source links fixed, Lanier Tech's program name
- Map: 5 programs have new source links because their old pages had moved or weren't program pages. Mitchell's
  A25590AI and Lanier Tech's AI and Automation certificate now link to their 2026-27 catalogs, and Chandler-Gilbert's
  AAS 3891 to the Maricopa district catalog. Laramie County's AI AAS and NorthWest Arkansas's Certificate of Proficiency
  now link to their program pages.
- Map: Lanier Tech's program is renamed to match its catalog: "Artificial Intelligence and Automation Technical
  Certificate of Credit" (was "AI and Automation, Technical Certificates of Credit"). Nothing else about the 5 programs
  changes.
- Map page: "Updated" moves to Nov 10, 2026.

### 5cc55868: Atlantic Cape sourced to its catalog, data check for launched programs
- Map: Atlantic Cape Community College's AI & Machine Learning option now shows as offered. Its source is the 2026-27
  catalog, which lists it as an option in the Computer Programming AAS starting Fall 2026. Its first AI courses (AIML)
  are scheduled for Spring 2027. The map still shows **94 colleges and 145 programs**.
- Map page: "Updated" moves to Nov 9, 2026.
- Data check: `site_data.py check` now stops on a program whose status isn't "offered", so an announced or
  upcoming program can't reach the map. Nothing in `site/` changes.

## Nov 5, 2026

### f48edf6b: credential filter, 3 colleges off the map, confirmed programs
- Map page: a credential filter shows colleges with a certificate, associate degree or bachelor's degree, including when it
  isn't their highest credential. It works with the state view and year slider, using each matching program's own start year.
  The map, college list and counts follow it, and a college's details mark which programs match. All dots take the selected
  credential's color while it is on. The growth table doesn't change.
- News: the EDC "AI Across Careers" item no longer names Bridgerland Technical College, which is kept off the map.
  Its headline now reads "EDC and community colleges launch NSF-funded AI Across Careers" and it lists Green River,
  Bunker Hill, Nashville State and Harford.
- Map: County College of Morris, Casper College and El Camino came off because their programs have not launched. The map
  now shows **94 colleges and 145 programs** (was 97 and 148). See NEEDS-VERIFICATION.md.
- De Anza's Applied AI degree and certificate now show as offered, based on its program page and Fall 2026 class listing.
- Blinn's two AI degrees now show as offered. Its Fall 2026 schedule lists ITAI 1370, a first-semester course in both degree plans.
- Map page: an "As featured in" section is ready for the first feature. It stays hidden until `featured` in the data has
  an entry, so nothing changes on the page yet. `site_data.py check` stops on an incomplete entry or a logo that isn't embedded.
- Growth table: the IPEDS row now says what it counts: first majors at all colleges and universities, at every award
  level, mostly master's degrees. All six figures were rebuilt from the NCES files and match, so none changed; their "as of"
  date moves to Nov 4, 2026. Community college figures are in `data/` and not on the site. See `docs/ipeds-cip-11.0102.md`.
- The note under the growth table now shows 82 programs with no sourced launch year. It showed 89, which didn't match the
  data, and `site_data.py` now calculates and checks it.

## Nov 3, 2026

### e49c218b: new grants, news and one new college
- County College of Morris (NJ) is added to the map with its Certificate in AI & Data Science (status: announced, no
  launch year yet). The map now shows **97 colleges and 148 programs** (was 96 and 147).
- Two new grants: Johnston Community College ($150,000 from the Gates Foundation, Oct 2026) and Fullerton College
  ($3,000,000 Title III Strengthening Institutions Program, no award date given). Both are in the Grants tab and the RSS feed.
- Bunker Hill, Nashville State, Green River and Harford community colleges are listed as partner colleges in EDC's
  "AI Across Careers" NSF project. They appear as partners, not as map dots, unless they also have an AI program.
- News page: 4 new October items (NAAIC turns two, Fullerton, County College of Morris, Johnston). 24 items in total.
- Month-only grant dates now show as "Oct 2026" instead of "Invalid Date".
- College type labels: less-than-2-year technical colleges and bachelor's-granting community colleges get their own
  labels. No existing label changed.

### 3e8ecec0: hover box and college details popup
- Hovering a single dot on a computer shows a small dark box with the college name and its highest credential.
  Clicking the dot opens its details.
- College details now open in one dark popup everywhere (map dots, lists, the full list below the map, Grants cards
  and partner links), with sections for Programs, Grants and Partners and a link to the college on College Navigator.
  A back arrow returns to the list you came from.
- On phones, the details dock at the bottom of the screen and the map scrolls so the dot stays visible.
- Long college names in lists wrap onto two lines instead of being cut off.

## Nov 2, 2026

### a2c82bd5: popup list and simpler dots
- "Location: IPEDS" now opens the college's page on College Navigator instead of downloading the IPEDS data file.
- Every dot is a solid fill in its credential color. The teal "new this year" ring, the hollow dots and their two
  legend rows are gone.
- The counter reads "96 colleges on the map" for 2026. Earlier years read "N colleges with a sourced AI program by YEAR".
- Tapping or hovering where several dots overlap opens a compact dark "N colleges here" list.
- Visible keyboard focus ring fixed.

### 62353ad9: smaller dots, spread apart (first public build with the 58c81b71 fixes)
- Dots are about 60% of their old size, and dots that overlap in a metro area are pushed apart until they just touch.
  Only the display moves; the stored locations do not change. The tap target grew to 44 px.
- The link under the legend fits on one line: "Full list of colleges and programs".
- Clearer legend labels.
- Also carries every change from 58c81b71 below, which was never published on its own.

### 58c81b71: quick fixes, programs needing confirmation taken off (built from f302afca)
- **Programs whose launch year still needs confirmation are hidden.** 26 program rows that rested only on news
  coverage, an approval date or a first-term mention were taken off the map, the college list and the growth table.
  14 colleges left the map (110 to 96 colleges, 172 to 147 programs). See NEEDS-VERIFICATION.md.
- Dot color shows the highest AI credential a college offers: certificate, associate degree or bachelor's degree.
- The legend and the About page explain the dotted partnership lines.
- The numbered "group of nearby colleges" bubbles are gone; every college is its own dot.
- The growth table has one "United States" row.
- A link under the legend jumps to the full list of colleges and programs.
- New About section, "How this map is updated": updates are not automatic, every addition is checked against its
  public source, and a person approves each version before it is published.

## Oct 31, 2026

### f302afca: accessibility and news batch
- Stronger color contrast for the focus ring, state labels, partnership lines and the "new" ring (all checked against
  WCAG ratios in light and dark mode).
- News page: teal accent instead of gold, keyboard-reachable source links, and its Grants and About links open
  those tabs on the map page.
- Larger tap areas on grant card links. Unused correction-form styles removed.
- The page heading is "AI in Community Colleges" on both pages.
- NAAIC mentorship lines read "NAAIC 2025-26 Institutional Mentorship cohort. NAAIC has mentored 16 colleges to date."
- NAAIC's reach figures updated from NAAIC's "NAAIC Turns 2" post. 20 news items.
- Replaced an earlier candidate of the same batch (5177cff6) that was never published.

## Oct 30, 2026

### 3d6fe451: menu order
- The top menu on both pages reads News, Map, Grants, About. Nothing else changed.

### a219cf1c: news page grows to 21 items
- 19 news items added, grouped by month, with filter chips for Programs, Grants, Partnerships, Policy and Events.
- The National AI Conference 2027 card is dated Oct 27, 2026.
- Houston City College's bachelor's degree start-year link was replaced (the old page no longer exists).
- News summaries are no longer cut to two lines, so nothing is clipped on narrow phones.

## Oct 29, 2026

### d1642c23: News page launched
- New page at /news/ with NAAIC news items (2 at launch: the National AI Conference 2027 at Houston City College and
  Community College Daily's story on NAAIC's free AI faculty training). A News tab links to it from the map.
- Added robots.txt and sitemap.xml.

## Oct 26, 2026

### 92aab814: October 26 data batch
- 6 colleges added: Rockland Community College (NY), Santa Fe College (FL), Moorpark College (CA) and Norco College
  (CA) for new grants; Casper College (WY) for its AI Certificate launching fall 2027; Henry Ford College (MI) as a
  partner of Grand Valley State University.
- 4 new grants, with the federal funder named the same way on every Title III grant.

## Oct 25, 2026

### 307722ac: two-way light and dark switch
- The theme button switches between light and dark with a single icon. With nothing chosen, the page follows the
  device setting.

### c8b473ac: dark mode and the October 19 data
- Dark mode that follows the device setting, plus a theme button in the header.
- "Tap a state to zoom" on phones; "Click a state to zoom" on computers.
- Data added on Oct 19 (first published here): 6 new programs, including Eastern West Virginia Community and Technical
  College's AI Certificate in Applied Science and its grant. 171 programs and 45 grants.
- St. Petersburg College's grant names its funder (Title III Strengthening Institutions Program).
- Internal notes that were hidden in the page source were removed, along with the inactive "Suggest a correction"
  buttons and placeholder About text. The RSS feed links point to the live address.
- Includes the unpublished Oct 19 to Oct 25 builds 1bfb47ad, 3b1a2046 and a2f1cf6b.

## Oct 8 to Oct 12, 2026

### First public versions
- The map went live at naaic-ai-map.vercel.app with AI programs, grants since Jan 1, 2024, and documented
  partnerships at community colleges, each linked to a public source. The Oct 12 version ("Updated Oct 12, 2026")
  listed 165 programs and 44 grants, with 108 colleges on the map. No build hashes were recorded for these versions.
