---
name: brand-deep-research
description: Investigate brands in depth for business benchmarking, product and market decisions, or source-backed articles. Covers corporate finances, product construction, prices, distribution, marketing and customer evidence, with comparisons and optional local retail-placement research. Use for complete brand research or multi-brand teardowns rather than a single factual lookup or inbound client qualification.
---

# Brand Deep Research

Produce an understandable, dated account of how a brand works and what the user can reasonably learn from it. A missing private figure is a research result, not a blank to fill with an estimate.

## Choose the purpose

Infer the mode from the requested outcome; ask only when the distinction materially changes the work and cannot be inferred.

- **Business mode:** launching, sourcing, investing, pricing, competing or distributing. Read [business-research.md](references/business-research.md).
- **Editorial mode:** researching for an article, case study or public analysis. Read [editorial-research.md](references/editorial-research.md). Research does not authorize publication.
- **Combined mode:** share verified research, then separate business decisions from publication-ready claims. Read both mode references.
- **Local placement:** when requested, add [venue-placement.md](references/venue-placement.md). This is a separate study, not proof of demand or a secured partner.

For every mode read [evidence-and-output.md](references/evidence-and-output.md). Use [master-prompt.md](references/master-prompt.md) as the reusable prompt or a new run's brief.

## Establish identity and context

Resolve spelling, brand versus legal company, parent/sub-brand, licensee and retailer. Use registry spelling and company number as the canonical legal identity; reject mismatched search results and preserve OCR discrepancies. Check reorganizations and acquisitions. Read user/project state before proposing changes to an existing business. Do not carry a particular project's price, audience or materials into an unrelated study.

Record the decision, geography, as-of date, brands, comparable product families and requested dimensions. Describe a brand without a relevant product accurately rather than forcing it into the category.

## Schedule the research team

For a complete deep-research assignment, allocate **two independent agents per brand**, adding a third when customer/distribution work merits a separate owner:

1. Corporate identity, financial filings, funding, ownership and growth.
2. Product construction, supply chain, assortment, commerce policies and customer/marketing evidence.
3. Optional independent customer, social, distribution and contradiction review.

A researcher may cover several brands. Peer verification can be the second pass, but must reopen important sources and resolve disagreements, not merely summarize the first dossier. Record ownership of each pass. Assign disjoint files and preserve others' edits. Schedule waves within actual concurrency limits. If only one agent is available, disclose it and perform separate passes without pretending they were independent agents.

Use public evidence and authorized read-only connected sources. Prefer product/policy pages, registries, accounts and investor announcements, then reporting and customer material. Inspect actual social posts/video or state whether only indexed text was available. Do not infer video content from its title.

## Separate fact, interpretation and decision

- Identify entity, period, currency, units and group/company scope for financial figures. Reconcile exceptional credits, changed periods and restated comparatives.
- State a financing amount's basis: total round, primary capital, secondary consideration, investor look-through investment, security carrying value or debt commitment. These amounts are not interchangeable with a whole-company valuation.
- Do not infer exact competitor unit costs, profits, valuations, factories or sales from retail price, followers or sold-out notices. Keep user-business models in a separate assumptions section.
- Record storefront, edition, sale versus regular price and included versus optional extras. Distinguish pages from leaves; preserve contradictory seller wording until resolved.
- Keep brand shipping separate from stockist policies. A worldwide claim is not a verified India checkout.
- Sample reviews transparently. Allegations are not verified defect rates. Missing public X/Instagram results do not mean nobody discusses the brand.
- Separate thread publication, individual comment and research capture dates. A relative age does not establish an exact calendar date.

## Deliver and check

Provide category-specific comparison tables, individual dossiers, a finance table, exact product matrix, shipping/returns, sampled reviews/social evidence and a coverage/gap register. Use prose for interpretation. For a large study, create navigable HTML plus portable sources.

Business recommendations must fit the user's actual product, buyer and economics. Editorial output needs an angle, claim pack and counter-evidence; apply relevant platform-writing skills before platform-specific drafts. Research does not imply outreach, buying, paid data, posting or account changes.

Run [scripts/check_research.py](scripts/check_research.py) on the evidence ledger. It checks traceability and numeric-field completeness, not source truth. Independently review decisive claims; inspect rendered output when a suitable renderer is available. Preserve limitations in the report and record deliverables/decisions in the authoritative project state, respecting read-only sources and filesystem permissions.
