# Energy use and the shift to renewables: Southeast Asia

This folder contains an analysis-ready World Bank dataset, a data dictionary, a first-pass EDA note, a small interactive dashboard preview, and the source script used to assemble them. It is a project starter pack, not a published Tableau workbook.

## Project question and problem statement

**Problem statement.** Southeast Asian countries differ in how much energy people use and in how much renewable energy contributes to electricity output. These differences matter to SDG 7 (Affordable and Clean Energy), but a single headline number can hide both variation between countries and change over time. This project compares eight countries using consistent per-person consumption measures and two clearly defined energy-share indicators, so readers can see where the countries differ and how their reported indicators changed from 2000 to 2021.

**Main question:** How did energy use per person, electricity use per person, renewable electricity output, and fossil-fuel energy consumption differ across the selected Southeast Asian countries from 2000 to 2021?

**Supporting questions**

1. Which selected countries reported the highest and lowest energy use per person and electricity use per person in the latest common year, 2021?
2. How did renewable electricity output change in each selected country over time?
3. How did the reported fossil-fuel share of total energy consumption change, and how does it compare across countries?
4. Do countries with higher total energy use per person also tend to have higher electricity use per person in the same year? This is descriptive association, not cause and effect.

**Objectives:** compare the four indicators across countries; describe their trends and reporting gaps; identify contrasts worth investigating; and present the results in a clear, interactive dashboard for energy planners and the general public.

## Scope and limitations

- Countries: Brunei Darussalam, Cambodia, Indonesia, Lao PDR, Malaysia, Philippines, Thailand, and Viet Nam.
- Years: 2000–2021, chosen because all four selected indicators have reported values for all eight countries in 2021. Earlier years can have a few gaps.
- Geographic coverage: eight countries in Southeast Asia, not every country in the region. Adjust the country filter in Tableau Prep if your team has an approved country list.
- Included indicators: total energy use per person; electricity use per person; renewable electricity output as a share of total electricity output; and fossil-fuel energy consumption as a share of total energy consumption.
- Excluded: renewable energy consumption as a share of total final energy consumption (EG.FEC.RNEW.ZS), because it is missing for most of this country set. The dashboard does not claim a complete fuel-by-fuel energy mix.
- Important: the two percentage indicators have different denominators. They do not add to 100%. Electricity use and total energy use also have different definitions and units, so do not combine them on one unlabelled axis.
- WDI observations are descriptive and have reporting gaps. Missing observations are not zero and are not imputed. The data cannot show why a country has a given energy use or share, or support causal claims.
- The WDI electric-power-consumption indicator is a system-level measure derived from power-plant production after specified losses and plant use; treat it as the published WDI indicator, not a direct measure of household electricity use.
- These measures are national aggregates and per-person averages; they do not describe household access, affordability, reliability, or within-country inequality.

## III. Dataset and source

The raw inputs are World Bank World Development Indicators (WDI) CSV downloads supplied with the project. Each extract is a wide country-by-year table: country metadata and one column per year. The analysis-ready output is a long table with one row per observed country, year, and indicator. It contains **692 observed rows** out of 704 possible country-year-indicator combinations (8 countries × 22 years × 4 indicators). The 12 missing observations are kept absent, not replaced. For each indicator, 2021 contains all eight countries.

The WDI indicator metadata names the International Energy Agency's Energy Statistics Data Browser as the source organization. The download metadata says it was accessed on 25 March 2025. Check the source again and record the retrieval date if you refresh the data for a later submission.

## V.a. Indicators

| Measure in dashboard | WDI code | Meaning and unit | Why it is included |
|---|---|---|---|
| Total energy use per person | EG.USE.PCAP.KG.OE | Energy use in kilograms of oil equivalent per capita | Broad comparison of energy use, adjusted for population |
| Electricity use per person | EG.USE.ELEC.KH.PC | Electric power consumption in kilowatt-hours per capita | A focused view of electricity consumption per person |
| Renewable electricity output | EG.ELC.RNEW.ZS | Renewable electricity as a percent of total electricity output | Shows the renewable share within electricity generation |
| Fossil-fuel energy consumption | EG.USE.COMM.FO.ZS | Fossil fuel (coal, oil, petroleum, and natural gas products) as a percent of total energy consumption | Shows fossil-fuel reliance within total energy consumption |

The full definitions and field meanings are in [data/data_dictionary.csv](data/data_dictionary.csv). Units are carried as a field so measures are not accidentally compared on a shared scale.

## Suggested dashboard and report visualizations

The course guide asks for four to six purposeful visualizations. These five can be built as separate Tableau sheets and assembled into one dashboard:

