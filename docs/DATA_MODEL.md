# Data model

UTF-8 JSON Lines; one record per line, stable lowercase kebab IDs (do not rename once published). Every source has: id, title, kind, country_codes (present-day countries of historical relevance, NOT repository location or asserted nationality), institution, archival_id (null if unknown), url, access_status, rights_note, evidence_note, review_status. Date/display date is optional; never substitute digitization date for creation date. Seed data is a pointer registry, not reviewed artifact text.

Access states: digitized_item (individual scan/image or facsimile identified), digitized_collection (institution reports digitization, exact item review pending), catalogue (catalogue record/description only), scholarly_lead (original not independently located), contextual_site (published heritage record), method_resource (research/technology guide). Use country_codes [] for global methods. Review: seed, catalogued, examined, reviewed; only a human reviewer can set reviewed, with reviewer record and rationale. Existing records are seed or catalogued.

Connections use connection ID, from_region, to_region, person_or_context, status (documented_origin, reported_origin, contextual, unresolved), source_ids, limitation. These are not routes, nationality or religion classifications, and are not GIS-ready itineraries. Keep uncertain routes explicitly uncertain. Claims in data/claims.jsonl must include a distinct ID, statement, claim_type, evidence list of source_id plus locator, counterevidence, review_status and uncertainty. An empty claims file is intentional pending actual page review. See schemas/ and validator.

Example citation: `US-LOC-OMAR-AUTOBIOGRAPHY` is not a page citation; cite actual ID `us-loc-omar-autobiography`, LOC 2018371864, link, image/folio, and edition or review if used. No invented locators. Export TEI/ALTO/IIIF annotations later, preserving rights and record identity.

Current seed validator intentionally disallows promotion of source records to reviewed until a maintainer adds review-provenance fields and a migration. Claim review requires a named reviewer and rationale. A passing validator is not proof of a source or permission.
