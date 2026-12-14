# Updating the research profile

Edit intro.md for the biography and projects.tsv for the project tables. Keep the six tab-separated fields, group rows by theme and use the repository name without the owner. Enter a bare DOI and a single NCBI BioProject accession where applicable. Leave unknown fields empty. The label defaults to Paper for a DOI. Use Preprint or Accepted article where appropriate.

Run `python3 build.py` from the repository root and review `git diff README.md` before committing. The Refresh profile workflow runs on changes to these inputs or build.py on main and can also be started manually. Direct edits to README.md will be overwritten.

The catalogue is curated. Check publication status and public data release before adding links. Review the pepper soft rot DOI after publication, the Teign preprint for a journal version and the Reseda RNA-seq project after public release. Keep project-specific accession lists in their own repositories.