1. **Country comparison bars (2021):** select one indicator and rank the eight countries. Use a separate sheet per unit family, or a measure selector; do not put percentages and per-person values on one axis.
2. **Trend lines:** year on the x-axis and value on the y-axis, colored by country. Make separate views for total energy use per person, electricity use per person, renewable electricity output, and fossil-fuel share. Keep each indicator's own unit and scale.
3. **Renewable electricity slope/trend view:** a focused line chart for the eight countries, with country selection/highlighting. Add a note that this is electricity output, not total energy consumption.
4. **Scatter plot:** total energy use per person vs electricity use per person for a selected year, one mark per country, with country labels. Use a common year filter and explain that association does not show causation.
5. **Coverage heatmap:** country by year, colored by whether each indicator was reported. This makes gaps visible instead of disguising them as zero.

**Dashboard layout:** top row: four headline values or a year and indicator selector; center: ranked country comparison and trend; bottom: scatter plot and a short definitions/caveats note. Add country, year, and indicator filters. Use an accessible palette and direct labels. For a public audience, use plain-language titles and tooltips. For energy planners, include exact indicator names, codes, definitions, and reporting-gap notes. Use two tabs or two dashboard zones if the team must visibly tailor to both audiences.

An interactive HTML preview is in [dashboard_preview.html](dashboard_preview.html). It demonstrates a subset of these views and can be opened in a browser. Recreate and publish the final interactive dashboard in Tableau Public or SAS Viya to meet the course requirement; this preview is not a Tableau workbook or a published course deliverable.

## V.b. Tableau Prep Builder: step-by-step cleaning flow

The steps below follow the current Tableau Prep Builder flow, Profile pane, Clean step, Pivot step, and Output step labels. Start with the supplied files on your computer; Prep does not read the indicator CSV from inside a ZIP archive.

### 1. Prepare the four input CSV files

1. In File Explorer, make a working folder for the project.
2. For each of the three selected ZIP files, right-click it and choose **Extract All...**. In each extracted folder, use only the file beginning `API_` and ending `.csv`. Do not use either `Metadata_Country_...csv` or `Metadata_Indicator_...csv` as an input table.
3. Also use the supplied `API_EG.USE.PCAP.KG.OE_DS2_en_csv_v2_33232.csv` file from `Initial Dataset`.
4. Leave out `API_EG.FEC.RNEW.ZS...csv`; this measure is too incomplete for the chosen countries.

### 2. Connect each CSV in Prep

1. Open Tableau Prep Builder. On the start page, under **Connect**, choose **Text file** and select one of the extracted `API_...csv` files.
2. In the Flow pane, drag the table onto the canvas if Prep has not already added it. Confirm the first four fields identify country and indicator, and the remaining columns are years.
3. Repeat **Connect > Text file** for the other three CSVs. You will have four input branches. Give each branch a Clean step using the **+** next to the input step and **Clean Step**.

### 3. Clean and reshape each branch

Repeat these operations for all four branches, keeping the same field names in every branch:

1. In the Clean step's Profile pane, retain `Country Name`, `Country Code`, `Indicator Name`, `Indicator Code`, and the year fields. Remove other fields only if they are not part of those inputs.
2. Select the year fields from `1960` through `2025` in the Profile pane. Use Shift-click to select the contiguous range if needed. Right-click the selected field headers and choose **Pivot Columns to Rows**. (If that menu item is unavailable in your version, click **+** on the flow step and choose **Add Pivot**.)
3. In the Pivot step, check that the result has the identifier fields plus two new fields, usually named `Pivot1 Names` and `Pivot1 Values`. Rename them to `Year` and `Value` by double-clicking the field names or using the field menu's **Rename Field** option.
4. Set `Year` to a whole-number data type using the data-type icon beside the field name. Set `Value` to a decimal/number data type. If a conversion creates errors, inspect those rows; do not replace them with zero.
5. In a Clean step after the pivot, filter `Country Name` to keep only the eight countries listed in the scope. Open the field profile card's filter control and use **Selected Values** (or the equivalent checklist in your version) to select the eight names. This removes regional aggregates and unselected countries.
6. Filter `Year` to the range 2000 through 2021. In the field profile, choose the filter option for a range of values, and set the minimum to `2000` and maximum to `2021`.
7. Filter `Value` to exclude `Null`. Keep zero values: a zero is a valid reported value for some energy shares.
8. Make the field names match in every branch: `Country Name`, `Country Code`, `Indicator Name`, `Indicator Code`, `Year`, and `Value`. The indicator name/code values already describe which measure each row belongs to.
9. Add a calculated field named `Unit` with this formula (use **Create Calculated Field** from the field menu or Clean step toolbar):

   ```text
   IF [Indicator Code] = "EG.USE.PCAP.KG.OE" THEN "kg of oil equivalent per person"
   ELSEIF [Indicator Code] = "EG.USE.ELEC.KH.PC" THEN "kWh per person"
   ELSE "percent"
   END
   ```

