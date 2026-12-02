# Chart plan (Member B draft)

Member A's EDA already uses **Figures 1–4**: 2021 ranked bars, one per indicator. The V.d figures should therefore be new chart types and continue the numbering from **Figure 5**.
Data source for every chart: `data/energy_dashboard_tidy.csv`. Cite it on every chart as "Source: World Bank WDI (IEA Energy Statistics), 2000–2021".

| Fig. | Chart | Answers | Audience | Dashboard tab |
|---|---|---|---|---|
| 5 | Slope chart: renewable share of electricity, 2001 → 2021 | RQ2: How did renewable electricity output change? | Public (lead view) + planners | Both |
| 6 | Small-multiple trend lines: 4 indicators, 2000–2021 | RQ2, RQ3: trends over time | Planners | Planner |
| 7 | Connected scatter: energy vs electricity per person, 2000 → 2021 | RQ1, RQ4: highest and lowest users, association | Planners | Planner |
| 8 | Coverage heatmap: country × year, reported or missing | Objective 3: make gaps visible | Planners | Planner |
| 9 | Ranked bar, selected country highlighted ("Where does your country stand?") | RQ1, RQ2 in plain terms | Public | Public |

Five figures plus the published dashboard meet the 4–6 requirement. Figure 9 is a polished, audience-facing version of an EDA bar chart. If the team wants more chart variety, swap it for a **choropleth map** of the 2021 renewable share, since the spec lists maps as an example.

---

## Fig. 5: Slope chart, renewable electricity share 2001 → 2021
- **Encoding:** two columns (2001, 2021), one line per country, with values labeled at both ends.
- **Why 2001:** it is the first year all eight countries report this indicator; Lao PDR has no value for 2000.
- **Color:** countries whose share went up in one color, countries whose share went down in another. The Philippines (down from 37% to 23%) is the headline story; Cambodia (6% to 56%) is the contrast. Lao PDR also fell (100% to 63%) but is still the highest.
- **Title (public):** "Some neighbors switched to renewable power; others moved away."
- **Subtitle:** "Share of electricity generated from renewable sources, 2001 vs 2021."
- **Note:** "Electricity only, not all energy use."

## Fig. 6: Small-multiple trend lines, all four indicators
- **Layout:** four panels (2×2), each with its **own y-axis and unit**. Never put a percentage and a per-person value on one axis.
- **Highlight:** the country picked in the Country filter is drawn in a strong color; the other seven are thin gray lines for context.
- **Missing years** are never shown as zero. Each reported year has a dot (Color → Markers), so a stretch of line with no dots is a gap. Only Lao PDR's renewable series has gaps: 2000, 2003–2011 and 2013–2014. The caption says so and points to the coverage heatmap.
  - Tableau's "Show Missing Values" + "Hide (Break Lines)" didn't split the lines here, because the CSV has no rows for the missing years. If you want true breaks, you'd have to add rows with blank values for those years.
- **Panel titles** include the full indicator name, unit, and WDI code.
- **Tooltip:** country, year, value with unit, and indicator definition.

## Fig. 7: Connected scatter, energy vs electricity per person
- **x-axis:** total energy use (kg of oil equivalent per person). **y-axis:** electricity use (kWh per person).
- **Both axes on a log scale**, labeled "(log scale)", because Brunei is about 10× higher than the rest and would squash the other countries into a corner.
- **Marks:** a 2000 dot and a 2021 dot per country, joined by an arrow, with a direct country label on each 2021 dot.
- **Note:** "Countries that use more energy per person also use more electricity per person. This is an association, not a cause."

## Fig. 8: Coverage heatmap
- **Layout:** rows are countries, columns are 2000–2021, and color shows reported or missing. Add an indicator filter, or show the four indicators as small multiples.
- Only renewable electricity output has gaps: 12 missing values, mostly Lao PDR.
- **Title:** "Where data is missing: gaps are shown as gaps, not as zero."
- **Colors:** a neutral color for reported and a hatched or light color for missing, never red or green.

## Fig. 9: "Where does your country stand?" (public)
- **Chart:** horizontal bars ranking the 8 countries by 2021 renewable electricity share, with values labeled on the bars.
- **Highlight:** the country picked in "Pick your country" in a strong color; the others gray.
- **Interaction:** one dropdown and nothing else. Use large text that works on a phone.

---

## Shared design rules (all charts)
- **Palette:** one accessible palette for the whole workbook, either Tableau's "Color Blind" palette or gray plus a single highlight color. Colors must mean the same thing on every chart.
- **Labels:** direct labels instead of legends wherever possible.
- **Text on every chart:** a title, axis titles with units, and the source line.
- **No dual axes.** The two percentage indicators are never combined, because they have different denominators.

---

## Build status (in `energy_dashboard.twb`)

| Fig. | Sheet | Status |
|---|---|---|
| 5 | Fig5 Renewable Slope | Done |
| 6 | Fig6 Trends | Done. Selected country is purple (#7b2cbf); others are light gray (#c9ccd1) |
| 7 | Fig7 Scatter | Done. Log axes and purple highlight; labels sit at each line's 2021 end |
| 8 | Fig8 Coverage | Done. Slate squares; blank cells mark missing values |
| 9 | Fig9 Public Rank | Done. Purple highlight, % labels, axis hidden |

**Shared pieces**
- The `Select Country` parameter (default: Philippines) drives the purple highlight in Figs 6, 7 and 9.
- `Highlight Group`, `Country Highlight`, `Year Date`, `Energy per person (kgoe)` and `Electricity per person (kWh)` are calculated fields used by those charts.

**Not done yet**
- `Dashboard 1` is empty.
- No PNG exports yet.

## Fix pass (after review)
- **Fig 8:** new `Data Status` table calc (`IF ISNULL(LOOKUP(SUM([Value]),0)) THEN "Missing" ELSE "Reported" END`) fills in every country × year × indicator cell (704 marks). Missing cells are red (#c0392b), reported cells light gray-blue (#c5cfdb). Sheet is set to Entire View with small squares so cells don't overflow. Labels no longer truncate.
- **Tooltips** rewritten in plain words with units on Figs 5–9; tooltip command buttons turned off.
- **Fig 6:** a log scale can't apply to only two panels (one shared axis, and the percentage panels contain zeros). The caption now explains that Brunei sets the scale and points to Fig 7's log view.
- **Fig 9:** title now reads "How <country> compares: share of electricity from renewable sources, 2021".
- **Not done:** Fig 7 has no end-point marker (the subtitle explains direction); Fig 5's left labels still touch their dots; Fig 8's legend title still reads "AGG(Data Status)" (to fix on the dashboard).
