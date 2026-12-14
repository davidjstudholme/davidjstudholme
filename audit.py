"""Read-only review of public links and ORCID DOI coverage."""
import csv
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

ORCID = "https://pub.orcid.org/v3.0/0000-0002-3010-6637/works"

def works(data):
    for group in data["group"]:
        for item in group["work-summary"]:
            for identifier in (item.get("external-ids") or {}).get("external-id", []):
                if identifier["external-id-type"].lower() == "doi":
                    doi = re.sub(r"^https?://(dx[.])?doi[.]org/", "", identifier["external-id-value"].strip().lower())
                    yield doi, item["title"]["title"]["value"]

def check(url):
    try:
        with urlopen(Request(url, headers={"User-Agent": "Studholme-profile-link-check/1.0"}), timeout=20) as response:
            response.read(128)
    except Exception as e:
        return f"{url} — {e}"

def main():
    with open("projects.tsv", encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    known = {r["doi"].lower() for r in rows if r["doi"]}
    known.update("10.5281/zenodo." + r["zenodo"] for r in rows if r["zenodo"])
    failures = []
    try:
        with urlopen(Request(ORCID, headers={"Accept": "application/json"}), timeout=45) as response:
            public = dict(works(json.load(response)))
        if not public:
            raise ValueError("No public DOIs returned")
        print("Catalogue DOIs also on ORCID:", len(known & public.keys()))
        print("Catalogue DOIs absent from ORCID (check version differences):")
        print(*sorted(known - public.keys()), sep="\n")
        print("Other ORCID works for editorial review, including unrelated research:")
        for doi in sorted(public.keys() - known):
            print(" ", doi, " ".join(public[doi].split()))
    except Exception as e:
        failures.append(f"ORCID lookup failed — {e}")
    pages = [Path(p).read_text(encoding="utf8") for p in ("README.md", "RESEARCH_CATALOGUE.md", "XANTHOMONAS_THREATS.md")]
    urls = sorted(set(re.findall(r"\]\((https://[^)]+)\)", "\n".join(pages))))
    with ThreadPoolExecutor(2) as pool:
        failures.extend(filter(None, pool.map(check, urls)))
    print("Links checked:", len(urls))
    if failures:
        print(*failures, sep="\n")
        raise SystemExit("Review inaccessible resources, including possible temporary blocks.")

if __name__ == "__main__":
    main()
