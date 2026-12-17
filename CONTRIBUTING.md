# Contributing

We welcome historians, archivists, archaeologists, genealogists, language specialists, AI engineers, software developers, designers, educators and descendant/community contributors. You do not need to be a programmer to contribute. Start with an issue describing one bounded task, or open a PR directly.

## Contributions
- **Source discovery:** locate original records and archive IDs, add rights/access notes, document unsuccessful searches.
- **Language and manuscript work:** diplomatic transcription, alternative readings, translation, script identification and historical comparisons. Distinguish direct observations from interpretation.
- **Historical review:** verify dates, identities, context and conflicting scholarship; critique our claims.
- **Engineering:** validation, metadata search, IIIF viewer, provenance graph, multilingual access, visualizations and evaluation tools.
- **Community support:** consent-led oral histories, cultural context and feedback. Obtain permissions before recording or sharing.
- **Education:** source-backed stories and exhibits after review.

## Workflow
1. Read AGENTS.md, evidence policy and data model.
2. Fork/branch; keep each PR small and focused. Check existing IDs and duplicates.
3. Add source metadata before claims; cite item, page/folio and stable URL. Do not upload scans unless rights explicitly permit.
4. Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests`.
5. Explain your changes, sources, access status, license, uncertainty and open questions in the PR. Disclose AI use and model/date if applicable.
6. A maintainer reviews structure and rights; historical or linguistic assertions need a relevant human specialist. Do not invent reviewers or imply approval.

## Review levels
- Seed/lead: location reported, content not verified directly.
- Catalogued: institution/catalogue description located.
- Examined: relevant page inspected, limitation recorded.
- Reviewed: independent qualified human reviewer has checked evidence and recorded rationale.

Corrections are welcome. Do not erase earlier evidence or uncertainty; document changes. Be courteous to communities and scholars. See CODE_OF_CONDUCT.md.

By submitting original code/documentation you intend it to be distributable under the project MIT license; do not submit third-party material without authority. Third-party metadata, scan, transcription and translation rights remain separate. If unsure, submit only an archival pointer and request guidance.

## First contribution ideas

Pick one manuscript, country, archive, language, historical connection, or software feature. Open an issue with the question, candidate source, expected deliverable, and any specialist review needed. Non-technical contributors may submit links, corrections, or questions as issues. Research contrary evidence as actively as supporting evidence; never assign ethnicity or religion from a name alone. Avoid posting sensitive archaeological coordinates or private family information.
