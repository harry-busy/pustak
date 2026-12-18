# Pilot economics and dispatch test

25 November 2026 · Cobalt notebook, first product run · Internal decision model, not a vendor quotation.

**Start with a 100-unit validation lot after three usable dummies and a shipment test.** In this scenario it takes about **₹53,300** of pre-revenue cash to secure the stock, absorb setup and reserve the first wave of dispatches, before tax and optional campaign spend. At an illustrative ₹900 net-of-tax product price, the 100-unit order supports direct prepaid selling but misses the example retail margin target. That narrows the decision: negotiate lower production or channel costs, or prove a higher price before committing to the retail rollout. The sequential gate avoids buying 250 or 500 books solely for a lower unit quote.

## 1. Unit economics from the BOM

Build basis: 165 × 220 mm trimmed writing block, 144 writable pages of about 120 gsm coloured paper, two endpapers separate, folded section-sewn rigid case, genuine capped Sakura White 08, lightweight presentation carton or sleeve, paper pen cradle and printed card. **The three columns are sellable sets,** and the BOM reaches Bengaluru ready for retail handoff. The listed handling allowance includes routine rework/defect overhead. The paper row separately includes planned cutting consumption. Get a quote stated per sellable unit and check where spoiled stock is already included. The courier outer mailer, platform fees, outbound shipping and marketing belong below the BOM. [Technical production and grain](16-fibre-to-notebook.md) · [Pack design and sourcing](07-production-and-packaging.md)

