import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter


folder = Path(__file__).resolve().parent
with (folder / "india-price-benchmarks.csv").open(encoding="utf-8", newline="") as source:
    products = list(csv.DictReader(source))

brands = [row["brand"] for row in products]
prices = [int(row["price_inr"]) for row in products]
colours = ["#214CC6" if row["page_colour"] == "cobalt" else "#A6B1C6" for row in products]

figure, axes = plt.subplots(figsize=(10.5, 5.2), dpi=160)
figure.patch.set_facecolor("white")
figure.subplots_adjust(left=0.22, right=0.92, top=0.74, bottom=0.21)
axes.barh(brands, prices, color=colours, height=0.56)
axes.invert_yaxis()
axes.set_xlim(0, 1300)
axes.set_axisbelow(True)
axes.grid(axis="x", color="#E5EAF4", linewidth=1)
axes.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
axes.set_xlabel("Displayed price (INR)", color="#3B475D", labelpad=9)
axes.tick_params(axis="both", length=0, colors="#26354F", labelsize=10, pad=8)
for spine in axes.spines.values():
    spine.set_visible(False)

for index, price in enumerate(prices):
    axes.text(price + 24, index, f"₹{price:,}", va="center", color="#172942", fontsize=10)

figure.text(0.07, 0.90, "Coloured-page notebooks sold in India", fontsize=21, weight="bold", color="#122038")
figure.text(0.07, 0.82, "Wicked is the closest blue-page price benchmark.", fontsize=11, color="#2648A1")
figure.text(0.07, 0.042, "Prices observed on public product listings. Offers, formats and availability vary. Source links are in the CSV.", fontsize=8.5, color="#46536A")
figure.savefig(folder / "assets" / "india-price-benchmarks.png", facecolor="white")
plt.close(figure)

regions = []
for line in (folder / "12-region-evidence.md").read_text(encoding="utf-8-sig").splitlines():
    fields = [field.strip() for field in line.strip("|").split("|")]
    if len(fields) != 5 or not fields[1].replace(",", "").rstrip("+").isdigit():
        continue
    regions.append((fields[0], int(fields[1].replace(",", "").rstrip("+"))))
if len(regions) != 10:
    raise ValueError(f"Expected 10 regional audience rows, found {len(regions)}")

figure, axes = plt.subplots(figsize=(10.5, 6.8), dpi=160)
figure.patch.set_facecolor("white")
figure.subplots_adjust(left=0.22, right=0.90, top=0.79, bottom=0.16)
locations = [location for location, _ in regions]
counts = [count for _, count in regions]
axes.barh(locations, counts, color=["#214CC6" if location == "Karnataka" else "#A6B1C6" for location in locations], height=0.60)
axes.invert_yaxis()
axes.set_xlim(0, 46000)
axes.set_axisbelow(True)
axes.grid(axis="x", color="#E5EAF4", linewidth=1)
axes.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
axes.set_xlabel("Recognized startup entities", color="#3B475D", labelpad=9)
axes.tick_params(axis="both", length=0, colors="#26354F", labelsize=10, pad=7)
for spine in axes.spines.values():
    spine.set_visible(False)
for index, count in enumerate(counts):
    axes.text(count + 680, index, f"{count:,}+", va="center", color="#172942", fontsize=9)

figure.text(0.07, 0.91, "Founder-audience scale by state", fontsize=21, weight="bold", color="#122038")
figure.text(0.07, 0.85, "DPIIT recognition figures as of 31 March 2026", fontsize=11, color="#2648A1")
figure.text(0.07, 0.045, "Audience context only. These are company counts. Product demand and search volumes are unmeasured.", fontsize=9, color="#46536A")
figure.savefig(folder / "assets" / "startup-audience-by-state.png", facecolor="white")
plt.close(figure)
