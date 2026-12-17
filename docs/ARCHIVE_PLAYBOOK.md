# Primary-source discovery playbook

Updated 2026-12-18. Begin with a bounded question and date range. Treat historical labels used in searches as archival vocabulary, not modern identities. Do not classify a person's religion or ethnicity by name, language, origin, dress, occupation or physical features alone.

| Evidence class | Where to look | Data to record | Limitations |
|---|---|---|---|
| Manuscripts, letters, Qur'anic fragments, devotional books | LOC, Yale Beinecke, Notre Dame, Davidson, Royal Society, APEB, IHGB, Le Havre, Porto, Trinity Dublin, Angus Library | Custodian, shelfmark, author/owner, witness date, folios, language/script, digital manifest, rights | Do not collapse physical object, copy, historical translation and digital image. |
| West African scholarly texts | BU Ajami, BL EAP, HMML, OMAR Freiburg, family manuscript libraries, local scholars | Work and witness dates, language, place, owners, teachers, lineage as stated | Comparative context only unless direct person/text links independently documented. |
| Forced migration and labor | SlaveVoyages, NARA, UK T 71, Dutch Nationaal Archief, Enslaved.org, national archives | Voyage/register IDs, names/aliases as recorded, page, date, status, maker, conflicts | Colonial labels and occupations do not determine religion; incomplete registers. |
| Parish/notarial and court records | Slave Societies Digital Archive, PARES, APEB REMA, AGN Colombia/Peru/Mexico, municipal repositories | Fond, series, record, case, folio, date, testimony versus confiscated object | Adversarial or coercive testimony; baptism not automatic religious identity. |
| Newspapers and periodicals | Chronicling America, Hemeroteca Digital Brasileira, Gallica, dLOC, Muslim Standard, Islamic Horizons | Issue title, date, page, column, author, original scan link | OCR errors, pseudonyms, stereotypes; later retrospective reporting not contemporary evidence. |
| Historic diplomacy and legal texts | LOC Jefferson papers, National Archives, Founders Online, state archives, Yale Avalon, State Department Historian | Language/edition, signatory, status, date, version, page | Separate original from translation or later recollection; legal rights not equal practice. |
| Portraits and material artifacts | Smithsonian, museum collection catalogues, LOC prints/photos, state museums, archaeological reports | Accession, artist/maker, object date, published context, custody and rights | Portraits do not prove faith; avoid unsupported symbolic readings. |
| Community and institutional records | Schomburg, America's Islamic Heritage Museum, ASU CME, municipal archives, mosque/community historical collections | Consent, institutional minutes/periodical title, finding aid, item reference | Protect privacy and permissions; separate later communities from enslaved-era testimony. |

## 1. Search vocabulary and cross-language discovery

- Arabic: مخطوطات، مسلمون في الأمريكتين، عمر بن سعيد، عبد الرحمن إبراهيم، بلاد فوتا، مخطوطات غرب أفريقيا، عجمي.
- Portuguese: manuscritos árabes; malês; alufá; mandingas; escravizados; revolta dos malês; autos criminais; cartas de alforria.
- Spanish: manuscritos árabes; musulmanes; mahometanos (historical); moriscos; negros y esclavos; manumisión; protocolos notariales.
- French: manuscrits arabes; ajami; peul; Fouta-Djalon; Fouta-Toro; esclavage; marronnage; registre.
- Dutch: slavenregisters; manumissie; vrijverklaarde slaafgemaakten; emancipatie; mohammedaan (historical).
- English variants: Fullah, Foulah, Fulbe, Fulɓe, Fulani, Fula; Job ben Solomon, Ayuba Diallo; Omar ibn Said, Omar ben Saeed, Moreau; Abd al-Rahman, Ibrahima, Abduhl Rahhahman; Mandingo; historical terms for Muslim.
- Fula language varieties: Pular, Pulaar, Fulfulde; search script and dialect independently with specialist validation.

## 2. Narrow archive search

Start with [country dossiers](countries/README.md). Search the institution catalogue and cited scholarship, using shelfmarks and name variants. Follow scholarship footnotes to archival objects. Inspect the archive record rather than only a search result. Resolve old identifiers against current catalogue; note access failures.

Example: Bahia manuscripts can be held outside Brazil. Search Le Havre Ms 556, Porto Ms 1223, APEB REMA, IHGB lata 987 pasta 5; compare related catalogue and scholarship without assuming same manuscript. For Dublin TCD MS 2683, request item confirmation and images from custodian; reported Northwestern Hiskett copy is a distinct representation.

## 3. Record and validate

Make a `data/sources.jsonl` entry even when all that is available is a catalogue or scholarly lead. Never guess a manuscript ID. Cite exact locator and evidence status. Keep written date, date copied, collection date, date digitized separate in notes until schema extended. Use [search log](SEARCH_LOG.md). If an institution offers IIIF, use the documented manifest links and cite canvas/folio number; respect rules on download, machine processing and republication.

## 4. Human expertise and model review

For important texts, seek independent language/domain readers via [expert directory](EXPERTS.md); expertise listing is not consent to review. Preserve literal reading, normalization, optional translation and unresolved alternatives. Record AI model and version if used and validate outputs against original scans. No speculative model reconstruction should become a factual assertion.

## 5. Archaeology and material culture

Work from public academic reports, museum accession records, archaeological inventories and community-approved records, not new unlicensed excavation. Communities and qualified archaeologists determine whether access, sampling, reproduction or publication are appropriate. Keep vulnerable grave/sites and private identities nonpublic; no collecting, unauthorized fieldwork, or disturbance. Provenance and ethical handling are as important as text content.

## 6. Outputs

A successful contribution may be a primary source, a documented negative search, a corrected attribution, a translation review, an updated access status or a permission note. Update country dossier and cite original object. Use validation scripts before creating a pull request.
