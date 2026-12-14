"""Render the profile and complete project catalogue from the same table."""
import csv
from itertools import groupby
from pathlib import Path

ROOT = "https://github.com/davidjstudholme/"
with open("projects.tsv", encoding="utf8", newline="") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
if len({r["repository"] for r in rows}) != len(rows):
    raise ValueError("Duplicate repository")

def render(full):
    if full:
        lines = ["# Research catalogue", "",
                 f"[Back to my profile]({ROOT}davidjstudholme) · [Download the project table]({ROOT}davidjstudholme/raw/main/projects.tsv) · [Publication record](https://orcid.org/0000-0002-3010-6637)", "",
                 "This index covers research and teaching repositories. Follow project titles for methods and provenance. For reuse, check the licence of each resource and cite the paper, dataset or archived version you used. A dash indicates that no separate link is listed."]
        lines.extend(["", "## Collaborative projects", "", "[Xanthomonas Threats](https://bacterialplantdiseases.uk/xanthomonas-threats/) · [Publications and other outputs](https://bacterialplantdiseases.uk/xanthomonas-threats-project-outputs/)", "", f"The project team also developed PhytoBacExplorer. See the [taxon curation repository]({ROOT}phytobacexplorer-curation) for the bacterial taxa covered."])
    else:
        lines = [Path("intro.md").read_text(encoding="utf8").rstrip()]
    selected = [r for r in rows if full or r["featured"] == "yes"]
    for theme, group in groupby(selected, key=lambda r: r["theme"]):
        lines.extend(["", f"### {theme}", "", "| Project | Resources |", "|---|---|"])
        for r in group:
            links = []
            if r["doi"]:
                links.append(f'[{r["label"] or "Paper"}](https://doi.org/{r["doi"]})')
            if r["bioproject"]:
                acc = r["bioproject"]
                links.append(f"[{acc}](https://www.ncbi.nlm.nih.gov/bioproject/{acc})")
            if full and r["zenodo"]:
                links.append(f'[Zenodo](https://doi.org/10.5281/zenodo.{r["zenodo"]})')
            note = "<br>" + r["note"] if full and r["note"] else ""
            resources = " · ".join(links) or r["label"] or "—"
            lines.append(f'| [{r["project"]}]({ROOT}{r["repository"]}){note} | {resources} |')
    return "\n".join(lines) + "\n"

for name in ("README.md", "RESEARCH_CATALOGUE.md"):
    Path(name).write_text(render(name != "README.md"), encoding="utf8")
