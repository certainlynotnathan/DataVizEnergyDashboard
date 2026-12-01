# Initial EDA and coverage

- Selected countries: 8 (Brunei Darussalam, Cambodia, Indonesia, Lao PDR, Malaysia, Philippines, Thailand, Viet Nam).
- Time window: 2000-2021 inclusive.
- Expected country-year-indicator combinations before missing-value removal: 704.
- Observed rows retained: 692; source-missing combinations omitted: 12.
- Rows are not a balanced panel: indicators have different reporting gaps. Blank source values were not imputed.

## Latest observed year by indicator

| Indicator code | Latest year | Rows in that year |
|---|---:|---:|
| EG.ELC.RNEW.ZS | 2021 | 8 of 8 |
| EG.USE.COMM.FO.ZS | 2021 | 8 of 8 |
| EG.USE.ELEC.KH.PC | 2021 | 8 of 8 |
| EG.USE.PCAP.KG.OE | 2021 | 8 of 8 |

## Coverage notes

- **Renewable electricity output (% of total electricity output) (EG.ELC.RNEW.ZS)**: 164 of 176 possible observations from 2000 to 2021; 12 missing country-years. Years with all eight countries reported: 2001-2002, 2012, 2015-2021.
- **Fossil fuel energy consumption (% of total) (EG.USE.COMM.FO.ZS)**: 176 of 176 possible observations from 2000 to 2021; 0 missing country-years. Years with all eight countries reported: 2000-2021.
- **Electric power consumption (kWh per capita) (EG.USE.ELEC.KH.PC)**: 176 of 176 possible observations from 2000 to 2021; 0 missing country-years. Years with all eight countries reported: 2000-2021.
- **Energy use (kg of oil equivalent per capita) (EG.USE.PCAP.KG.OE)**: 176 of 176 possible observations from 2000 to 2021; 0 missing country-years. Years with all eight countries reported: 2000-2021.

## Interpretation guardrails

- Compare each percentage only with its own denominator. Renewable electricity output is a share of electricity generation; fossil fuel energy consumption is a share of total energy consumption. These percentages do not add to 100% and are not a complete energy-mix breakdown.
- Energy use per person and electricity use per person use different units and definitions; show them in separate charts or axes.
- Cross-country differences are descriptive. They do not establish why consumption or energy shares differ.
- Treat gaps as unavailable reporting, not as zero consumption.
