# Audience analysis (Member B draft)

Declared audiences: **(1) energy planners** and **(2) the general public**.
They differ in role, data literacy, and the decision they make, as the course guide requires.

All figures below come from `data/energy_dashboard_tidy.csv` (World Bank WDI; source organization IEA). Values are for 2000 and 2021.

---

## Audience 1: Energy planners

| Question | Answer |
|---|---|
| **Who are they?** | Analysts and planners at national energy agencies (e.g., the Philippine Department of Energy), regional bodies such as the ASEAN Centre for Energy, utility planning teams, and development-agency energy staff. They prepare energy plans, targets, and briefings. |
| **How familiar are they with data and charts?** | High. Comfortable with line charts, scatter plots, units such as kgoe and kWh, and indicator codes. They expect exact values, definitions, and data caveats, and they distrust charts that hide gaps or mix denominators. |
| **What decision or question do they bring?** | "How does our country compare with its neighbors, and is our trajectory moving toward SDG 7 (more renewable electricity, less fossil dependence) or away from it?" They use the comparison to benchmark, set or defend targets, and pick peer countries to learn from. |
| **Which KPIs matter most?** | All four indicators, with exact names, codes, and units: renewable electricity output (% of electricity output, EG.ELC.RNEW.ZS); fossil-fuel energy consumption (% of total energy, EG.USE.COMM.FO.ZS); electricity use per person (kWh, EG.USE.ELEC.KH.PC); and total energy use per person (kgoe, EG.USE.PCAP.KG.OE). They also want the change from 2000 to 2021 and the reporting gaps. |
| **Where and how will they view it?** | On a desktop or laptop during work, often while preparing a briefing. They have 10–15 minutes and will explore: filter by country and year, hover for exact values, and compare trends. |
| **What should they know, feel, or do afterward?** | **Know:** countries are moving in different directions. For example, Viet Nam's fossil-fuel share rose from 46% to 80% while Cambodia's renewable electricity share rose from 6% (2001) to 56% (2021). **Feel:** confident that the numbers are accurately defined and that gaps are shown honestly. **Do:** use the benchmarks to pick peer countries for closer study and to investigate the causes, which this data alone cannot show. |

**Design implications for the planner view**
- Use precise chart titles that include the indicator name, unit, and code; full definitions go in tooltips.
- Provide country, year, and indicator filters, plus a highlight on the selected country so it stands out against its peers.
- Use trend lines for 2000–2021, a ranked comparison for a chosen year, and a scatter of the two per-person measures.
- Include a coverage heatmap so gaps are visible, plus a note that missing values are not zero.
- Add a caveats panel: the two percentage indicators use different denominators and do not add to 100%, and the data shows association, not causation.

---

## Audience 2: General public

| Question | Answer |
|---|---|
| **Who are they?** | Interested citizens, students, and readers of news or social media in Southeast Asia (primarily Filipinos, for this class) who want to understand how their country's energy compares with its neighbors'. |
| **How familiar are they with data and charts?** | Low to moderate. They can read a bar chart and a simple line chart, but units like "kg of oil equivalent" and indicator codes mean little to them. Jargon and dense multi-line charts lose them. |
| **What decision or question do they bring?** | "Is my country using clean energy? How do we compare with neighboring countries?" Their decisions are personal: whether to support clean-energy policies, what to share, and what to ask their leaders. |
| **Which KPIs matter most?** | Mainly two, explained in plain words: **"How much of our electricity comes from renewable sources?"** (renewable electricity output) and **"How much electricity does one person use?"** (electricity use per person). Fossil-fuel reliance is a secondary point. |
| **Where and how will they view it?** | Often on a phone, from a shared link, for 1–3 minutes. They will scan more than explore and use one or two controls at most. |
| **What should they know, feel, or do afterward?** | **Know:** one clear headline. For example, the Philippines' renewable share of electricity fell from 37% in 2001 to 23% in 2021, while Cambodia's rose from 6% to 56%; Cambodia and Lao PDR now get over half their electricity from renewables. **Feel:** curious and engaged, and that the issue matters to them, without being alarmed. **Do:** look up their own country, share the view, and support or ask about clean-energy plans. |

**Design implications for the public view**
- Lead with a headline-style title that states the takeaway, e.g., "Some neighbors now get over half their electricity from renewables."
- Use few views: a ranked bar chart for 2021 with the viewer's country highlighted, plus one simple trend line.
- Use plain-language labels (e.g., "electricity used per person per year") and short tooltips without codes.
- Offer one control at most, a "Pick your country" dropdown.
- Make the layout phone-friendly (use Tableau's phone device layout), with large text and direct labels instead of legends.
- Add a one-line note that this measures electricity only, not all energy use.

---

## How the two views differ (summary)

| | Energy planners | General public |
|---|---|---|
| First thing they see | Comparison of the selected indicator with exact values | Headline sentence + renewable-share bar chart |
| Vocabulary | Indicator names, codes, units | Everyday words |
| Number of views | 4–5 | 2 |
| Interactivity | Country, year, and indicator filters; highlights; detailed tooltips | One "pick your country" control |
| Device | Desktop | Phone |
| Caveats | Full panel (denominators, gaps, causation) | One-line note |
