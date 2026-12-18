# Evidence and output contract

## Evidence states

Use `verified` for directly checked primary records with scope intact; `seller_claim` for product/marketing statements; `reported` for attributed reporting; `customer_report` for reviews; `derived` for arithmetic; `proposed` for user-business plans; `unknown` for gaps. Historical observations retain their dates and evidence state rather than becoming current verification.

Describe access limits separately: `not_disclosed`, `not_found_in_sample`, `blocked_or_login`, `conflicting_sources`, `not_applicable`, `not_tested`. An unavailable fact is not false. Indexed social snippets are not authenticated full-feed inspections.

Use primary sources for decisive corporate/product/policy claims. Open pages/documents where possible; snippets are lower-confidence discovery evidence. If a registry PDF cannot be opened, retain its stable filing link and identify what indexed/extracted text was accessible. Inspect key tables visually if extraction/layout is ambiguous and a supported viewer is available.

Respect quotation and source-derivation limits across the whole deliverable. Do not dump full articles, captions, reviews or product pages. Save short findings and URLs. Prefer stable filing/product/policy links over expiring signed downloads.

## Comparative views

Create focused tables rather than a single unreadable 40-column grid:

1. Identity, history, ownership and category relevance.
2. Product specifications, materials/process, price and included/optional extras.
3. Finance/balance sheet, financing/valuation disclosure, exact scope and one-offs.
4. Destinations/India, delivery times, carrier, fees, returns and customization exclusions.
5. Website proposition and observable purchase journey.
6. Growth, marketing, official social links and dated examples.
7. Sampled Reddit/X/Instagram/video/independent review findings and inaccessible channels.
8. Business implications or editorial claim pack according to mode.
9. Source register, gaps and independent team verification.

Keep native currencies and markets. For requested conversion, use a dated exchange-rate source; a currency conversion is not an import-delivered price.

## Ledger schema

Use JSON when machine-checkable traceability helps; retain readable dossiers too.

```json
{
  "as_of": "2026-12-03",
  "mode": "business",
  "brands": ["Example Brand"],
  "sources": [
    {"id":"S01","url":"https://example.com/product","title":"Product","accessed":"2026-12-03","evidence_type":"official_product"}
  ],
  "claims": [
    {"id":"C01","brand":"Example Brand","topic":"products","statement":"Seller lists 144 writable pages.","status":"seller_claim","source_ids":["S01"],"observed_at":"2026-12-03"},
    {"id":"C02","brand":"Example Brand","topic":"financials","statement":"Unit manufacturing cost was not disclosed in reviewed sources.","status":"unknown","source_ids":[],"observed_at":"2026-12-03","limitation":"not_disclosed"}
  ],
  "coverage": [
    {"brand":"Example Brand","topic":"products","status":"covered","claim_ids":["C01"]},
    {"brand":"Example Brand","topic":"financials","status":"limited","claim_ids":["C02"],"limitation":"Private unit cost not disclosed"}
  ]
}
```

Numeric financial claims also need `value`, `unit`, `period`, `entity`, `scope` (for example, `consolidated_group`, `company_only`, `brand_segment`, `transaction`). Derived claims need `method`. Proposed numeric amounts need `assumptions`. Prices need currency, storefront and date in the claim or product row.

Corporate identity should preserve `legal_name` and `company_number` where available. Financing claims should preserve `basis` (round size, investor look-through amount, debt commitment, transaction price or security value). Review records should distinguish `published_at`, `comment_date` and `observed_at` where obtainable, retaining an explicit unknown when a relative timestamp cannot be resolved. Track quotation and paraphrase budgets by source URL across the dossier, peer report and synthesis together.

Run `python scripts/check_research.py evidence-ledger.json`. Fix missing references/labels. The checker cannot detect a misread account or prove a source trustworthy; independent review is still required.

## Closure

State actual coverage, material unknowns and next evidence. Do not call a finite sample “all reviews” or imply access to private management accounts. When creating a reusable skill, distinguish a portable folder from a successfully installed discoverable skill. Keep individual brand facts out of reusable instructions unless a general workflow lesson changes future research decisions.
