# Türkiye Electricity Transition: What Are Wind and Solar Replacing? (2015–2025)

An analysis of how Türkiye's electricity generation mix changed between 2015 and 2025, and which source fills the gap when hydropower output drops in dry years.

This repository contains my individual capstone project for the **S4IF (Skills for an Inclusive Future) Green and Digital Skills Training Programme** (9 November – 4 December 2026), a joint initiative of EBRD and UNDP ICPSD in collaboration with Enerjisa Enerji. I completed the programme and received a Certificate of Participation. The full report is in Turkish; this README summarises it in English.

![Figure 1](figures/fig1_generation_shares.png)

## Research questions

1. How did the shares of electricity sources in Türkiye change between 2015 and 2025, and which source lost ground as wind and solar grew?
2. When hydropower output fluctuates from year to year, which source balances it?

## Key findings

- **Wind and solar grew from 4.5% to 21.7% of generation.** In 2025 they overtook hydropower for the first time and almost matched natural gas.
- **Generation grew by about 92 TWh.** Wind and solar supplied roughly 70% of that growth (64.8 TWh).
- **Wind and solar displaced gas, not coal.** Gas fell from 37.9% to 22.1%. Coal kept growing, from 29.1% to 34.3% (+45 TWh).
- **Higher shares did not mean less fossil generation.** The fossil share fell from 68% to 57%, but fossil generation rose from 178 TWh to 201 TWh.
- **Gas fills the gap in dry years.** Year-on-year changes in hydro and gas generation are strongly negatively correlated (r = −0.88, 2016–2025). On average, every 1 TWh drop in hydro comes with a 1.4 TWh rise in gas.
- **Coal does not respond to hydrology** (r = 0.31). It behaves like baseload.

![Figure 2](figures/fig2_hydro_vs_gas.png)

| Source | 2015 (TWh) | 2015 share | 2025 (TWh) | 2025 share | Change (TWh) |
|---|---:|---:|---:|---:|---:|
| Coal | 76.2 | 29.1% | 121.4 | 34.3% | +45.2 |
| Gas | 99.2 | 37.9% | 78.4 | 22.1% | −20.9 |
| Hydro | 67.2 | 25.7% | 57.3 | 16.2% | −9.9 |
| Wind + Solar | 11.8 | 4.5% | 76.7 | 21.7% | +64.8 |
| Geothermal + Bioenergy | 4.7 | 1.8% | 19.1 | 5.4% | +14.5 |
| Oil | 2.7 | 1.0% | 1.0 | 0.3% | −1.7 |
| **Total** | **261.8** | **100%** | **353.9** | **100%** | **+92.1** |

## Data

| | |
|---|---|
| **Dataset** | Ember Yearly Electricity Data, accessed via Our World in Data |
| **Links** | [Electricity production by source](https://ourworldindata.org/grapher/electricity-prod-source-stacked) · [Share of electricity production by source](https://ourworldindata.org/grapher/share-elec-by-source) |
| **Coverage** | Türkiye, 2015–2025, annual |
| **Variables** | Generation (TWh) from coal, gas, oil, hydro, wind, solar, bioenergy and other renewables (mainly geothermal) |
| **File** | [`data/turkiye_electricity_by_source_2015_2025.csv`](data/turkiye_electricity_by_source_2015_2025.csv) |

The 2025 values match the figures in Ember's *Türkiye Electricity Review 2026*.

## Method

1. Group sources into coal, gas, hydro, wind + solar, and geothermal + bioenergy, and compute each group's share of total generation for every year.
2. Compare 2015 and 2025 in both shares and absolute output. A source's share can fall while its output still grows, so both are needed.
3. Compute year-on-year changes (TWh) for each source and measure the Pearson correlation and linear regression slope between hydro and gas changes. The same is done for coal as a comparison. Using yearly changes instead of levels removes most of the long-term demand trend and shows short-term substitution.

## Run it

```bash
pip install -r requirements.txt
python analysis.py
```

The script prints the summary table and correlation results, and saves both figures to `figures/`.

## Repository structure

```
├── analysis.py                 # analysis and figures
├── requirements.txt
├── data/
│   └── turkiye_electricity_by_source_2015_2025.csv
├── figures/
│   ├── fig1_generation_shares.png
│   └── fig2_hydro_vs_gas.png
└── report/
    └── S4IF_Capstone_Report_TR.pdf   # full report (Turkish)
```

## Limitations

- Annual data only, with 10 year-on-year observations. Correlation is not proof of causation.
- Gas generation also depends on demand, fuel prices and imported coal prices, which are not modelled here.
- The 2025 total in the Ember/OWID data (~354 TWh) differs from the Ministry of Energy's figure (~363 TWh), likely due to differences in definitions and coverage.
- Monthly or hourly data (e.g. from EPİAŞ) and price data could be added to extend the analysis.

## References

- Ember (2026a). *Türkiye Electricity Review 2026.* https://ember-energy.org/latest-insights/turkiye-electricity-review-2026/
- Ember (2026b). *Türkiye Electricity Review 2026 – Chapter 2: Hydropower.* https://ember-energy.org/tr/analizler/turkiye-elektrik-gorunumu-2026/hidroelektrik
- Climate Action Tracker (2026). *Türkiye power sector transformation briefing* (22 September 2026). https://climateactiontracker.org/documents/1432/CAT_2026-09-22_Briefing_Turkiye_PowerSectorTransformation.pdf
- Ember (2026); Our World in Data. *Electricity production by source* and *Share of electricity production by source* [datasets].

## Use of AI tools

Claude (Anthropic) was used as an assistant for searching data sources, writing the analysis code and drafting text. Results and text were reviewed by the author, and figures were checked against Ember's published reports.

## Disclaimer

This is a personal project. It does not reflect the views or assessments of the institutions running the S4IF programme.

## License

- **Code** (`analysis.py`): [MIT License](LICENSE)
- **Report, figures and text**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Data**: Ember and Our World in Data, published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please cite the original sources when reusing.

## Author

**Himmet Can Umutlu**