| Cost per sellable set, ₹ before taxes | 100 | 250 | 500 | Replace the assumption with |
|---|---:|---:|---:|---|
| Cobalt writing stock including normal grain-correct cutting consumption | 105 | 96 | 88 | Assumed 0.40 kg per set and example paper prices ₹262.50/₹240/₹220 per kg. Use the supplier’s per-sheet price and approved yield. |
| Cut, fold and gather | 34 | 27 | 22 | Converter labour/sample quote. |
| Sew, line spine, case in and press | 45 | 40 | 34 | Quote exact work and adhesives/threads. |
| Rigid board and spine piece | 28 | 24 | 22 | Board specification and weight measured. |
| Cover wrap and basic finish | 24 | 20 | 17 | Actual paper wrap or bookcloth. Premium foil and customer personalization separate. |
| Endpapers | 12 | 10 | 9 | Separate stock and backing for approved colour. |
| Genuine Sakura Gelly Roll White 08 | 65 | 58 | 53 | Illustrative wholesale inputs. Get the price for genuine capped 08 and case quantities from the India distributor. The previously observed single retail pen was ₹75, not a quote for this job. [Hobbycraft reference](https://www.hobbycraft.co.in/products/sakura-gellyroll-white-pen/582659000100271890) |
| Printed light retail carton/sleeve | 25 | 19 | 15 | Quote with actual packing dimensions, print and MOQ. |
| Paper pen cradle | 9 | 7 | 6 | Quote fold/retention die and sample. |
| Product insert card | 4 | 3 | 3 | Print sheet yield and ink/stock. |
| Pack-out and labelling labour | 9 | 7 | 6 | Packed labour, consumables and operator capacity. |
| QC and conversion rework allowance | 12 | 9 | 8 | Use contracted replacement terms and a recorded pilot loss rate. |
| Inbound transport and handling allocated to each set | 14 | 11 | 8 | Actual transport from merchant, binder and packager to shop/stock point. |
| **Product COGS per unit** | **386** | **331** | **291** | Product, pen and retail pack only. |
| **Variable production obligation** | **38,600** | **82,750** | **145,500** | Multiply accepted-units quote by quantity. |

Paper sensitivity: 144 pages retain about 314 g at 120 gsm. If the grain-constrained cut plan increases purchased stock from 0.40 to 0.504 kg per set at ₹240/kg, the paper adds roughly **₹25/set**, before changes in minimum ream purchase or colour rejections. If the mill cannot reliably repeat the selected blue, make the price visible on the physical prototype before staging bulk orders. [Cut-plan comparison](16-fibre-to-notebook.md)

## 2. Cash before sales and launch inventory

The fixed pool assumes ₹8,000 for samples/stock/proofs and setup/die charges of ₹3,200, ₹4,200 or ₹5,000 by lot size. Sample spend is tentative and shown once. Assume 50% of variable production is paid at order, half at acceptance. No supplier agreed to these terms. The prepaid reserve assumes the first 25% of stock is dispatched, rounding up on 250, at ₹140 cash/order to cover outward shipment and simple exceptions. This is a cash envelope, not a BOM charge or a real carrier rate. Do not add the same dispatch cost again when computing aggregate model profitability.

| Cash, ₹ | 100 | 250 | 500 |
|---|---:|---:|---:|
| Fixed samples and setup | 11,200 | 12,200 | 13,000 |
| Fixed cost per unit at full sell-through | 112 | 48.80 | 26 |
| Before production if 50% advance plus all fixed paid | 30,500 | 53,575 | 85,750 |
| Cumulative cash upon inventory acceptance | 49,800 | 94,950 | 158,500 |
| First dispatch reserve: 25 / 63 / 125 orders | 3,500 | 8,820 | 17,500 |
| **Pre-revenue capital envelope** | **53,300** | **103,770** | **176,000** |

Add actual invoiced tax cash, spare stock or sample buys requested by the supplier beyond the figures above, storage, marketing, gateway reserves and a refund buffer. No GST classification, rate, credit entitlement, marketplace tax treatment or remittance assumption is embedded. A quote that uses a per-ream MOQ and gives back leftover owned sheets increases initial cash even when unused paper remains inventory. Use written supplier terms to determine the timing, the cash owner and what can be recovered.

For a regular COD volume, track cash held after delivery explicitly. At an illustrative five attempted shipments per day × 80% delivery × ₹900 collected × seven days to settlement, about **₹25,200 gross collections** would sit in the settlement window at steady state. Model actual day definition, cash collected from buyer inclusive of any applicable charge, days from delivery versus dispatch, remittance deductions, wallet top-ups and inventory tied up during transit and RTO. The small 100-unit pilot may end before such a steady state exists.

## 3. Price and channel contribution

Let **P** be the ex-tax realised product price before channel fees, **C** product COGS, **F** forward shipping, **M** mailer outside the retail pack, **g** payment-fee fraction and **s** retailer share. Example inputs only: `P = ₹900 or ₹1,050`, `F = ₹85`, `M = ₹20`, `g = 2% of P`, `s = 35% of P` and `K = ₹10` retail local handling/allocation. P is not a sticker MRP or a calculation of the previously proposed ₹999/₹1,199 consumer tests. Sales tax, acquisition, fixed setup, discount leakage and post-delivery refunds are outside the following base case.

- **Prepaid DTC contribution:** `P − C − F − M − gP`. Percentage divides by P; break-even against setup is `ceil(fixed setup / contribution)` and assumes the margin does not change with volume.
- **Retail contribution:** `(1−s)P − C − K`. Percentage divides by what the brand keeps, `(1−s)P`. Agreement should define stock/payment ownership, returns, demo damage, cash cycle, tax basis and what constitutes a sale. For a café commission, swap in its own s and K.

| Contribution before acquisition and fixed cost, ₹ per sale | 100-unit cost | 250-unit cost | 500-unit cost |
|---|---:|---:|---:|
| Prepaid DTC at ₹900 | 391 | 446 | 486 |
| Prepaid margin at ₹900 | 43.4% | 49.6% | 54.0% |
| Prepaid DTC at ₹1,050 | 538 | 593 | 633 |
| Retail at ₹900 and 35% share | 189 | 244 | 284 |
| Retail brand margin at ₹900 | 32.3% | 41.7% | 48.5% |
| Retail at ₹1,050 and 35% share | 286.50 | 341.50 | 381.50 |
| Retail brand margin at ₹1,050 | 42.0% | 50.0% | 55.9% |
| Prepaid ₹900 sales to cover modeled fixed pool | 29 | 28 | 27 |

If the target is **35% contribution before fixed costs**, the ₹900 retail example allows **₹370.25 COGS** after ₹10 local handling. The 100-unit model is ₹15.75 above this ceiling. At the same price, the ceiling on incremental direct acquisition cost and refunds combined before dipping below 35% is **₹76 / ₹131 / ₹171** per completed order across the three lots, assuming the same forwarding, fee and packing costs. This is a spend limit under the assumptions, not a marketing cost forecast. A target chosen after fixed amortisation would give a tighter limit. Check competing bundles and any channel-specific returns before price locking. [India market price context](10-demand-and-pilot.md)

### COD and return-to-origin sensitivity

Calculate per **dispatch attempt**, including undelivered parcels. Let `r` be undelivered return-to-origin (RTO) share, `D` the COD fee charged upon successful delivery, `R` the return freight, `Q` inspection/repacking on each RTO and `d` the fraction of returns written off. For illustration use P ₹900, `D=₹35`, `F+M=₹105`, `R=₹75`, `Q=₹15`, `d=25%`. Settlement fees in actual plans can be charged differently. Scrap losses are costed at COGS and resalable returns re-enter inventory.

`COD contribution per attempt = (1−r)(P−C−D) − (F+M) − r(R+Q+dC)`

| Undelivered RTO assumption | Expected realised sales per attempt | CM at 100 cost | CM at 250 cost | CM at 500 cost |
|---|---:|---:|---:|---:|
| 10% | ₹810 | ₹307.45 | ₹358.33 | ₹395.33 |
| 20% | ₹720 | ₹240.90 | ₹287.65 | ₹321.65 |
| 30% | ₹630 | ₹174.35 | ₹216.98 | ₹247.98 |

Delivered-then-refunded orders need a **separate** term. For each such order, subtract the actual refunded amount, reverse shipping, support, reship or write-off minus any actual resalable inventory recovered at cost and fee reversal. Keep it distinct from undelivered RTO. For ongoing measurement track confirmed orders, dispatch attempt, delivered, RTO, RTO written off, refunded after delivery and paid/settled status in separate fields. Never treat a deliberate recipient refusal as objective RTO demand evidence.

## 4. Parcel dimensions and lane test

**Pilot geometry:** measure the maximum outside dimensions at the longest bulge, after closure and applied label. Weigh on a reliable scale and retain a scale photograph. The sample 120 gsm book alone retains roughly 314 g of writing paper. Illustrative two boards at 170 × 225 mm and 2.0–2.5 mm at assumed 650–800 kg/m³ would add roughly 99–153 g before endpapers, wraps, adhesives, the pen, card, cradle and shipping box. A lightweight presentation leaves the total close to or over **0.50 kg**. Do not engineer the hinge or corner protection away to chase a rate slab. Replace the assumed ranges with five weighed packs from the sampled carton batch.

| Dispatch profile | Example external packed cm | Volumetric kg at D=5,000 | At D=4,000 | Why test it |
|---|---|---:|---:|---|
| S — One set, sleeve/cradle, fitted E-flute mailer | 24 × 20 × 3.6 | 0.346 | 0.432 | Expect actual weight near 0.50 kg or higher. Best candidate to test for the lower slab. |
| R — One set, rigid gift case plus protection | 25 × 22 × 5.5 | 0.605 | 0.756 | The bulk alone can exceed a 0.50 kg slab under these example divisors. |
| D — Two sets, one transit pack | 25 × 22 × 7.5 | 0.825 | 1.031 | Challenge both the 1.00 kg edge and corner compression. |

The illustrative divisor **D** is a parameter, not any verified carrier divisor. For a chosen service, compare actual and that service's dimensional charging policy, and record the rounded billed weight and applicable minimum slab. A quote may use a base slab with separate increments or account-specific category, measurement or fuel charges. Capture the actual plan, pickup PIN, service and slab at quote time. The live tariff/comparison belongs in the separate shipping workstream. The press can define pickup at the actual warehouse. The matrix below assumes a **Rajajinagar 560010** origin for comparing lanes. Confirm the pack-out pickup post code and the recipient's exact address before connecting any live system. [Modern Process published address](https://mpppl.co.in/?page_id=17) · [India Post locator](https://www.indiapost.gov.in/locate-postoffice) · [Government PIN directory](https://data.gov.in/resource/all-india-pincode-directory-till-last-month)

| Lane | Destination PIN and test locality | Why it matters |
|---|---|---|
| L01 | **560001** Central Bengaluru / GPO | Intracity office or concierge lane. |
| L02 | **560034** Koramangala | One candidate shop-area lane and local prepaid comparison. |
| L03 | **560038** Indiranagar | Local residential/café pilot area. |
| L04 | **560066** Whitefield | Business park/apartment handoff, compare address completeness. |
| L05 | **560103** Bellandur | East technology corridor and complex gate handling. |
| L06 | **562106** Anekal | Bengaluru edge, useful for checking plan and route boundaries. |
| L07 | **570001** Mysuru central | In-state comparison outside Bengaluru. |
| L08 | **600001** Chennai central | Adjacent major metro. |
| L09 | **500081** Madhapur, Hyderabad | South metro mixed business/residential lane. |
| L10 | **400001** Fort/GPO, Mumbai | West metro with handoff and longer network. [Mumbai GPO](https://mumbaicity.gov.in/en/public-utility/general-post-office/) |
| L11 | **110001** New Delhi central | North metro distance. |
| L12 | **700001** Kolkata central | East metro comparator. |
| L13 | **781001** Guwahati central | Northeast comparator, subject to exact carrier and partner address eligibility. |

### Testing order and log

1. **Bench:** close three of each profile and independently record maximum dimensions, true weights, printable label size and exact PKG design. Shake in multiple orientations, check wrapped corners, and perform a controlled handling and compression comparison on sacrificial packages. Request a defined package test at the Indian Institute of Packaging if rigid package performance is uncertain. This is an internal screen, not certification. [IIP Bengaluru facilities](https://www.iipbengaluru.com/testing-facilities)
2. **Quote grid before shipping:** compare S/R/D across the 13 exact PINs using the same origin/date and actual packed measurements. Mark serviceability, quoted vs expected rounded slab, forward, RTO, COD fee/remittance, declared-value terms, pickup charge and insurance/claims exclusions. Save account quotation screenshots or exports and record the viewing timestamp. Compare billed weight later with the same item dimensions and service.
3. **Minimum live pilot, only when recipients are arranged:** send paired S/R local shipments to Koramangala and Whitefield (4 packages), plus one S to Mysuru and one S to Chennai (6 total). Add one S long-distance east/north and one D if the gift bundle is planned. Volunteer recipients consent and record front, side and corners before opening, transit time, courier communications, cap, board, ink, cradle, and user experience. Spread test mailers across at least two pickup batches. Run a genuine COD trial only with a willing recipient and separate payment reconciliation. Sufficient for a fit check, never an estimate of carrier performance.
4. **Record one row per quote and per sent package** in the [dispatch log template](pilot-dispatch-test.csv). Start with S-profile quotes across all 13 PINs. Duplicate those rows for R/D and each service to build the full quote grid. Keep private tracking IDs out of any copy intended to be shared. Give the customer a reachable contact and state the promised date under which the order was placed.

## 5. Incoming and outgoing acceptance checks

Use a small-run internal quality gate alongside the written supplier order. **ISO 2859-1:2026** is the current reference for formal attributes-based AQL schemes. If a buyer or factory requires formal AQL, write the edition, defect classes, inspection level, normal/tightened status, AQL by class, lot identification, sample size and accept/reject numbers using its tables. The internal plan below is intentionally transparent and does not claim ISO conformity. Zero seen defects in a sample does not prove zero population defects. [ISO 2859-1:2026](https://www.iso.org/standard/85464.html)

| Severity | Defects to code | Pilot treatment |
|---|---|---|
| Critical | Exposed sharp fastener, obvious contaminant, leaking pen transferable to hands or product, missing required item identification or wrong customer/destination label before dispatch. | Screen every set for visible hazards/identity/contents. Any critical finding: stop lot release, isolate affected stock and use supplier corrective action. Remove and recheck even repaired units. |
| Major | Wrong paper/shade, through-colour missing, material/writing block dimension deviation beyond sign-off, incorrect page count, binding joint looseness, sheet skipping or detachment, wrong/missing Sakura model, case scuff highly visible from front, non-functioning pen, pinched cap/courier movement damage. | Random across stock, cartons and start/middle/end binding timestamps. Hold lot on any major in sample and 100% screen or rework the affected attribute before fresh reinspect. Verify correct original pen model without opening sellable sealed pen packaging. Write-test representative QA pens. |
| Minor | Small interior crease, slight low-visibility wrap mark or slight logo offset inside agreed safe tolerance. | Separate appearance tolerance per signed master, investigate repeat patterns. An internal example accepts no more than one minor observed in a 20-book sample or two in a 32/50-book sample before pause and review. |

Proposed internal dimensional/binding sample sizes are 20 of 100, 32 of 250 and 50 of 500. These are chosen for pilot effort and are not formal AQL sampling parameters. Screen all 100-unit lot contents, wrap and customer label even if only 20 undergo additional paper/binding measurements. For each lot retain acceptance photos, exact sampled IDs/carton indices, condition, repeat defects and hold/release decision, and log any rework cost back to the case.

## 6. Customer complaint cues and advance rules

Build the first response process around the problems a customer can actually demonstrate: **crushed corner or crease**, **moving/leaking/dead pen**, **shade or paper different from photos**, **glossy rub/ghosting**, **marked delivered but missing**, **no tracking update**, and **COD amount or refund mismatch**. Public stationery customers give anecdotal examples of notebooks arriving bent and some Bengaluru customers report a delivery status without receipt. These are prompts for control design, not frequency or a judgement on any specific carrier. [Notebook damage anecdote](https://www.reddit.com/r/hobonichi/comments/1nty51v) · [Bengaluru delivery-status anecdote](https://www.reddit.com/r/BangaloreMarketplace/comments/1w9o2w0/need_help_with_delhivery_saying_product_delivered/) · [Public comparator reviews](https://uk.trustpilot.com/review/notedfy.com)

- **Damage or pen failure:** ask for order ID and a quick photo of the affected notebook/pen and box when available. A photograph is diagnostic, never use a mandatory unboxing video as the default barrier to help. Classify as transit, assembly or product. Offer the appropriate replacement or refund under the approved customer terms. Preserve any retained unit with the same lot before diagnosing a material problem.
- **Missing/delayed:** check scan history, open the courier dispute when appropriate, and keep the brand as the contact until resolved. Never publish recipient address, phone or AWB in a screenshot. Verify settlement/refund in the order system and tell the buyer what will happen next.
- **Gate to 100:** approved mill-labelled swatch, real 08 writing test, retained sewn dummy, a measured S package, clean bench checks, and written terms consistent with at least one channel contribution target. Resolve any critical defect or unresolved brand/product eligibility before packing.
- **Gate to 250:** confirm no recurring hinge/pen/parcel failure after the first live lanes, reconcile bills and parcels, and use cash actually collected. Suggested planning threshold: at least 60% sell-through of the previous lot in 30 days or firm committed partner orders that cover the incremental production. That threshold is a decision rule, not a demand prediction.
- **Gate to 500:** require a repeatable paper lot and packing spec, a confirmed base-slab plan with real scans and invoices, documented post-delivery and RTO costs, production yields and retail reorder signals under the same price. If the contribution hinges on a lower slab never achieved in the paid invoice, rerun the model with actual charges before scaling.
