# Member B handoff: visualizations and dashboard

Last updated: 2 Dec 2026. Branch: `member-b/visualizations`.

This file is for whoever continues Member B's work, a person or an AI agent. It lists what Member B owns, what is done, and what is left, in order.

## 1. What Member B owns

From the course spec (`CS ELEC 3C – Data Visualization Course Project.pdf`, Parts B, C-V.d, D and F):

- **Report section V.d:** 4–6 polished visualizations, embedded and numbered, plus one short paragraph on the two audiences and how they shaped the design.
- **Published dashboard** on Tableau Public. It must visibly serve both audiences, and the working link is submitted.
- **Figure exports** (PNG) for the report and slides.
- **Audience analysis** for both audiences. It feeds the opening Audience Profile slides and the dashboard design.
- **Q&A:** defending chart choices, design and audience fit. The panelists play the two audiences.
- **Grading:** Rubric A "Data Visualization" (25 pts); Rubric B "Audience Analysis" (10) and "Dashboard Demonstration" (15).

## 2. Decisions already made (don't reopen)

- **Audiences:** (1) energy planners and (2) the general public. These come from the team proposal docx, project_brief.md and Member A's manuscript.
- **Data:** `data/energy_dashboard_tidy.csv`. Long format, 692 rows, 8 countries, 2000–2021, 4 WDI indicators. Missing values are left out, never set to zero.
- **Figure numbering:** Member A's EDA uses Figs 1–4, so Member B's figures are **Figs 5–9**.
- **Highlight color:** the selected country is **purple `#7b2cbf`** and other countries light gray `#c9ccd1`. The user chose to keep purple even though the team slide deck uses green.
- **Fig 5 start year is 2001**, because Lao PDR has no 2000 value. The user chose to keep this even though the slide deck quotes 2000 (Philippines 42.9%).
- **Figure 5 colors:** blue = renewable share went up, orange = went down, gray = about the same (±1 pt).

## 3. Files

| File | What it is |
|---|---|
| `member_b/audience_analysis.md` | Answers to the six spec questions for both audiences, plus design implications |
| `member_b/chart_plan.md` | Plan for each figure, design rules, build status and the fix-pass log |
| `member_b/energy_dashboard.twb` | Tableau workbook (Tableau Desktop 2026.2) |
| `member_b/HANDOFF.md` | This file |

The `.twb` points to the CSV at an absolute path on the original laptop (`C:/Users/joaqu/.../data`). On another machine Tableau will ask for the file: point it to `data/energy_dashboard_tidy.csv` in this repo. Better still, save a packaged copy with **File → Export Packaged Workbook** (`.twbx`), which bundles the data.

## 4. What's in the workbook

**Calculated fields:**
- `Renewable Change` and `Change Direction` (Fig 5)
- `Year Date` (Fig 6)
- `Highlight Group` and `Country Highlight` (purple highlight)
- `Energy per person (kgoe)` and `Electricity per person (kWh)` (Fig 7)
- `Data Status`, a table calc marking Missing/Reported (Fig 8)

**Parameter:** `Select Country` (default Philippines). It drives the highlight in Figs 6, 7 and 9.

**Indicator aliases:** full names with unit and WDI code.

| Sheet | Figure | Status |
|---|---|---|
| Fig5 Renewable Slope | Slope chart of renewable share of electricity, 2001 vs 2021 | ✅ Done |
| Fig6 Trends | 4 stacked panels (one per indicator), 2000–2021, selected country in purple | ✅ Done |
| Fig7 Scatter | Energy vs electricity per person, 2000 → 2021 paths, log-log | ✅ Done |
| Fig8 Coverage | Grid of country × year × indicator; red = missing | ✅ Done |
| Fig9 Public Rank | Ranked bar of renewable share, 2021, selected country in purple | ✅ Done |
| Planner View (dashboard, 1200×1700) | Title + Select Country dropdown at top; Fig6 and Fig7 side by side; Fig8 below with a "How to read this" caveats box | ✅ Built, dropdown tested |
| Dashboard 2 | Intended to become the Public View | ⬜ Was created empty and may not be in the saved file |

All five sheets have plain-language tooltips with units. Tooltip command buttons are turned off.

## 5. To-do checklist (in order)

