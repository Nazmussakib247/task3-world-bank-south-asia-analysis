# South Asia Development Indicators

Reproducible analysis of World Bank data for Bangladesh, India, Nepal, Pakistan, and Sri Lanka. This repository brings together a Task 3 exploratory analysis and a related Task 6 capstone project.

## At a glance

- **Dataset:** 125 country-year observations across five countries, 2000–2024
- **Indicators:** GDP per capita (constant 2015 US$) and life expectancy at birth
- **Tools:** Python, pandas, matplotlib, seaborn, Jupyter
- **Data quality:** no missing indicator values or duplicate country-year records

## Key findings

- GDP per capita increased in all five countries between 2000 and 2024. The increase was about 213% in Bangladesh and India.
- In 2024, Sri Lanka had the highest GDP per capita in this group (about **$4,199**) and the highest life expectancy (**77.7 years**).
- The pooled Pearson correlation is **0.8354**. This is a descriptive association, not evidence that higher income causes longer life expectancy.

## Visual overview

**GDP per capita, 2000–2024**

![GDP per capita trends](figures/gdp_per_capita_trends.png)

**Life expectancy, 2000–2024**

![Life expectancy trends](figures/life_expectancy_trends.png)

**GDP per capita and life expectancy**

![GDP per capita and life expectancy scatter plot](figures/gdp_life_scatter.png)

**GDP per capita change by country**

![GDP per capita change by country](figures/gdp_pc_change.png)

## Project tracks

### Task 3: Exploratory analysis

The primary reproducible workflow validates the included dataset, calculates country-level and pooled summaries, and regenerates the four charts.

- [Analysis script](analyze_world_bank.py)
- [Jupyter notebook](Task3_WorldBank_Analysis.ipynb)
- [Written report](Task_3_Real_World_Dataset_Analysis_Report.docx)
- [Country-level summary](outputs/country_2000_2024_summary.csv)
- [Pooled descriptive statistics](outputs/pooled_descriptive_statistics.csv)
- [Validation record](outputs/validation.txt)

### Task 6: Capstone

The related capstone is provided as a separate deliverable in this repository. Its README explains the scope, modeling approach, evaluation, and limitations.

- [Capstone overview](TASK6_CAPSTONE_README.md)
- [Capstone report](Task_6_Final_Capstone_Report.docx)
- [Complete capstone bundle](Task6_Final_Capstone_Project.zip)

## Repository map

```text
data/       Clean country-year dataset and retained World Bank API responses
figures/    Generated charts
outputs/    Summary tables and validation record
tests/      Dataset integrity tests
```

## Reproduce the analysis

Requires Python 3.10 or later. The script uses the committed dataset and does not need network access.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python analyze_world_bank.py
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python analyze_world_bank.py
```

To explore the analysis interactively, run `jupyter lab` and open `Task3_WorldBank_Analysis.ipynb`.

## Data and methodology

The panel combines two World Bank indicators:

- [GDP per capita (constant 2015 US$)](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD), indicator `NY.GDP.PCAP.KD`
- [Life expectancy at birth, total (years)](https://data.worldbank.org/indicator/SP.DYN.LE00.IN), indicator `SP.DYN.LE00.IN`
- [World Bank Indicators API documentation](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation)

The analysis compares country trends and endpoint changes, reports descriptive statistics, and calculates correlations. It is limited to five economies and the 2000–2024 period; pooled observations are not independent, and the results do not establish causation. See [DATA_ATTRIBUTION.txt](DATA_ATTRIBUTION.txt) for attribution and data reuse information.