10. Add a calculated field named `Source` with the constant string `"World Bank, World Development Indicators"`.

### 4. Union the four branches and save the output

1. On the Flow canvas, drag one cleaned branch onto another branch's step and drop when the **Union** target appears. If your version offers a **Union** option from the **+** menu, use that instead. Add the remaining two branches to the same Union step.
2. In the Union results, confirm the rows from all four indicators are present and the fields align by name. If you see duplicate fields such as `Year-1`, rename/re-map fields in the input Clean steps so every branch uses the exact same names, then refresh the union.
3. Add a final Clean step after the union. Keep and rename the fields to match the prepared file: `Country`, `CountryCode`, `Year`, `Indicator`, `IndicatorCode`, `Value`, `Unit`, and `Source`. In the final Prep flow, use the Rename Field action on `Country Name`, `Country Code`, `Indicator Name`, and `Indicator Code`.
4. Review the profile/data grid: only the eight countries, years 2000–2021, four indicator codes, and non-null values should remain. There should be no more than 704 rows; this supplied extract yields 692.
5. Click **+** after the final Clean step and choose **Output**. Set **Output Type** to **File**, choose **CSV** as the file format, browse to your project folder, and save as `energy_dashboard_tidy.csv`. Click **Run Flow** (or **Run Flow** in the top right) to write the file.
6. Open the resulting CSV once to confirm the header row and that values remain numeric. Save the Prep flow (`.tfl`) beside the output so the cleaning steps are documented and rerunnable.

**Useful check:** the supplied and programmatically prepared CSV in `data/energy_dashboard_tidy.csv` is the target layout. Compare its field names, country list, year range, indicator codes, row count (692), and null handling with your Prep output. Small differences can occur if the source files are refreshed.

## V.c. Initial EDA

The initial coverage audit is in [eda_summary.md](eda_summary.md). There are 704 possible records and 692 reported observations in the selected scope. All four measures have eight observations in 2021. Renewable electricity has one missing country-year in the window; the other three measures are complete for this eight-country set over 2000–2021.

Start EDA by comparing distributions and time trends by indicator, ranking countries in 2021, and checking the scatter relationship between the two per-person measures. Use the coverage heatmap before interpreting apparent changes, so reporting gaps are visible. Do not infer policy effects or explain differences without additional evidence.

## Files and reproducibility

- `data/energy_dashboard_tidy.csv` - analysis-ready long-format data for Tableau.
- `data/data_dictionary.csv` - field names, data types, and definitions.
- `build_project.py` - script that creates the prepared CSV, dictionary, EDA note, and HTML dashboard preview from the supplied raw inputs.
- `eda_summary.md` - coverage and interpretation notes.
- `dashboard_preview.html` - standalone HTML prototype with indicator, year, and country controls.
- `project_brief.md` - report-ready background, problem, scope, methods, audiences, and AI disclosure draft.

To rebuild the outputs, keep the original download folder paths used in `build_project.py`, then run the script with Python that has pandas installed. If you move the raw files, update the `DOWNLOADS` and `RAW_DIR` paths at the top of the script. Record the retrieval date and recheck coverage whenever the raw downloads are updated.

## AI-use disclosure draft

The team may adapt this disclosure if it matches the actual work: “Generative AI assisted with drafting the project brief and Tableau Prep instructions and with writing a script to reshape the supplied WDI extracts. The team reviewed the indicator definitions, country/year filters, cleaned output, and interpretations before use.” Do not claim to have verified any step that the team has not checked.

## Sources

- World Bank, World Development Indicators, supplied country-indicator CSV extracts and indicator metadata. The WDI indicator metadata names the International Energy Agency's Energy Statistics Data Browser as the source organization (metadata retrieval date: 25 March 2025).
- Indicator definitions and source organization are recorded in the raw World Bank metadata files and in the prepared data dictionary.
- Tableau Prep Help: [Pivot your data](https://help.tableau.com/current/prep/en-us/prep_pivot.htm), [Clean and shape data](https://help.tableau.com/current/prep/en-us/prep_clean.htm), [Filter your data](https://help.tableau.com/current/prep/en-us/prep_filter.htm).

