# Profile maintenance and handover

## Update a project

Edit intro.md for the biography. Edit projects.tsv for both tables. Keep themes contiguous and retain all nine tab-separated fields. Use the repository name without the owner, a bare publication DOI, a PRJNA accession and the numeric Zenodo record ID. Leave unknowns empty. Use label for publication status or a project without a DOI. Set featured to yes for the shorter profile. Use note for catalogue-only provenance.

Run `python3 build.py` and review both generated pages. Commit them with their sources, especially when publishing through integrations that may not trigger Actions. Direct edits to generated pages will be overwritten. Refresh profile rebuilds both on input pushes to main or manual dispatch and needs contents write permission.

## Monthly review

[Review links and ORCID](https://github.com/davidjstudholme/davidjstudholme/actions/workflows/audit.yml) runs on the first of each month at 08:23 UTC or by manual dispatch. Check the job log for DOI differences and unreachable links. Run `python3 audit.py` locally with internet access if needed. Both scripts use standard Python 3.10+.

Check inaccessible links in a browser before editing. Rate limits, redirects and publisher restrictions can give false alarms. The audit checks reachability, not scientific identity. It compares public ORCID DOIs with article and archive IDs. Examine titles and versions, confirm repository relevance and update the TSV manually. Never infer that a missing DOI indicates a missing publication. The profile covers only a subset of the author's work.

## Editorial priorities

- Verify the first live runs of both workflows in Actions. Check repository settings if no runs appear.
- Review the pepper soft rot article and Teign preprint for status changes. Check release permission before linking Reseda deposits.
- Preserve the distinction between original published datasets and later reassemblies. Keep accession-level inventories in project repositories.
- Check new public projects for a clear README, a stable citation and public data links. Link back to the profile and catalogue from active project READMEs. Preserve archived snapshots.
- Review featured projects periodically to keep the profile concise. For a new publication with no matching repository, retain it on ORCID.

## Xanthomonas Threats

Keep threats.tsv as a historical transcription of Table 1.1, page 19 of the October 2024 final report. Preserve original labels and counts even when current NCBI records differ. Edit poster references in build.py and regenerate XANTHOMONAS_THREATS.md alongside both overview pages. The monthly link audit includes this guide.
