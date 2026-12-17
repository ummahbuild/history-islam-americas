# Saint Vincent and the Grenadines (VC)

Updated 2026-12-18. This is a research dossier, not a verified narrative.

## Research question

Use an archive survey to locate firsthand records without overstating digitization.

## Search vocabulary (historical terms are archival queries, not modern labels)

St Vincent; Saint Vincent; slave register; Mandingo; Muslim; Mahometan; EAP345

## Approach

Use EAP345 survey and dLOC; confirm actual holdings and access separately. No direct Muslim-specific manuscript currently registered.

## Archive and partner leads

British Library EAP; national archive; dLOC (not confirmed partners).

## Source registry

| Access class | Count |
|---|---:|
| catalogue | 1 |
| contextual_site | 1 |
| digitized_collection | 1 |

### Source links

An item marked digitized is indexed from the institution description, not necessarily fully reviewed. Collection records may encompass many unexamined objects.
- **caribbean-dloc-newspapers** — [Caribbean Newspaper Digital Collection](https://www.dloc.com/cndl) (digitized_collection; catalogued; Digital Library of the Caribbean; reference: pending). Search languages and historical island names; verify country/date holdings rather than assume exhaustive coverage. Rights: Link only; check item-level rights and access before reuse.
- **caribbean-tna-t71** — [T 71 slave registers and compensation claims](https://www.nationalarchives.gov.uk/explore-the-collection/explore-by-time-period/georgians/1833-abolition-of-slavery-act-and-compensation-claims/) (contextual_site; catalogued; UK National Archives; reference: T 71; AO 14; NDO 4). Registry and example; exact country coverage, folio and digitization require verification. Rights: Link only; check item-level rights and access before reuse.
- **vc-eap345-survey** — [Survey of endangered archives of St Vincent](https://eap.bl.uk/sites/default/files/legacy-eap/downloads/eap345_survey.pdf) (catalogue; catalogued; British Library EAP; reference: EAP345). Survey report, not digitized original registers; use to identify archives. Rights: Link only; check item-level rights and access before reuse.

## Contributor deliverable

5 item leads or documented archive gaps.

- Add individual item metadata in `data/sources.jsonl` before making historical assertions.
- Log exact search expression, date, repository, result identifiers, access status and negative results.
- Cite original page/folio and source-language text; keep translations separate and request qualified human review.
- Record uncertainty, possible alternative explanation, and permissions. No identity inferred from name, language, geography or occupation alone.
- Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests`.
