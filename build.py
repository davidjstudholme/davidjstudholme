"""Run with Python 3 from the repository root."""
import csv
from pathlib import Path

lines = [Path("intro.md").read_text(encoding="utf8").rstrip()]
theme = None
with open("projects.tsv", encoding="utf8", newline="") as source:
    for row in csv.DictReader(source, delimiter="\t"):
        if row["theme"] != theme:
            theme = row["theme"]
            lines.extend(["", f"### {theme}", "", "| Project | Resources |", "|---|---|"])
        repo = row["repository"]
        project = row["project"]
        links = []
        if row["doi"]:
            label = row["label"] or "Paper"
            links.append(f'[{label}](https://doi.org/{row["doi"]})')
        if row["bioproject"]:
            acc = row["bioproject"]
            links.append(f"[{acc}](https://www.ncbi.nlm.nih.gov/bioproject/{acc})")
        resources = " · ".join(links) or row["label"] or "—"
        lines.append(f"| [{project}](https://github.com/davidjstudholme/{repo}) | {resources} |")
Path("README.md").write_text("\n".join(lines) + "\n", encoding="utf8")
