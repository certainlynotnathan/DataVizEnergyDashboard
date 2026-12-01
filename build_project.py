from __future__ import annotations

import json
import zipfile
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
DOWNLOADS = Path(r"C:\Users\NATHANIEL JOSEPH\Downloads")
RAW_DIR = DOWNLOADS / "Initial Dataset"
OUT = ROOT / "data"
OUT.mkdir(exist_ok=True)

COUNTRIES = {
    "BRN": "Brunei Darussalam",
    "KHM": "Cambodia",
    "IDN": "Indonesia",
    "LAO": "Lao PDR",
    "MYS": "Malaysia",
    "PHL": "Philippines",
    "THA": "Thailand",
    "VNM": "Viet Nam",
}
START_YEAR, END_YEAR = 2000, 2021

SOURCES = [
    (RAW_DIR / "API_EG.USE.PCAP.KG.OE_DS2_en_csv_v2_33232.csv", None,
     "Energy use (kg of oil equivalent per capita)", "EG.USE.PCAP.KG.OE", "kg of oil equivalent per person"),
    (DOWNLOADS / "API_EG.ELC.RNEW.ZS_DS2_en_csv_v2_68116.zip", "API_EG.ELC.RNEW.ZS_DS2_en_csv_v2_68116.csv",
     "Renewable electricity output (% of total electricity output)", "EG.ELC.RNEW.ZS", "percent"),
    (DOWNLOADS / "API_EG.USE.COMM.FO.ZS_DS2_en_csv_v2_73267.zip", "API_EG.USE.COMM.FO.ZS_DS2_en_csv_v2_73267.csv",
     "Fossil fuel energy consumption (% of total)", "EG.USE.COMM.FO.ZS", "percent"),
    (DOWNLOADS / "API_EG.USE.ELEC.KH.PC_DS2_en_csv_v2_84.zip", "API_EG.USE.ELEC.KH.PC_DS2_en_csv_v2_84.csv",
     "Electric power consumption (kWh per capita)", "EG.USE.ELEC.KH.PC", "kWh per person"),
]


def read_source(path: Path, member: str | None) -> pd.DataFrame:
    if member:
        with zipfile.ZipFile(path) as zf:
            with zf.open(member) as stream:
                return pd.read_csv(stream, skiprows=4)
    return pd.read_csv(path, skiprows=4)


records = []
for path, member, indicator, code, unit in SOURCES:
    wide = read_source(path, member)
    year_columns = [col for col in wide.columns if str(col).isdigit() and START_YEAR <= int(col) <= END_YEAR]
    selected = wide[wide["Country Code"].isin(COUNTRIES)].copy()
    long = selected.melt(
        id_vars=["Country Name", "Country Code"], value_vars=year_columns,
        var_name="Year", value_name="Value",
    )
    long["Value"] = pd.to_numeric(long["Value"], errors="coerce")
    long = long.dropna(subset=["Value"])
    long["Year"] = long["Year"].astype(int)
    long["Indicator"] = indicator
    long["IndicatorCode"] = code
    long["Unit"] = unit
    long["Source"] = "World Bank, World Development Indicators"
    long = long.rename(columns={"Country Name": "Country", "Country Code": "CountryCode"})
    records.append(long[["Country", "CountryCode", "Year", "Indicator", "IndicatorCode", "Value", "Unit", "Source"]])

data = pd.concat(records, ignore_index=True)
data = data.sort_values(["Country", "Year", "IndicatorCode"], kind="stable").reset_index(drop=True)
data.to_csv(OUT / "energy_dashboard_tidy.csv", index=False, float_format="%.6f")

