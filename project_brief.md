# Report-ready project brief

## I. Project background

Affordable and clean energy is part of Sustainable Development Goal 7. Comparing how people use energy and the share of renewables can help identify where countries follow different patterns and which trends deserve closer attention. National averages do not show access, affordability, reliability, household conditions, or the reasons behind those patterns, so the project treats the indicators as a starting point for description rather than a complete account of energy development.

## II. Statement of the problem

The project examines differences in total energy use per person, electricity use per person, renewable electricity output, and fossil-fuel energy consumption among Brunei Darussalam, Cambodia, Indonesia, Lao PDR, Malaysia, the Philippines, Thailand, and Viet Nam from 2000 through 2021. It asks how the measures compare between countries and how they changed over time, with particular attention to the distinction between renewable electricity generation and renewable energy use across the whole economy.

The project has four objectives: (1) compare the selected countries on the four measures; (2) describe their observed trends between 2000 and 2021; (3) make missing years and different measure definitions visible; and (4) communicate the results through a dashboard suited to both energy planners and the general public.

The study is limited to eight Southeast Asian countries because this makes the comparison manageable while retaining full 2021 coverage for the four selected indicators. It uses national WDI estimates, does not fill missing observations, and does not infer causes. The renewable-electricity percentage and fossil-fuel percentage have separate denominators; they cannot be added into a single energy mix. The excluded renewable-final-energy-consumption measure (EG.FEC.RNEW.ZS) has very limited coverage for this country set.

## III. Background on the dataset

The inputs are five supplied WDI indicator extracts: one CSV for energy use per capita and four ZIP archives containing an indicator CSV plus metadata files. Four indicators are used; the renewable-energy-consumption share of total final energy consumption is excluded because it is missing for most selected countries. The resulting analysis table is in long form: Country, CountryCode, Year, Indicator, IndicatorCode, Value, Unit, and Source.

The selected scope has 8 countries, 22 years, and 4 indicators, giving 704 possible rows. The prepared file has 692 observed rows. The twelve gaps are retained as missing observations, and every indicator has eight reported values in 2021. The supplied indicator metadata identifies the International Energy Agency's Energy Statistics Data Browser as the source organization. See `data/data_dictionary.csv` for field definitions and `eda_summary.md` for indicator coverage.

## V.a. Indicators and relevance

| Indicator | Code | Relevance to the project |
|---|---|---|
| Energy use (kg of oil equivalent per capita) | EG.USE.PCAP.KG.OE | Broad per-person measure of national energy use |
| Electric power consumption (kWh per capita) | EG.USE.ELEC.KH.PC | Per-person electricity consumption, shown separately from total energy use |
| Renewable electricity output (% of total electricity output) | EG.ELC.RNEW.ZS | Renewable share of electricity generation |
| Fossil fuel energy consumption (% of total) | EG.USE.COMM.FO.ZS | Fossil-fuel share of total energy consumption |

All four support descriptive comparisons relevant to SDG 7. They are not interchangeable: two are per-person amounts with different units, while the percentage measures use different denominators.

## V.b. Data preparation

For the delivered dataset, the year columns were reshaped into one Year field; the eight selected countries and years 2000–2021 were retained; values were converted to numeric; missing values were excluded from the observation table but documented; indicator code, label, unit, country code, and source were retained; and the four standardized tables were appended into one long dataset. No zeros were substituted for blanks, no estimated values were added, and no aggregation across countries was performed. The repeatable UI instructions for Tableau Prep Builder are in `README.md`.

## V.c. Initial exploratory data analysis

There are 692 observed records out of 704 expected combinations. All four measures have complete country coverage in 2021. Renewable electricity has 12 missing observations in the 2000–2021 interval; all countries are reported in 2001–2002, 2012, and 2015–2021. The other three measures have complete eight-country coverage throughout the retained period.

In 2021, Brunei Darussalam is the highest selected country for both per-person measures: 8,962.6 kg of oil equivalent per person in total energy use and 11,482.8 kWh of electricity per person. Cambodia is lowest for both (497.0 kg of oil equivalent and 725.8 kWh per person). These rankings have a large gap at the top, so a chart should label values and avoid implying that differences among the other countries are zero or negligible.

For renewable electricity output in 2021, Lao PDR is highest at 63.3%, while Brunei Darussalam is lowest at 0.0%. For fossil-fuel energy consumption, Brunei Darussalam is highest at 100.0% and Cambodia is lowest at 55.6%. These results do not mean that the renewable and fossil-fuel percentages are opposing parts of the same 100% total: the first is a share of electricity output, and the second is a share of total energy consumption.

Between 2000 and 2021, both per-person measures increased in all eight selected countries. Fossil-fuel share increased in six and decreased in two; renewable electricity share increased in four and decreased in three, with one country unchanged over the endpoints. Endpoint comparisons do not show the path between the endpoints, so trend charts are needed. These are descriptive observations, not causal findings.

Recommended preliminary views are (1) sorted country bars for 2021, separately by indicator; (2) time-series lines by country for each indicator; (3) a scatter plot of the two per-person measures for a selected common year; and (4) a coverage heatmap. See `eda_summary.md` and `README.md` for chart choices and definitions.

## Audience design notes

- **Energy planners:** need precise definitions, year and country comparisons, trends, and reporting-gap warnings. Give them the indicator names and units in tooltips and make filters easy to use.
- **General public:** need plain-language titles, a short takeaway, country comparison, and simple explanations of per-person use and renewable share. Keep the definitions visible without crowding the charts.

The course guide requires a literature review and a 10–12 page ACM-format final report. Add credible, relevant external studies in Section IV and expand the analysis with cited evidence before using this brief as the full report. Confirm the two intended audiences with the instructor if the course proposal has already fixed them.

## AI-use disclosure draft

“Generative AI assisted with drafting the project brief and Tableau Prep instructions and with writing a script to reshape the supplied WDI extracts. The team reviewed the indicator definitions, filters, prepared output, and interpretations before use.” Keep this only if it truthfully reflects the team's process, and revise it to describe any additional AI assistance.
