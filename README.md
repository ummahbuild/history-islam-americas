# History of Islam in the Americas

An open, evidence-first digital humanities initiative by [ummah.build](https://ummah.build) to document Islam in the Americas, with particular attention to enslaved African Muslims, West African intellectual traditions, and their diasporic legacies.

## Why this matters

Long before 20th-century Muslim movements and modern immigration, people forcibly transported across the Atlantic carried Islamic knowledge, languages, scholarship and religious practices into the Americas. Their surviving accounts, manuscripts, letters, portraits, court records and material culture are scattered across institutions and languages. We want to make that evidence easier to discover, understand and verify — without inventing a predetermined history.

Our starting cases include Omar ibn Said (North Carolina), Bilali Muhammad (Georgia), Sheikh Sana See (Panama), Muhammad Kabā Saghanughu and Abu Bakr al-Siddiq Watara (Jamaica), and the Malê community (Brazil). The African comparison corpus includes Arabic and Ajami collections from Guinea, Senegal, Mali and neighboring regions. See the [research plan](docs/RESEARCH_PLAN.md).

## Start here

- [Live contributor queue](docs/CONTRIBUTOR_QUEUE.md) — country and engineering tasks with GitHub issues.
- [Contributing](CONTRIBUTING.md) — researchers, historians, archivists, translators, engineers and community contributors.
- [AGENTS.md](AGENTS.md) — operational instructions for AI-assisted research.
- [Agent reference index](llms.txt) — compact navigation and stable citation conventions.
- [Source catalogue](data/sources.jsonl) — machine-readable seed records.
- [Expanded country dossiers](docs/countries/README.md) — scoped searches, archive pointers and deliverables.
- [Country research coverage](docs/COUNTRIES.md) — Americas and West Africa; gaps marked explicitly.
- [Source and tool directory](docs/RESOURCES.md) — archives, digital humanities projects and technical standards.
- [Evidence, ethics and rights](docs/EVIDENCE_AND_RIGHTS.md) — mandatory research and publishing rules.
- [Data model](docs/DATA_MODEL.md) — stable IDs, source states, claim and connection schemas.
- [Founding-era evidence and accountability](docs/FOUNDING_ERA.md) — documented religious liberty and its contradictions.
- [Research backlog](ROADMAP.md) — proposed milestones and volunteer tasks.

## Proposed products

1. Manuscript explorer: original image, transcription, translation, evidence and review.
2. Atlantic Muslim heritage atlas: documented people, places and events with uncertainty.
3. Multilingual archival discovery and source registry.
4. Comparative West African Arabic/Ajami research resources.
5. Open metadata/API, educational exhibits and reviewable agent workflows.

This is a research repository, not a completed atlas or a verified set of new historical discoveries. Publicly digitized does not necessarily mean openly licensed. AI model outputs are hypotheses until reviewed.

## Quickstart

```sh
git clone https://github.com/ummahbuild/history-islam-americas.git
cd history-islam-americas
python3 scripts/validate.py
python3 scripts/find_sources.py --country PA
```

Python 3.10+; standard library only. These tools operate on local metadata and do not download historical images.

## Cite this project

Use the stable record ID, original institution/item identifier, URL, and the relevant page or folio. Cite original archives and scholarship first; repository statements are derivative. See [CITATION.cff](CITATION.cff).

## License

Original project code and documentation: MIT (see [LICENSE](LICENSE)). Third-party archives, scans, scholarship, translations and data are **not** relicensed; their own permissions apply. See [rights policy](docs/EVIDENCE_AND_RIGHTS.md). Contributions must respect descendant communities and archival custodians.