dictionary = pd.DataFrame([
    ("Country", "Text", "Country or economy name from WDI; limited to the eight selected Southeast Asian countries."),
    ("CountryCode", "Text", "Three-letter World Bank country/economy code."),
    ("Year", "Whole number", "Observation year; retained range is 2000 through 2021."),
    ("Indicator", "Text", "Readable WDI indicator name."),
    ("IndicatorCode", "Text", "World Bank WDI indicator identifier."),
    ("Value", "Decimal number", "Reported indicator value; missing source observations are omitted, not estimated."),
    ("Unit", "Text", "kg of oil equivalent per person, kWh per person, or percent, as defined by the indicator."),
    ("Source", "Text", "Source collection: World Bank World Development Indicators. Indicator metadata cites IEA Energy Statistics Data Browser."),
], columns=["Field", "DataType", "Definition"])
dictionary.to_csv(OUT / "data_dictionary.csv", index=False)

expected = len(COUNTRIES) * (END_YEAR - START_YEAR + 1) * len(SOURCES)
present_by_indicator = data.groupby("IndicatorCode").size()
missing_by_indicator = expected // len(SOURCES) - present_by_indicator
yearly = data.groupby(["IndicatorCode", "Year"]).size().unstack(fill_value=0)
latest_by_indicator = data.groupby("IndicatorCode")["Year"].max().to_dict()

eda_lines = [
    "# Initial EDA and coverage",
    "",
    f"- Selected countries: {len(COUNTRIES)} ({', '.join(COUNTRIES.values())}).",
    f"- Time window: {START_YEAR}-{END_YEAR} inclusive.",
    f"- Expected country-year-indicator combinations before missing-value removal: {expected:,}.",
    f"- Observed rows retained: {len(data):,}; source-missing combinations omitted: {expected-len(data):,}.",
    "- Rows are not a balanced panel: indicators have different reporting gaps. Blank source values were not imputed.",
    "",
    "## Latest observed year by indicator",
    "",
    "| Indicator code | Latest year | Rows in that year |",
    "|---|---:|---:|",
]
for code, last_year in sorted(latest_by_indicator.items()):
    count = int(yearly.loc[code, last_year])
    eda_lines.append(f"| {code} | {last_year} | {count} of {len(COUNTRIES)} |")

eda_lines += ["", "## Coverage notes", ""]
for code in sorted(present_by_indicator.index):
    series = yearly.loc[code]
    first = int(series[series > 0].index.min())
    last = int(series[series > 0].index.max())
    full_years = [int(y) for y, n in series.items() if n == len(COUNTRIES)]
    runs = []
    for y in full_years:
        if not runs or y > runs[-1][-1] + 1:
            runs.append([y])
        else:
            runs[-1].append(y)
    coverage = ", ".join(str(run[0]) if len(run) == 1 else f"{run[0]}-{run[-1]}" for run in runs) if runs else "none"
    gap_count = int((len(COUNTRIES) - series).sum())
    name = data.loc[data["IndicatorCode"] == code, "Indicator"].iloc[0]
    eda_lines.append(f"- **{name} ({code})**: {int(present_by_indicator[code])} of {expected // len(SOURCES)} possible observations from {first} to {last}; {gap_count} missing country-years. Years with all eight countries reported: {coverage}.")

eda_lines += [
    "",
    "## Interpretation guardrails",
    "",
    "- Compare each percentage only with its own denominator. Renewable electricity output is a share of electricity generation; fossil fuel energy consumption is a share of total energy consumption. These percentages do not add to 100% and are not a complete energy-mix breakdown.",
    "- Energy use per person and electricity use per person use different units and definitions; show them in separate charts or axes.",
    "- Cross-country differences are descriptive. They do not establish why consumption or energy shares differ.",
    "- Treat gaps as unavailable reporting, not as zero consumption.",
    "",
]
(ROOT / "eda_summary.md").write_text("\n".join(eda_lines), encoding="utf-8")

