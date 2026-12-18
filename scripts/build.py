"""Build first-time asylum applicants in the EU and EFTA (Eurostat migr_asyappctzm).

Fetches two Eurostat API queries (JSON-stat), keeps them in archive/, and writes:
  data/monthly-by-country.csv      first-time applicants from outside the EU, by country
                                   receiving the application, one row per country and month
  data/monthly-by-citizenship.csv  first-time applicants to the EU as a whole, by citizenship,
                                   one row per citizenship and month (no aggregate rows)

Standard library only. Run: python3 scripts/build.py [--offline]
"""
import csv
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/migr_asyappctzm?format=JSON&lang=EN&sex=T&age=TOTAL&applicant=FRST&unit=PER"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
QUERIES = {"by-country.json": "&citizen=EXT_EU27_2020", "by-citizenship.json": "&geo=EU27_2020"}
AGGREGATES = {"TOTAL", "EXT_EU27_2020", "EU27_2020", "UK_OCT"}


def fetch():
    for name, q in QUERIES.items():
        req = urllib.request.Request(API + q, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
        d = json.loads(body)
        assert d.get("value"), f"{name}: no values"
        (ROOT / "archive" / name).write_bytes(body)


def load(name, dim):
    d = json.loads((ROOT / "archive" / name).read_text())
    dims, size = d["id"], d["size"]
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda x: x[1]) for k in dims}
    out = {}
    for idx, v in d["value"].items():
        i, key = int(idx), {}
        for k, s in zip(reversed(dims), reversed(size)):
            key[k] = cats[k][i % s][0]
            i //= s
        out[(key[dim], key["time"])] = int(v)
    return d, out


def main():
    if "--offline" not in sys.argv:
        fetch()
    dg, g = load("by-country.json", "geo")
    dc, c = load("by-citizenship.json", "citizen")
    gl = dict(dg["dimension"]["geo"]["category"]["label"], EU27_2020="European Union (27)")
    cl = dc["dimension"]["citizen"]["category"]["label"]
    by_country = sorted([[t, k, gl[k], v] for (k, t), v in g.items()], key=lambda r: (r[0], r[1] != "EU27_2020", r[1]))
    by_cit = sorted([[t, k, cl[k], v] for (k, t), v in c.items() if k not in AGGREGATES], key=lambda r: (r[0], r[1]))
    assert len(by_country) > 4000 and len(by_cit) > 20000, (len(by_country), len(by_cit))
    for name, head, rows in [
        ("monthly-by-country.csv", ["month", "geo", "country", "first_time_applicants"], by_country),
        ("monthly-by-citizenship.csv", ["month", "citizenship_code", "citizenship", "first_time_applicants"], by_cit),
    ]:
        with open(ROOT / "data" / name, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
    print(f"{len(by_country)} country rows, {len(by_cit)} citizenship rows, to {max(r[0] for r in by_country)}; Eurostat updated {dg.get('updated')}")


if __name__ == "__main__":
    main()
