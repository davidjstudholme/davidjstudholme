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
        lines.extend(["", "## Collaborative projects", "", "[Xanthomonas Threats](https://bacterialplantdiseases.uk/xanthomonas-threats/) · [Publications and other outputs](https://bacterialplantdiseases.uk/xanthomonas-threats-project-outputs/)", "", "[Sequence datasets and conference posters](https://github.com/davidjstudholme/davidjstudholme/blob/main/XANTHOMONAS_THREATS.md)", "", f"The project team also developed PhytoBacExplorer. See the [taxon curation repository]({ROOT}phytobacexplorer-curation) for the bacterial taxa covered."])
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

# Historical snapshot from Table 1.1 of the October 2024 final report.
with open("threats.tsv", encoding="utf8", newline="") as source:
    datasets = list(csv.DictReader(source, delimiter="\t"))
if (len(datasets) != 33 or len({r["bioproject"] for r in datasets}) != 33
        or sum(int(r["genomes_reported"]) for r in datasets) != 1011):
    raise ValueError("Check the accessions and counts against Table 1.1")

guide = """# Xanthomonas Threats

[Project overview](https://bacterialplantdiseases.uk/xanthomonas-threats/) · [Programme outputs](https://bacterialplantdiseases.uk/xanthomonas-threats-project-outputs/) · [Research catalogue](RESEARCH_CATALOGUE.md)

**Xanthomonas plant diseases: mitigating existing, emerging and future threats to UK agriculture** brought together the University of Warwick (BB/T010924/1), Fera Science (BB/T010908/1) and the University of Exeter (BB/T010916/1). David Studholme was the named Exeter investigator.

[Browse 33 BioProjects](#sequence-datasets) · [View five posters](#conference-posters) · [Download the TSV](https://github.com/davidjstudholme/davidjstudholme/raw/main/threats.tsv)

## Sequence datasets

The October 2024 final report lists **1,011 bacterial genomes** in Table 1.1 (p. 19). The counts and collection labels below describe that report. NCBI records may now include later submissions or revised identifications. Counts refer to reported genomes and do not establish how many distinct strains, sequencing runs or assemblies are available today.

Select an accession for the NCBI project record. The adjacent searches show linked reads and assemblies where available. In the historical labels, X. denotes *Xanthomonas*, WHRI refers to the Warwick collection and NCPPB is the National Collection of Plant Pathogenic Bacteria.

| BioProject | Collection as reported | Genomes | NCBI searches |
|---|---|---:|---|"""
lines = [guide]
for item in datasets:
    acc = item["bioproject"]
    lines.append(f'| [{acc}](https://www.ncbi.nlm.nih.gov/bioproject/{acc}) | {item["collection_as_reported"]} | {item["genomes_reported"]} | [Reads](https://www.ncbi.nlm.nih.gov/sra/?term={acc}) · [Assemblies](https://www.ncbi.nlm.nih.gov/datasets/genome/?bioproject={acc}) |')
lines.append("""| **Total** | | **1,011** | |

### Related analyses

- [Serbian brassica isolates](https://github.com/davidjstudholme/xanthomonas-campestris-serbia) · PRJNA985555
- [Serbian and Montenegrin *X. arboricola* collection](https://github.com/davidjstudholme/xanthomonas-arboricola-serbia) · PRJNA982436
- [NCPPB reassessment](https://github.com/davidjstudholme/ncppb-xanthomonas-identification) · see the study scope for how collection records relate to analytical representatives.
- [Transfer of 20 pathovars](https://github.com/davidjstudholme/phylogenomics-xanthomonas-2) · [Journal article](https://doi.org/10.3390/taxonomy3010003)

## Conference posters

These are team outputs listed in the final report. Dates refer to Zenodo deposits or the year cited in the report. Follow each link for the full author list and citation.

| First author | Year | Poster topic | Zenodo |
|---|---:|---|---|
| Harrison et al. | 2023 | Proposed transfer of 20 pathovars to *X. euvesicatoria* | [8330865](https://doi.org/10.5281/zenodo.8330865) |
| Aspin et al. | 2023 | Bacterial leaf streak of maize in a European context | [8392974](https://doi.org/10.5281/zenodo.8392974) |
| Wacker et al. | 2024 | Genus-level diagnostics for *Xanthomonas* | [12701552](https://doi.org/10.5281/zenodo.12701552) |
| Vicente et al. | 2023 | Diversity of *X. nasturtii* in watercress black rot | [8390337](https://doi.org/10.5281/zenodo.8390337) |
| Carroll et al. | 2023 | Angular leaf spot of strawberry | [8393107](https://doi.org/10.5281/zenodo.8393107) |
""")
Path("XANTHOMONAS_THREATS.md").write_text("\n".join(lines), encoding="utf8")
