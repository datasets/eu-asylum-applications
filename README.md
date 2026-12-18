Fewer people are seeking asylum in Europe. First-time applications to the EU fell to 375,000 in January to September 2026, a quarter fewer than in the same months of 2025, and July 2026, with 34,000, was the quietest month since May 2021. This dataset gives first-time asylum applicants each month in every EU country and in Norway, Switzerland, Iceland, Liechtenstein, Montenegro (from 2018) and the UK (to 2020), and applicants to the EU as a whole by citizenship, from Eurostat.

## What stands out

- **The 2015-16 peak was more than twice today's level.** 1.2 million people applied in 2015 and again in 2016, with 162,000 in October 2015 alone; 2023 came close to that, with 1.05 million.
- **Syrians have almost stopped applying.** They made 58,000 first-time applications in October 2015, and 1,500 in September 2026.
- **The main destinations have changed.** In the twelve months to September 2026 Italy (113,000), France (107,000) and Spain (93,000) received more applications than Germany (74,000), which took 722,000 in 2016.
- **Venezuelans and Afghans were the largest groups** in the twelve months to September 2026, followed by Bangladeshis, Sudanese and Syrians.

## Data

- `data/monthly-by-country.csv`: first-time applicants from outside the EU in each country, every month (most countries from 2008, the EU total from 2014).
- `data/monthly-by-citizenship.csv`: first-time applicants to the EU as a whole, by citizenship, every month since 2014 (about 200 citizenships, plus stateless and unknown).

First-time applicants are people applying for asylum for the first time in that country; repeat applications are left out. Eurostat rounds figures to the nearest 5. Countries report with a delay, so the latest months are incomplete: at the time of writing the EU total runs to September 2026, and October and November have only some countries. Eurostat's flags (provisional, break in series) are not carried over. The EU total covers the 27 current members throughout; in the citizenship file it also includes the few EU citizens who apply in another member state.

## Source and licence

Eurostat, [Asylum applicants by type, citizenship, age and sex - monthly data](https://ec.europa.eu/eurostat/databrowser/view/migr_asyappctzm/default/table) (migr_asyappctzm), first-time applicants. Eurostat data may be reused under [CC BY 4.0](https://ec.europa.eu/eurostat/about-us/policies/copyright). Please credit Eurostat.

## Upkeep

Updated monthly. A scheduled job (`scripts/build.py`) fetches the table each week, rebuilds the files and commits them when the data has changed, after a data check. The API responses are kept in `archive/`.
