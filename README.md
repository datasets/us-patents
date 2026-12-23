The US granted 3 patents in 1790 and 371,000 in the year to September 2026. The number of US patent applications and grants is here for every year, by type of patent, with the share going to residents of other countries.

## What stands out

- **59% of US patents now go to inventors living abroad**, the highest share in the data. They passed half in 2008 and have stayed above it since. In 1963 their share was 17%.
- **The record is 399,000 patents, in the year to September 2020.** By 2023 the total had fallen to 346,000.
- **After 1932 it took 30 years to set a new record.** The US granted 56,000 patents in 1932 and 22,000 in 1947, the fewest since 1898. Applications were above their 1932 level by then, nearly four for every patent granted.
- **Grants fell by a quarter in 1979**, to 52,000. The economist Zvi Griliches [put it down](https://www.brookings.edu/articles/patents-recent-trends-and-puzzles) to the patent office lacking the money to print approved patents. Applications hardly changed.

## Data

- `data/grants-and-foreign-share.csv`: patents granted each year and the share going abroad, by calendar year (1790 to 2020) and fiscal year (from 2002).
- `data/patents-by-calendar-year.csv`: applications and grants for utility, design and plant patents, 1790 to 2020.
- `data/patents-by-fiscal-year.csv`: the same by fiscal year since 2002, with reissues and foreign applications.
- `data/utility-patents-by-origin.csv`: utility patents (inventions) applied for by and granted to US and foreign residents, 1963 to 2020.

## Caveats

- Calendar years stop at 2020, when the office stopped updating that table. Fiscal years run from October to September, so the two overlap but do not match.
- Application counts start in 1840 for utility patents, 1880 for design patents and 1930 for plant patents. Earlier years are blank, not zero.
- From 1836 to 1842 utility patents include design patents.
- Applications count requests to re-examine a rejected application as well as new filings: 157,000 of the 634,000 utility applications in fiscal 2026. That year's application figures are preliminary.
- A patent counts as foreign by where its first-named inventor lives, not by who owns it.
- Three printed figures are impossible or contradict the office's other table, so they are blank and explained in the `note` column: foreign grants in 1975 and 2020, and foreign applications in 2019.

## Source and licence

US Patent and Trademark Office: [Workload Tables](https://www.uspto.gov/about-us/performance-and-planning/uspto-annual-reports) for fiscal years. The office removed its two calendar-year tables from its site in 2026, so those come from Internet Archive copies of [U.S. Patent Activity, 1790 to the Present](https://web.archive.org/web/20260215180753/https://www.uspto.gov/web/offices/ac/ido/oeip/taf/h_counts.htm) and the [U.S. Patent Statistics Chart, 1963 to 2020](https://web.archive.org/web/20260428003952/https://www.uspto.gov/web/offices/ac/ido/oeip/taf/us_stat.htm). Retrieved 23 December 2026.

Work of the US government, [in the public domain in the US](https://www.uspto.gov/terms-use-uspto-websites). The office asks to be credited: "Source: United States Patent and Trademark Office, www.uspto.gov".

## Upkeep

Updated annually. The office publishes each fiscal year's tables in the months after it ends; a job checks every month and adds them. The calendar-year files are finished and will not change.
