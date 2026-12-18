import html
import re
from pathlib import Path

from markdown_it import MarkdownIt


folder = Path(__file__).resolve().parent
renderer = MarkdownIt("commonmark").enable(["table", "strikethrough"])
chapters = [
    ("overview", "Launch brief", "README.md"),
    ("sona", "Sona Papers request", "04-rfq-sona-papers.md"),
    ("modern", "Modern Process request", "05-rfq-modern-process.md"),
    ("competitors", "Competitor audit", "06-competitor-operations.md"),
    ("production", "Production and packaging", "07-production-and-packaging.md"),
    ("retail", "Retail and cafés", "08-bengaluru-retail-and-cafes.md"),
    ("community", "Communities and hackathons", "09-community-and-hackathon-partners.md"),
    ("demand", "Demand and pilot", "10-demand-and-pilot.md"),
    ("companies", "Corporate partners", "11-corporate-and-gifting-partners.md"),
    ("regions", "Regional evidence", "12-region-evidence.md"),
    ("more-products", "More product benchmarks", "13-additional-product-benchmarks.md"),
    ("more-suppliers", "More supply leads", "14-additional-supply-leads.md"),
    ("more-wholesale", "More wholesale leads", "15-additional-wholesale-leads.md"),
    ("fibre", "Fibre to finished notebook", "16-fibre-to-notebook.md"),
    ("packaging", "Bengaluru packaging and labels", "17-bengaluru-packaging-and-labels.md"),
    ("trees", "Bengaluru tree programme", "18-bengaluru-tree-program.md"),
    ("couriers", "India delivery partners", "19-india-courier-onboarding.md"),
    ("operations", "Operating playbook", "20-operating-playbook.md"),
    ("evidence", "Public evidence", "21-public-evidence-register.md"),
    ("economics", "Pilot economics and dispatch", "22-pilot-economics-and-dispatch-test.md"),
    ("reference", "Original reference audit", "00-reference-brand-audit.md"),
    ("previous-market", "Earlier India audit", "02-india-competitors-and-demand.md"),
    ("previous-suppliers", "Earlier Bengaluru research", "03-bengaluru-sourcing-and-rfq.md"),
]

primary_navigation = [
    ("overview", "Brief"),
    ("sona", "Quotes"),
    ("competitors", "Competition"),
    ("fibre", "Manufacture"),
    ("packaging", "Packaging"),
    ("trees", "Trees"),
    ("couriers", "Delivery"),
    ("operations", "Operations"),
    ("retail", "Retail & cafés"),
    ("community", "Partners"),
    ("demand", "Demand"),
    ("reference", "Archive"),
]
navigation = [f'<a href="#{anchor}">{html.escape(label)}</a>' for anchor, label in primary_navigation]
sections = []
for anchor, label, filename in chapters:
    source = folder / filename
    if not source.is_file():
        raise FileNotFoundError(source)
    contents = renderer.render(source.read_text(encoding="utf-8-sig"))
    if anchor != "overview":
        contents = contents.replace("<h1>", "<h2>", 1).replace("</h1>", "</h2>", 1)
    for destination, _, chapter_file in chapters:
        contents = contents.replace(f'href="{chapter_file}"', f'href="#{destination}"')
    contents = re.sub(r"(<table>.*?</table>)", r'<div class="table" tabindex="0">\1</div>', contents, flags=re.S)
    sections.append(f'<section id="{anchor}">{contents}</section>')

style = """
* { box-sizing: border-box; }
:root { --ink:#151e2d; --muted:#516278; --blue:#204eb8; --line:#dce4ef; }
html { scroll-behavior:smooth; }
body { margin:0; color:var(--ink); background:#f4f6fa; font:16px/1.65 system-ui,sans-serif; }
header { background:#fbfcff; border-bottom:1px solid var(--line); }
nav { display:flex; gap:.95rem; flex-wrap:wrap; max-width:1250px; margin:auto; padding:.85rem 1.15rem; }
nav a { color:var(--muted); font-size:.85rem; }
main { width:min(1250px,100%); margin:auto; padding:1.25rem; }
section { margin-bottom:1.25rem; padding:clamp(1.1rem,3vw,3rem); background:white; border:1px solid var(--line); border-radius:18px; }
section:first-child { background:linear-gradient(140deg,#edf3ff 0%,white 60%); }
h1,h2,h3 { line-height:1.16; letter-spacing:-.025em; text-wrap:balance; }
h1 { font-size:clamp(2.25rem,5vw,4.3rem); margin-top:0; max-width:18ch; }
h2 { font-size:clamp(1.35rem,2.5vw,2rem); margin-top:1.2em; }
h3 { font-size:1.15rem; }
section > h2:first-child { margin-top:0; }
a { color:var(--blue); text-underline-offset:3px; overflow-wrap:anywhere; }
a:focus-visible,.table:focus-visible { outline:2px solid var(--blue); outline-offset:3px; }
img { display:block; max-width:100%; height:auto; margin:1rem auto; border-radius:10px; border:1px solid var(--line); }
.table { width:100%; overflow:auto; margin:.9rem 0; }
table { width:100%; border-collapse:collapse; min-width:33rem; font-size:.92rem; }
th,td { vertical-align:top; text-align:left; border-bottom:1px solid var(--line); padding:.7rem .8rem; }
th { color:#152c56; background:#edf3fc; }
tr:nth-child(even) { background:#f8faff; }
code { overflow-wrap:anywhere; background:#edf3fc; padding:0 .16rem; }
blockquote { border-left:3px solid #6085dd; margin-left:0; padding-left:1rem; color:var(--muted); }
@media (prefers-reduced-motion:reduce) { html { scroll-behavior:auto; } }
@media print { body,section { background:white; } header { display:none; } section { border:0; padding:.25rem 0; } }
"""

document = f"""<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cobalt notebook launch research</title><style>{style}</style></head>
<body><header><nav aria-label="Research chapters">{' '.join(navigation)}</nav></header>
<main>{''.join(sections)}</main></body></html>"""
(folder / "index.html").write_text(document, encoding="utf-8")