dashboard_data = data.to_dict(orient="records")
countries_json = json.dumps(list(COUNTRIES.values()), ensure_ascii=False)
data_json = json.dumps(dashboard_data, ensure_ascii=False, separators=(",", ":"))
dashboard = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Energy use and transition | Southeast Asia</title>
<style>
:root{--ink:#182b3b;--muted:#637487;--line:#dce5ec;--paper:#f4f7fa;--blue:#286ea8;--teal:#168b82;--orange:#d78142;--white:#fff}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.45 Segoe UI,Arial,sans-serif}main{max-width:1380px;margin:auto;padding:28px}header{padding:20px 2px 18px}h1{margin:0 0 8px;font-size:clamp(27px,3vw,42px);letter-spacing:-.03em}header p{margin:0;max-width:900px;color:var(--muted)}.controls,.card{background:var(--white);border:1px solid var(--line);border-radius:12px}.controls{display:flex;gap:22px;align-items:end;padding:15px 18px;margin:14px 0 18px;flex-wrap:wrap}.controls label{display:grid;gap:5px;color:var(--muted);font-size:12px;font-weight:700}.controls select{min-width:225px;padding:9px 30px 9px 10px;border:1px solid #b9c8d5;border-radius:7px;color:var(--ink);background:#fff;font:inherit}.note{font-size:12px;color:var(--muted);margin-left:auto;max-width:440px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.card{padding:17px 18px;min-width:0}.card h2{font-size:17px;margin:0 0 3px}.sub{font-size:12px;color:var(--muted);margin-bottom:9px}.chart{width:100%;height:285px;display:block;overflow:visible}.gridline{stroke:#e6edf2;stroke-width:1}.axis{fill:#65778a;font-size:11px}.bar{fill:var(--blue)}.line{fill:none;stroke:var(--teal);stroke-width:3}.dot{fill:var(--orange);stroke:#fff;stroke-width:2}.footer{font-size:11px;color:var(--muted);margin-top:16px}.flag{color:#a55421;font-weight:600}.empty{fill:#7a8da0;font-size:13px}@media(max-width:850px){main{padding:16px}.grid{grid-template-columns:1fr}.note{margin-left:0}}
</style></head><body><main>
<header><h1>Energy use and the shift to renewables</h1><p>Compare energy use and energy indicators across eight Southeast Asian countries. Choose one measure and year to compare countries, then follow one country over time.</p></header>
<section class="controls" aria-label="Dashboard filters"><label>Indicator<select id="indicator"></select></label><label>Comparison year<select id="year"></select></label><label>Country trend<select id="country"></select></label><span class="note">Reporting years vary by measure. Missing values are left blank. The selected year may have fewer than eight countries.</span></section>
<section class="grid"><article class="card"><h2 id="barTitle">Country comparison</h2><div class="sub" id="barSub"></div><svg id="bar" class="chart" viewBox="0 0 650 300" role="img" aria-label="Horizontal bars comparing selected indicator by country"></svg></article>
<article class="card"><h2 id="lineTitle">Country trend</h2><div class="sub" id="lineSub"></div><svg id="linechart" class="chart" viewBox="0 0 650 300" role="img" aria-label="Line showing selected indicator over time"></svg></article>
<article class="card"><h2>How much electricity use changes with total energy use</h2><div class="sub">Each dot is a country in the selected year. Axes retain their own units; association is descriptive.</div><svg id="scatter" class="chart" viewBox="0 0 650 300" role="img" aria-label="Scatter plot of electricity and total energy use per person"></svg></article>
<article class="card"><h2>What these shares mean</h2><div class="sub">The two percentages have different denominators. They are not parts of a single 100% total.</div><div id="shareNote" style="font-size:16px;line-height:1.7;padding:18px 3px"></div></article></section>
<p class="footer">Source: World Bank World Development Indicators (indicator metadata cites International Energy Agency). Prototype built from the supplied CSV extracts. Range shown: 2000–2021. Country scope: Brunei Darussalam, Cambodia, Indonesia, Lao PDR, Malaysia, Philippines, Thailand, and Viet Nam.</p>
</main><script>
const rows=__ROWS__, countryNames=__COUNTRIES__;
const meta={
"EG.USE.PCAP.KG.OE":{name:"Total energy use per person",unit:"kg oil equivalent per person",color:"#286ea8"},
"EG.USE.ELEC.KH.PC":{name:"Electricity use per person",unit:"kWh per person",color:"#168b82"},
"EG.ELC.RNEW.ZS":{name:"Renewable share of electricity output",unit:"% of electricity output",color:"#d78142"},
"EG.USE.COMM.FO.ZS":{name:"Fossil fuel share of energy use",unit:"% of total energy use",color:"#7955a5"}};
const ind=document.querySelector('#indicator'),yr=document.querySelector('#year'),country=document.querySelector('#country');
for(const [code,m] of Object.entries(meta)){let o=document.createElement('option');o.value=code;o.textContent=m.name;ind.append(o)}
for(let y=2021;y>=2000;y--){let o=document.createElement('option');o.value=y;o.textContent=y;yr.append(o)}
for(const n of countryNames){let o=document.createElement('option');o.value=n;o.textContent=n;country.append(o)}
ind.value='EG.USE.PCAP.KG.OE';yr.value='2021';country.value='Philippines';
function svgText(x,y,t,cl='axis',anchor='start'){return `<text x="${x}" y="${y}" class="${cl}" text-anchor="${anchor}">${t}</text>`}
function base(svg){svg.innerHTML=''}
function showEmpty(svg,msg){svg.innerHTML=`<text x="325" y="150" text-anchor="middle" class="empty">${msg}</text>`}
function draw(){let code=ind.value,year=+yr.value,cName=country.value,m=meta[code];
 let vals=rows.filter(d=>d.IndicatorCode===code&&d.Year===year).sort((a,b)=>b.Value-a.Value);let svg=document.querySelector('#bar');base(svg);
 document.querySelector('#barTitle').textContent=`${m.name} by country`;
 document.querySelector('#barSub').textContent=`${m.unit} · ${year} · sorted high to low`;
 if(!vals.length)showEmpty(svg,'No reported values for this measure and year');else{let l=150,r=620,t=14,rowH=31,h=vals.length*rowH+30,max=Math.max(...vals.map(d=>d.Value))||1;for(let j=0;j<=4;j++){let x=l+(r-l)*j/4;svg.innerHTML+=`<line x1="${x}" y1="${t}" x2="${x}" y2="${h}" class="gridline"/>`+svgText(x,h+18,(max*j/4).toLocaleString(undefined,{maximumFractionDigits:0}),'axis','middle')}for(let i=0;i<vals.length;i++){let d=vals[i],y=t+i*rowH+4,w=(r-l)*d.Value/max;svg.innerHTML+=svgText(l-9,y+16,d.Country,'axis','end')+`<rect class="bar" x="${l}" y="${y}" width="${w}" height="19" rx="4" fill="${m.color}"/>`+svgText(Math.min(r-2,l+w+5),y+15,d.Value.toLocaleString(undefined,{maximumFractionDigits:1}),'axis','start')}svg.innerHTML+=svgText((l+r)/2,h+36,m.unit,'axis','middle')}
 let series=rows.filter(d=>d.IndicatorCode===code&&d.Country===cName).sort((a,b)=>a.Year-b.Year);svg=document.querySelector('#linechart');base(svg);document.querySelector('#lineTitle').textContent=`${cName}: ${m.name}`;document.querySelector('#lineSub').textContent=`${m.unit} · values are shown only for reported years`;
 if(series.length<2)showEmpty(svg,'Not enough reported years to show a trend');else{let l=60,r=620,t=20,b=250,min=Math.min(...series.map(d=>d.Value)),max=Math.max(...series.map(d=>d.Value));if(min===max){min-=1;max+=1}let pad=(max-min)*.08;min=Math.max(0,min-pad);max+=pad;for(let j=0;j<=4;j++){let y=b-(b-t)*j/4,val=min+(max-min)*j/4;svg.innerHTML+=`<line x1="${l}" y1="${y}" x2="${r}" y2="${y}" class="gridline"/>`+svgText(l-8,y+4,val.toLocaleString(undefined,{maximumFractionDigits:1}),'axis','end')}let pts=series.map(d=>[l+(d.Year-2000)/(2021-2000)*(r-l),b-(d.Value-min)/(max-min)*(b-t)]);svg.innerHTML+=`<polyline class="line" points="${pts.map(p=>p.join(',')).join(' ')}"/>`;for(let i=0;i<series.length;i++){if(i%3===0||i===series.length-1)svg.innerHTML+=svgText(pts[i][0],b+20,series[i].Year,'axis','middle');svg.innerHTML+=`<circle cx="${pts[i][0]}" cy="${pts[i][1]}" r="3.3" fill="${m.color}"><title>${series[i].Year}: ${series[i].Value.toLocaleString()} ${m.unit}</title></circle>`}svg.innerHTML+=svgText((l+r)/2,286,m.unit,'axis','middle')}
 let xcode='EG.USE.PCAP.KG.OE',ycode='EG.USE.ELEC.KH.PC',both=rows.filter(d=>d.Year===year&&(d.IndicatorCode===xcode||d.IndicatorCode===ycode));let map={};for(const d of both){map[d.Country]??={};map[d.Country][d.IndicatorCode]=d.Value}let pairs=Object.entries(map).filter(([n,v])=>v[xcode]!=null&&v[ycode]!=null);svg=document.querySelector('#scatter');base(svg);if(pairs.length<2)showEmpty(svg,'Not enough paired observations in this year');else{let l=65,r=600,t=18,b=245,xmax=Math.max(...pairs.map(p=>p[1][xcode]))*1.08,ymax=Math.max(...pairs.map(p=>p[1][ycode]))*1.08;for(let j=0;j<=4;j++){let x=l+(r-l)*j/4,y=b-(b-t)*j/4;svg.innerHTML+=`<line x1="${x}" y1="${t}" x2="${x}" y2="${b}" class="gridline"/><line x1="${l}" y1="${y}" x2="${r}" y2="${y}" class="gridline"/>`+svgText(x,b+17,(xmax*j/4).toLocaleString(undefined,{maximumFractionDigits:0}),'axis','middle')+svgText(l-8,y+4,(ymax*j/4).toLocaleString(undefined,{maximumFractionDigits:0}),'axis','end')}for(const [n,v] of pairs){let x=l+v[xcode]/xmax*(r-l),y=b-v[ycode]/ymax*(b-t);svg.innerHTML+=`<circle class="dot" cx="${x}" cy="${y}" r="6"><title>${n}: ${v[xcode].toLocaleString()} kg oil equivalent/person, ${v[ycode].toLocaleString()} kWh/person</title></circle>`+svgText(x+9,y-7,n,'axis')}svg.innerHTML+=svgText((l+r)/2,286,'Total energy use (kg oil equivalent/person)','axis','middle')+`<text x="14" y="130" class="axis" transform="rotate(-90 14 130)" text-anchor="middle">Electricity use (kWh/person)</text>`}
 let renewable=rows.filter(d=>d.IndicatorCode==='EG.ELC.RNEW.ZS'&&d.Country===cName&&d.Year===year)[0],fossil=rows.filter(d=>d.IndicatorCode==='EG.USE.COMM.FO.ZS'&&d.Country===cName&&d.Year===year)[0];document.querySelector('#shareNote').innerHTML=`<b>${cName}, ${year}</b><br>Renewables were <b>${renewable?renewable.Value.toFixed(1)+'%':'not reported'}</b> of electricity output.<br>Fossil fuels were <b>${fossil?fossil.Value.toFixed(1)+'%':'not reported'}</b> of total energy consumption.<br><span class="flag">These have different denominators; do not stack them as an energy mix.</span>`
}
for(const el of [ind,yr,country])el.addEventListener('change',draw);draw();
</script></body></html>'''
dashboard = dashboard.replace("__ROWS__", data_json).replace("__COUNTRIES__", countries_json)
(ROOT / "dashboard_preview.html").write_text(dashboard, encoding="utf-8")

print(f"Wrote {len(data):,} rows across {len(COUNTRIES)} countries and {len(SOURCES)} indicators.")
print("Missing expected combinations:", expected - len(data))
print("Latest year by indicator:", latest_by_indicator)
