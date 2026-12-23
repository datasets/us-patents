# Provenance

All from the US Patent and Trademark Office (USPTO), retrieved 23 December 2026 with the User-Agent `DataHub (+https://datahub.io)`. No key or sign-in. https://www.uspto.gov/robots.txt bars only /cgi-bin/, /includes/, /cybertraining/, /ebc/portal/ and /images/. web.archive.org has no robots.txt (404).

| File | Address | sha256 |
|---|---|---|
| h_counts.htm | https://web.archive.org/web/20260215180753id_/https://www.uspto.gov/web/offices/ac/ido/oeip/taf/h_counts.htm (served gzipped; stored unpacked) | c3f23d501257924883a971aa1e8b991de5b5b4730f38e022a298f0ebef4f4afc |
| us_stat.htm | https://web.archive.org/web/20260428003952id_/https://www.uspto.gov/web/offices/ac/ido/oeip/taf/us_stat.htm (stored unpacked) | 8a13dd70f5af16cf5759d325028209d262a6350a84a93082fee9ccd88a9a21bd |
| USPTOFY22WorkloadTables.xlsx | https://www.uspto.gov/sites/default/files/documents/USPTOFY22WorkloadTables.xlsx | 6135ee64b91c828bfbadd0c076e7b3a5de6dd060847736a80f4bc0af20decd25 |
| USPTOFY23WorkloadTables.xlsx | https://www.uspto.gov/sites/default/files/documents/USPTOFY23WorkloadTables.xlsx | aab7c4695ae354e606e3388193de4f07ecdf278f07c8cec6beb6a284fc55c96c |
| USPTOFY24WorkloadTables.xlsx | https://www.uspto.gov/sites/default/files/documents/USPTOFY24WorkloadTables.xlsx | 2ff8bb37ffd74e3f3884795834a70424c49a9df9a4c0d579afdf98b0bb38a17c |
| USPTOFY25WorkloadTables.xlsx | https://www.uspto.gov/sites/default/files/documents/USPTOFY25WorkloadTables.xlsx | c6c7cc25cfce2a91bcbdad3ae5412949bcc279d97893ca8d227cb008a214d976 |
| USPTOFY26WorkloadTables.xlsx | https://www.uspto.gov/sites/default/files/documents/USPTOFY26WorkloadTables.xlsx | 0f5986772d81023df4ddf0e002b7ea4a2f2703455d997f9ca0141c4ba8da98b1 |

The workbooks are linked from https://www.uspto.gov/about-us/performance-and-planning/uspto-annual-reports. The build saves editions from fiscal 2026 on here again each time it runs, so their hashes change if USPTO revises a file. All editions are kept because each shows only 21 years by type and 5 years by country.

The live addresses of h_counts.htm and us_stat.htm return 404. USPTO's data and statistics page (https://www.uspto.gov/learning-and-resources/data-and-statistics) says its Open Data Portal "does not include the legacy patent statistic reports known as the Patent Technology Monitoring Team (PTMT) Reports". No official calendar-year replacement was found.

## Terms

https://www.uspto.gov/terms-use-uspto-websites (read 23 December 2026): "Pursuant to federal law, most government-produced materials appearing on this website are not subject to copyright restrictions within the United States and are therefore in the public domain. Public domain information may be freely distributed and copied, but it is requested that in any subsequent use the United States Patent and Trademark Office (USPTO) be given appropriate acknowledgement (e.g., "Source: United States Patent and Trademark Office, www.uspto.gov"). The USPTO reserves the right to assert copyright protection internationally."

## Source faults found

- h_counts, foreign residents 1975: 36,271. us_stat gives 25,285 foreign utility patents that year, and only 4,432 design and plant patents were granted in all, so the most it could be is 29,717. Probably 26,271, but not confirmed. Blank.
- h_counts, foreign residents 2020: 223,727 (57.6%). us_stat gives 187,474 foreign utility patents and a 53% foreign share of all patents; fiscal 2020 was 52.8%. The printed figure would need 36,253 of the 36,275 design and plant patents to be foreign. Blank.
- h_counts, foreign residents 1963 to 1965: 8,505, 8,966 and 12,525. The note says they include designs and plants, but they equal us_stat's foreign utility patents alone (8,505, 8,965, 12,526). us_stat prints an 18%, 18% and 19% foreign share of all patents; the h_counts figures give 17.4%, 17.9% and 18.9%. Published as printed, with a note. Years before 1963 have no second table to check against.
- us_stat, foreign utility applications 2019: 321,449 with 285,113 from the US, against a total of 621,453. Blank.
- us_stat, foreign utility applications 2013: printed "283.781"; read as 283,781, which adds to the total.
- The two calendar tables differ in 2020: plant applications 976 (h_counts) and 1,171 (us_stat); utility grants 352,066 and 352,049. Every other shared figure from 1963 matches. Each file keeps its own source's figure.
- Workload Tables, fiscal 2024 and 2025: Table 1 and the multi-year Tables 2 and 6 were not updated together (utility grants 2024: 327,767 and 326,189; utility applications 2025: 611,446 and 611,540). We use Tables 2 and 6, except for 2019 applications.
- Workload Tables, Table 2, fiscal 2019: utility 621,272 and total 669,098 count the 1,159 plant and 1,096 reissue applications twice. Table 1 in the FY2022 and FY2023 editions gives 619,017 and 666,843, lower by exactly 2,255. We use Table 1.
- Workload Tables, Table 2, total applications: equals the four types up to 2019; the four types plus continued prosecution applications (CPA) from 2020 to 2024 (1,334, 1,055, 1,092, 976, 1,256). In 2025 it is 193 above the four types and in 2026 268 below, not explained by the source.
- Grants are revised after publication as patents are withdrawn: fiscal 2022 was 361,435 in the FY2022 edition and 353,107 from FY2023 on.
- Workload Tables hold hidden rows and columns with older years. We do not use them.

## Notes behind the README

- First-named inventor's residence decides origin, in both the calendar and the fiscal reports: PTMT FAQ, question 2, https://web.archive.org/web/20210322002438/https://www.uspto.gov/web/offices/ac/ido/oeip/taf/data/faq.htm
- 1979: Zvi Griliches, "Patents: Recent Trends and Puzzles", Brookings Papers on Economic Activity: Microeconomics 1989, https://www.brookings.edu/wp-content/uploads/1989/01/1989_bpeamicro_griliches.pdf : a "sharp dip in 1979 due to the lack of budget for printing the approved patents".
- No claim is made about why applications before 1840 are missing; the table only prints "n/a".
