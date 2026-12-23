"""Build US patent applications and grants by year, 1790 to now, from the US Patent and Trademark Office (USPTO).

Two kinds of source, never spliced:
- Calendar years 1790-2020: two finished tables that USPTO took off its site in 2026. The copies in archive/
  come from the Internet Archive (see archive/PROVENANCE.md).
- Fiscal years from 2002: the Workload Tables workbooks, one a year. Each new workbook linked from USPTO's
  annual reports page is saved to archive/ so that years which drop out of later editions are not lost.
  Only the rows and columns USPTO shows are read; hidden ones are skipped. The newest edition wins.

Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import html
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
PAGE = "https://www.uspto.gov/about-us/performance-and-planning/uspto-annual-reports"
UA = {"User-Agent": "DataHub (+https://datahub.io)"}
BOOK = re.compile(r"USPTOFY(\d\d)WorkloadTables\.xlsx$")
FIRST_LIVE = 26  # editions up to FY2025 are finished and already in archive/

# Printed foreign-resident counts that cannot be right: they need more foreign design and plant patents
# than USPTO's own companion table allows. The count is left blank and the printed figure put in the note.
BAD_FOREIGN = {
    1975: "Grants to foreign residents printed as 36,271; not possible with 25,285 foreign utility patents and 4,432 design and plant patents in all, so left blank",
    2020: "Grants to foreign residents printed as 223,727 (58%); USPTO's companion table gives 53%, so left blank",
}


def get(url):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError:
            raise  # a refusal is an answer
        except OSError:
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))


def fetch_new_books():
    page = get(PAGE).decode("utf-8", "replace")
    links = {}
    for href in re.findall(r'href="([^"]+)"', page):
        m = BOOK.search(href)
        if m:
            links[int(m[1])] = urllib.parse.urljoin(PAGE, href)
    assert links and max(links) >= FIRST_LIVE, f"no current Workload Tables on {PAGE}: {links}"
    for fy, url in sorted(links.items()):
        if fy >= FIRST_LIVE:
            body = get(url)
            assert body[:2] == b"PK", f"{url} is not a workbook"
            (ARCHIVE / f"USPTOFY{fy}WorkloadTables.xlsx").write_bytes(body)


def table_rows(name):
    """Rows of the old HTML tables that start with a year."""
    text = (ARCHIVE / name).read_text("latin-1")
    out = {}
    for tr in re.findall(r"(?is)<tr.*?(?=<tr|</table)", text):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", c)).replace("\xa0", " ")).strip()
                 for c in re.findall(r"(?is)<t[dh][^>]*>(.*?)(?=<t[dh]|</t[dhr]|$)", tr)]
        if cells and re.match(r"\d{4}\b", cells[0]):
            assert int(cells[0][:4]) not in out, cells
            out[int(cells[0][:4])] = cells
    return text, out


def num(s):
    s = s.strip()
    if s in ("", "n/a", "n/a**", "(b)"):
        return None
    assert re.fullmatch(r"\d{1,3}([,.]\d{3})*|\d+", s), s  # one figure is printed 283.781 for 283,781
    return int(re.sub(r"[,.]", "", s))


def pct(part, whole):
    return None if part is None or not whole else round(part / whole * 100, 1)


def calendar_years():
    text, rows = table_rows("h_counts.htm")
    assert "Patent Grants" in text and "Calendar Years 1790 to the Present" in text
    assert sorted(rows) == list(range(1790, 2021)) and {len(r) for r in rows.values()} == {9}
    out = []
    for y in sorted(rows):
        ua, da, pa, ug, _, dg, pg, foreign = (num(c) if i != 4 else c for i, c in enumerate(rows[y][1:]))
        total = ug + (dg or 0) + (pg or 0)
        note = BAD_FOREIGN.get(y, "")
        if y in BAD_FOREIGN:
            foreign = None
        if y == 1836:
            note = "599 of these were granted before the Patent Act of 4 July 1836; utility count includes design patents"
        elif 1837 <= y <= 1842:
            note = "Utility count includes design patents"
        elif 1963 <= y <= 1965:
            # equal, to within 1, to the foreign utility patents alone in us_stat.htm
            assert abs(foreign - num(table_rows("us_stat.htm")[1][y][10])) <= 1, y
            note = "Grants to foreign residents appear to count utility patents only, so they are slightly too low"
        assert foreign is None or foreign < total, y
        out.append(dict(year=y, utility_applications=ua, design_applications=da, plant_applications=pa,
                        utility_grants=ug, design_grants=dg, plant_grants=pg, total_grants=total,
                        foreign_resident_grants=foreign, note=note))
    assert out[0]["utility_grants"] == 3 and out[-2]["utility_grants"] == 354430
    return out


def origin():
    text, rows = table_rows("us_stat.htm")
    assert "Calendar Years 1963 - 2020" in re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", text))
    assert sorted(rows) == list(range(1963, 2021)) and {len(r) for r in rows.values()} == {19}
    out = []
    for y in sorted(rows):
        r = rows[y]
        a_us, a_for, a_all, g_us, g_for, g_all, d, p, re_, tot = (num(r[i]) for i in (1, 2, 4, 9, 10, 12, 13, 14, 15, 16))
        note = ""
        if a_us and abs(a_us + a_for - a_all) > 1:
            assert y == 2019, (y, a_us, a_for, a_all)
            note = "Foreign-origin applications printed as 321,449; with 285,113 US-origin they do not add to the total, so left blank"
            a_for = None
        assert abs(g_us + g_for - g_all) <= 1 and g_all + d + p + re_ == tot, (y, r)
        out.append(dict(year=y, us_utility_applications=a_us, foreign_utility_applications=a_for,
                        utility_applications=a_all, us_utility_grants=g_us, foreign_utility_grants=g_for,
                        utility_grants=g_all, foreign_share_of_utility_grants=pct(g_for, g_all),
                        reissue_grants=re_, total_grants_with_reissues=tot, note=note))
    return out


def sheet(book, n):
    ws = next(w for w in book if w.title.strip() == f"Table {n} (Patents)")
    hidden = {c for d in ws.column_dimensions.values() if d.hidden for c in range(d.min, d.max + 1)}
    return [[v for j, v in enumerate(row, 1) if j not in hidden]
            for i, row in enumerate(ws.iter_rows(values_only=True), 1) if not ws.row_dimensions[i].hidden]


def fy(v):
    m = re.match(r"\s*(20\d\d)\b", str(v))
    return int(m[1]) if m else None


def fix_2019(d, rows):
    """Table 2's utility figure for 2019 counts plant and reissue applications that also have their own columns.
    Table 1 (summary), in the two editions that show 2019, has it without them."""
    col = [fy(v) for v in next(r for r in rows if str(r[0]).startswith("Patent Examining"))].index(2019)
    utility = next(r for r in rows if re.match(r"Utility\d", str(r[0])))[col]
    total = next(r for r in rows if str(r[0]).startswith("Applications Filed, Total"))[col]
    others = d["plant_applications"] + d["reissue_applications"]
    assert d["utility_applications"] - utility == d["total_applications"] - total == others, (utility, total)
    assert utility + others + d["design_applications"] == total
    d.update(utility_applications=utility, total_applications=total,
             note="Utility and total applications from the office's Table 1; its Table 2 counts 2,255 plant and reissue applications twice")


def check_total(r):
    """2020 to 2024: total = types + continued design applications. Other years: total = types, but for the
    latest two (2025 +193, 2026 -268), whose parts the office has not updated together."""
    gap = r["total_applications"] - sum(r[c] for c in ("utility_applications", "design_applications",
                                                      "plant_applications", "reissue_applications"))
    if r["year"] < 2020:
        assert gap == 0, r
    elif gap != r["continued_design_applications"]:
        assert r["year"] >= 2025 and abs(gap) <= 0.002 * r["total_applications"], r
        r["note"] = f"Total applications are {abs(gap)} {'more' if gap > 0 else 'fewer'} than the four types add up to; the source does not say why"
    grants = sum(r[c] for c in ("utility_grants", "design_grants", "plant_grants", "reissue_grants"))
    assert abs(grants - r["total_grants"]) <= 1, r


def fiscal_years():
    years, prelim = {}, None
    books = sorted(ARCHIVE.glob("USPTOFY*WorkloadTables.xlsx"), key=lambda p: int(BOOK.search(p.name)[1]))
    assert len(books) >= 5
    for path in books:
        edition = 2000 + int(BOOK.search(path.name)[1])
        book = openpyxl.load_workbook(path, data_only=True)
        # Table 2: applications by type; Table 6: patents issued
        for n, head, cols in [
            (2, ["Utility", "Serialized", "RCE", "Design", "CPA", "Plant", "Reissue", "Total"],
             ["utility_applications", "of_which_new_filings", "of_which_continued_examination", "design_applications", "continued_design_applications",
              "plant_applications", "reissue_applications", "total_applications"]),
            (6, ["Utility", "Design", "Plant", "Reissue", "Total"],
             ["utility_grants", "design_grants", "plant_grants", "reissue_grants", "total_grants"])]:
            rows = sheet(book, n)
            h = next(r for r in rows if r[0] == "Year")
            got = [re.sub(r"[^A-Za-z].*", "", str(c)) for c in h[1:len(head) + 1]]
            assert got == head, (path.name, n, got)
            seen = [fy(r[0]) for r in rows if fy(r[0]) and isinstance(r[1], int)]
            assert seen == list(range(edition - 20, edition + 1)), (path.name, n, seen)
            for r in rows:
                if fy(r[0]) in seen and isinstance(r[1], int):
                    d = years.setdefault(fy(r[0]), {"year": fy(r[0])})
                    vals = dict(zip(cols, r[1:]))
                    d.update(vals)
        if edition in (2022, 2023):
            summary = sheet(book, 1)
        # Tables 9 and 10: applications by, and patents issued to, residents of other countries
        t9, t10 = sheet(book, 9), sheet(book, 10)
        assert "FOREIGN COUNTRIES" in str(t9[1][0]) + str(t9[2][0]) + str(t10[2][0]) + str(t10[1][0])
        for rows, col in [(t9, "foreign_applications"), (t10, "foreign_grants")]:
            h = next(r for r in rows if r[0] == "Residence")
            total = next(r for r in rows if str(r[0]).strip() == "Total")
            at = [(j, fy(v)) for j, v in enumerate(h) if fy(v)]
            assert [y for _, y in at] == list(range(edition - 4, edition + 1)), (path.name, col, at)
            for (j, y), (k, _) in zip(at, at[1:] + [(at[-1][0] + 2 if col == "foreign_applications" else at[-1][0] + 1, None)]):
                vals = [v for v in total[j:k] if isinstance(v, int)]  # from 2019 applications are split in two
                assert vals or edition < 2026, (path.name, col, y)
                if vals:
                    years[y][col] = sum(vals)
        text = " ".join(str(v) for r in sheet(book, 2)[:8] for v in r if v)
        prelim = edition if f"Preliminary for FY {edition}" in text else None
    fix_2019(years[2019], summary)  # after the loop: later editions repeat the double count
    out = [years[y] for y in sorted(years)]
    assert out[17]["utility_applications"] == 619017 and out[17]["total_applications"] == 666843
    assert [r["year"] for r in out] == list(range(2002, out[-1]["year"] + 1)) and out[-1]["year"] >= 2026
    for r in out:
        check_total(r)
        r["foreign_share_of_grants"] = pct(r.get("foreign_grants"), r["total_grants"])
        r["applications_status"] = "Preliminary" if r["year"] == prelim else "Final"
        assert (r.get("foreign_grants") is not None) == (r["year"] >= 2018), r
        assert r["foreign_share_of_grants"] is None or 45 < r["foreign_share_of_grants"] < 75, r
    return out


def write(name, rows, cols):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n", extrasaction="raise")
        w.writeheader()
        w.writerows({c: "" if r.get(c) is None else r[c] for c in cols} for r in rows)


def main():
    fetch_new_books()
    cal, org, fis = calendar_years(), origin(), fiscal_years()
    both = []
    for r in cal:
        # 1836 mixes patents granted under two laws, and foreign residents were counted for only one of them
        f = None if r["year"] == 1836 else r["foreign_resident_grants"]
        both.append(dict(year=r["year"], year_type="Calendar year", grants=r["total_grants"], foreign_grants=f,
                         foreign_share=pct(f, r["total_grants"])))
    for r in fis:
        both.append(dict(year=r["year"], year_type="Fiscal year", grants=r["total_grants"],
                         foreign_grants=r.get("foreign_grants"), foreign_share=r["foreign_share_of_grants"]))
    write("grants-and-foreign-share.csv", both, list(both[0]))
    write("patents-by-calendar-year.csv", cal, list(cal[0]))
    write("utility-patents-by-origin.csv", org, list(org[0]))
    write("patents-by-fiscal-year.csv", fis, [
        "year", "utility_applications", "of_which_new_filings", "of_which_continued_examination", "design_applications",
        "continued_design_applications", "plant_applications", "reissue_applications", "total_applications", "foreign_applications", "applications_status",
        "utility_grants", "design_grants", "plant_grants", "reissue_grants", "total_grants", "foreign_grants",
        "foreign_share_of_grants", "note"])
    print(f"calendar {len(cal)} years, origin {len(org)}, fiscal {len(fis)} ({fis[0]['year']}-{fis[-1]['year']})")


if __name__ == "__main__":
    main()