### Step 5: Dashboards
- [x] Planner View dashboard: layout, dropdown, title, caveats box, redundant legends removed
- [~] **Public View dashboard = tab "Dashboard 2" (900x1150), partly built and saved.** Already in it: headline "Is our electricity getting cleaner?", Fig9 then Fig5 stacked, floating Select Country dropdown at top right, Highlight Group legend removed, a floating note at the bottom. **Still to fix:**
  - [ ] Delete the empty right-hand "Vertical Container" (Layout tab -> Item hierarchy; select it, Delete). It leaves charts using only ~60% of the width.
  - [ ] The floating note at y=1100 overlaps the bottom of Fig5. Move it to the top under the title or shrink Fig5.
  - [ ] Set the Select Country dropdown back to Philippines (it currently shows Cambodia).
  - [ ] Fig9 title has a double space ("share  of").
  - [ ] Rename tab to "Public View"; then add the Phone layout.
  Original checklist for this dashboard:
  - [ ] Plain-language headline title, e.g. "Is our electricity getting cleaner?"
  - [ ] Fig9 Public Rank first, then Fig5 Renewable Slope
  - [ ] Show the Select Country parameter control, labeled "Pick your country"
  - [ ] One-line note: "Electricity only, not all energy use. Source: World Bank WDI (IEA)."
  - [ ] Add a **Phone** device layout (Dashboard pane → Device Preview → Phone): Fig9 on top, Fig5 below, large text
- [ ] Optional: a cover or nav dashboard with two buttons, "For planners" and "For the public"
- [ ] Planner View: rename Fig8's legend title "AGG(Data Status)" to "Data status"
- [ ] Check Fig5's tooltip on the dashboard. It was edited, but the hover preview didn't appear when tested.

### Small polish (optional)
- [ ] Fig7: show which end is 2021 (e.g. a dot on the 2021 end); move the Indonesia label to its line
- [ ] Fig5: left-side labels touch their dots
- [ ] Fig9: hide the faint gridlines (Format → Lines → Grid Lines: None)

### Step 6: Publish
- [ ] The user signs in to Tableau Public. An agent must not create accounts or enter passwords.
- [ ] Server → Tableau Public → Save to Tableau Public (or publish from Tableau Public Desktop)
- [ ] Open the link in a browser; test the dropdown, tooltips and phone layout
- [ ] Put the working link in the report and send it to the team

### Step 7: Export figures
- [ ] Worksheet → Export → Image for each of Fig5–Fig9 → save to `figures/member_b/`
- [ ] Check Figure 9 vs Member A's Figure 3, which is also a 2021 renewable ranked bar. Decide with the team whether Fig 9 is dashboard-only (the report would then use Figs 5–8, still within 4–6).
- [ ] Ask Member A about aligning decimal places, sort direction and the orange color in their Fig 4, which clashes with orange = "went down" in Fig 5.

### Step 8: Report section V.d
- [ ] One paragraph per figure: chart type, why it fits the data and question, encoding choices (log scales, separate axes, purple highlight, red = missing)
- [ ] Short audience paragraph, based on `audience_analysis.md`
- [ ] Dashboard description plus the link
- [ ] Captions: "Figure N. … Source: World Bank WDI (IEA Energy Statistics)."
- [ ] Hand to the report editor (ACM format)

### Step 9: Presentation and Q&A prep
- [ ] Give Audience Profile slide content to the slide maker (the Who / Decision / Do-afterward rows in `audience_analysis.md`)
- [ ] Rehearse the live demo: planner tab (change country, hover, point at gaps), then the public tab (phone layout)
- [ ] Likely Q&A answers:
  - Why log scales in Fig 7? Brunei is about 10× the others.
  - Why do the % indicators not add to 100? They have different denominators.
  - Why is Brunei 0%? Its power is almost all natural gas. Cite a source for this.
  - How are gaps handled? Shown in red, not filled in or set to zero.
  - Is this causation? No, it's association only.

## 6. Open team questions

- The topic scope changed from the proposal (5 → 8 countries, 1 → 4 indicators, 1990–2023 → 2000–2021). Confirm at the Week 16 consultation that the instructor accepts this.
- The slide deck's "35% renewables goal" needs a citation in the report.
- Brunei's gas-based power explanation comes from general knowledge and needs a citation if it goes in the report.

## 7. Notes for an AI agent continuing this

- Tableau is driven through desktop control (screenshots and clicks). Tips:
  - Drags onto shelves work; resizing header columns by dragging did not register.
  - The title and caption editors accept typed text. To bold text, select it with ctrl+Home then shift+click, then press the **B** button.
  - Never paste with ctrl+V while the worksheet canvas has focus: Tableau creates a "Clipboard" data source. If that happens, Data → that source → Close.
  - Ctrl+S saves to `member_b/energy_dashboard.twb`.
- Commit only Member B's own files. Don't commit the uploaded PDFs, `DataVis Project/`, `figures/member_a_eda/`, or Tableau's `~*.twbr` temp files.
