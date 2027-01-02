<p align="center"><a href="https://taza.ae/research/studies/dubai-net-yield-index/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-yield-index&utm_content=cover"><img src="cover.jpg" alt="The Taza Net Yield Index stood at 88.42 in Nov 2026 (Dec 2025–Feb 2026 = 100 at a 6.49% after-charge yield). The model puts Dubai apartment yields at 6.95% gross and 5.74% after the service charge alone." width="100%"></a></p>

# Taza Net Yield Index

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25676962.svg)](https://doi.org/10.5281/zenodo.25676962) &nbsp; **Dec 2024 – Nov 2026** · [Dubai indices](https://taza-ae-dubai-indices.static.hf.space/) · [Read the study on Taza](https://taza.ae/research/studies/dubai-net-yield-index/) · [Research library](https://taza.ae/research/studies/)

**[Open the calculator](https://taza.ae/research/desk/dubai-net-yield-index/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-net-yield-index) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

### Latest reading · 2026-11

**88.42 index points** · Dubai apartment yield after a fixed service charge

The Taza Net Yield Index stood at 88.42 in Nov 2026 (Dec 2025–Feb 2026 = 100 at a 6.49% after-charge yield). The model puts Dubai apartment yields at 6.95% gross and 5.74% after the service charge alone.

Dec 2025–Feb 2026 = 100 at a 6.49% after-charge yield. [Latest reading and history in JSON](latest.json) · [Full index panel](https://taza-ae-dubai-indices.static.hf.space/)

> Modelled city benchmark with a fixed annual charge. Vacancy, repairs, management, finance and purchase costs are excluded. Late registrations can affect the latest month.

## Launch analysis · December 2026

**Modelled Dubai apartment yields rose in each of the three months after August 2026. By November they had recovered just 15% of the ground lost against the previous winter.** The Taza Net Yield Index reached **88.42** in November, up from **86.40** in August. The reference level of 100 represents an annual yield of 6.49% after the service charge at December 2025 to February 2026 prices and rents.

In annual income terms, the November model gives **5.74% after the charge**, against 5.61% in August and 6.40% a year earlier. A buyer paying AED 1 million at each date would see roughly AED 1,300 more annual income in November than in August, yet about AED 6,600 less than the previous November. This comparison holds the investment amount constant. It says nothing about the change in value of a flat already owned.

The monthly series combines Taza’s published Dubai indices of new lease rents and finished apartment resale prices with a fixed annual service charge. It models the yield available at each month’s market levels. **“Net” deducts the service charge alone.** Costs such as vacancy, maintenance inside the home, management, financing and purchase fees still come out of the owner’s pocket.

![Taza Net Yield Index over the latest 24 months, with the winter reference at 100](chart.svg)

## How much did the autumn recovery change?

The index rose 2.02 points between August and November 2026. That translates into **13.1 basis points of annual yield**, or 0.131 percentage point. The distinction matters because the index starts from a 6.49% reference yield. One index point represents 6.49 basis points of yield.

For perspective, the comparable rise from August to November 2025 was 22.0 basis points. In both years, new rents rose faster than resale prices during those months. The earlier rise in rent was larger.

| August to November | New lease rents | Resale prices | Yield in August | Yield in November | Yield change |
|---|---:|---:|---:|---:|---:|
| 2025 | +4.36% | +1.58% | 6.18% | 6.40% | +22.0 bp |
| 2026 | +2.82% | +1.08% | 5.61% | 5.74% | +13.1 bp |

This is a comparison of two autumns. It takes more years to estimate a reliable seasonal pattern. In particular, a run of three monthly gains tells us little about what usually happens in December.

The longer comparison gives a different perspective. In November 2026, new lease rents were 11.0% below November 2025, while resale prices were down 3.0%. The resulting yield was **66.1 basis points lower year on year**. The annual shortfall actually widened over those three months, from 57.1 basis points in August. A yield can improve every month while losing ground against the same months a year earlier.

| Month | New rent index | Resale index | Modelled gross | After charge | Net yield index | Yield vs year earlier |
|---|---:|---:|---:|---:|---:|---:|
| Nov 2025 | 98.23 | 99.30 | 7.58% | 6.40% | 98.60 | — |
| Jan 2026 | 100.20 | 99.26 | 7.73% | 6.55% | 100.98 | +13.1 bp |
| Apr 2026 | 92.76 | 100.11 | 7.10% | 5.93% | 91.35 | −36.7 bp |
| Aug 2026 | 85.01 | 95.26 | 6.84% | 5.61% | 86.40 | −57.1 bp |
| Sep 2026 | 85.81 | 96.04 | 6.84% | 5.63% | 86.68 | −61.8 bp |
| Oct 2026 | 86.99 | 96.63 | 6.90% | 5.69% | 87.60 | −65.5 bp |
| Nov 2026 | 87.41 | 96.29 | 6.95% | 5.74% | 88.42 | −66.1 bp |

The [monthly table](data.csv) starts in December 2024. The dash marks a missing prior-year comparison. All changes use the unrounded model levels before display rounding.

## How can two Dubai rent series point in opposite directions?

Taza’s new-contract rent series fell from **98.23 to 87.41** between November 2025 and November 2026, down **11.0%**. [DDSE’s Units – New series](https://data.dubai/en/l/250159075) rose from **113.91 to 115.84**, up **1.69%**. The [affordability index](https://github.com/taza-ae/dubai-affordability-index) uses that second series.

The Taza series follows rents within the same property group and apartment size across months. The official series has its own coverage and calculation. Their base levels cannot be compared directly. Changing the base of either index would leave these annual growth rates unchanged. We cannot attribute the gap to any single exclusion without matching both samples.

How much does the choice matter? Start at the same November 2025 Taza rent level. Apply each growth rate to that level and hold the November 2026 price index and the annual charge fixed.

| Assumed path of new rents | November 2026 yield after charge |
|---|---:|
| Published Taza movement | 5.74% |
| Unchanged from November 2025 | 6.60% |
| DDSE percentage change applied to the Taza starting level | 6.73% |

This last line is a sensitivity exercise. DDSE does not publish the yield in this table. The nearly one percentage point range illustrates the cost of substituting one source for another. The headline consistently uses the first row. For a separate test, [vary the rent and annual charge together](scenarios.csv) for any observed month.

## Why did lower purchase prices help so little?

Start with an illustrative apartment priced at **AED 1 million** in the reference period. The city study’s 7.66% gross yield implies AED 76,600 of annual rent. A fixed annual charge of AED 11,700 leaves AED 64,900, or 6.49% of the price. These amounts scale the reference yields into dirhams. They describe a hypothetical flat.

Now change the two inputs in turn.

1. **Move the rent alone.** The November 2026 new lease index of 87.41 takes annual rent to AED 66,956. Deduct the same AED 11,700 and income falls to AED 55,256. At the original AED 1 million price, the resulting yield of 5.53% is 96.4 basis points below the reference.
2. **Move the price as well.** The resale index of 96.29 takes the price to AED 962,900. The same AED 55,256 now represents 5.74% of the purchase price. This smaller denominator restores 21.3 basis points, about 22% of the initial loss.

The combined decline is 75.1 basis points from the reference. Changing the price first would give it a 25.0 basis point contribution and assign a loss of 100.2 basis points to rent. Both calculations arrive at the same yield. The split is an accounting choice, so a claim that one factor *caused* a precise share of the fall would go beyond the evidence.

![Rent and resale price contributions to the latest change from the reference yield in basis points](bridge.svg)

The service charge also changes the comparison. With the annual amount held fixed, its share of rent rises from **15.27%** in the reference example to **17.47%** in November. That is why a model that simply scales net yield in proportion to the rent-to-price ratio gives a higher result. Such a calculation implicitly cuts the service charge when rent falls. It would produce about 5.89% in November, roughly 15 basis points above the fixed-charge model.

## What would it take to earn the reference yield again?

At the November example price of AED 962,900 and the fixed annual charge of AED 11,700, the rent required to reach 6.49% is **AED 74,192**. That is AED 7,236 above the model rent, an increase of 10.81%.

An alternative calculation holds the November rent and the charge unchanged. The price at which AED 55,256 of annual income equates to 6.49% is about **AED 851,403**, 11.58% below the November example price. Both figures are arithmetic thresholds. No assumption about where rents or prices will go enters either calculation.

The fee is easier to check for a specific home than a future rent is to predict. At this price, changing the annual bill by AED 1,170 shifts the yield by 12.2 basis points. That is almost the entire 13.1 basis point gain from August to November.

| November scenario | Annual service charge | Annual yield after charge | Rent needed for 6.49% |
|---|---:|---:|---:|
| Charge 20% lower | AED 9,360 | 5.98% | AED 71,852 |
| Charge 10% lower | AED 10,530 | 5.86% | AED 73,022 |
| Reference bill | AED 11,700 | 5.74% | AED 74,192 |
| Charge 10% higher | AED 12,870 | 5.62% | AED 75,362 |
| Charge 20% higher | AED 14,040 | 5.50% | AED 76,532 |

To apply this to a real apartment, enter the price, annual rent and full annual service charge in the calculator. Check the bill against the [DLD Service Charge Index](https://dubailand.gov.ae/en/eservices/service-charge-index-overview/service-charge-index/). A rate quoted per square foot needs to be multiplied by the applicable area first. The tool gives the annual rent needed to match the selected month’s city yield. Every additional dirham of service charge adds one dirham to that target rent.

## How closely does the monthly model track the original study?

The [Taza Dubai rental yields study](https://taza.ae/research/dubai-net-yields-2026/) gives a separate comparison using the same apartment types at winter and autumn market levels. The study covers 15,327 sales and 59,819 contracts in its matched sample of completed apartments with service charges on record. It estimates yields for the underlying sample and then averages them. The monthly model applies citywide rent and price movements to a single reference yield.

The monthly model averages **5.68%** over September to November 2026. The [study’s autumn estimate](inputs/city-levels.csv) is **5.75%**, a gap of 6.7 basis points using the model before rounding. The two calculations share a reference and some source records. This check illustrates the practical size of the difference in this period. It cannot establish a general margin of error.

| Number | Period and interpretation |
|---|---|
| **5.74%** | November 2026 alone, monthly fixed-charge model |
| **5.68%** | Equal-weight average of the three model months from September through November |
| **5.75%** | Study estimate at September to November market levels |
| **5.85%** | Study estimate using the full year of records from December 2025 through November 2026 |

Monthly records include a broader set of apartments than the study’s matched sample. November’s component indices use 2,762 resale observations and 9,273 new contracts. Different samples, different weights and the order in which a ratio is averaged can all affect the result. The latest weeks are also vulnerable to delayed registrations.

## Did studios lose more than larger flats?

In the study’s separate comparison, studios fell from 7.34% to 6.52%, a decline of **82 basis points**. Three-bedroom apartments fell from 5.23% to 4.59%, a decline of **64 basis points**. Measured relative to starting yields, the order reverses. Studios lost 11.2% of their winter yield, while three-bedroom apartments lost 12.2%.

![The study’s winter and autumn annual yields by apartment size, separate from the monthly city model](sizes.svg)

Studios still had the higher autumn yield. Their advantage over three-bedroom apartments narrowed from 2.11 to 1.93 percentage points. The three-bedroom estimate draws on 1,715 contracts, compared with 18,816 for studios, so the two estimates have very different amounts of supporting evidence.

There is another reason an individual owner’s experience may differ. The November renewal rent index reached 99.50, close to its own reference, while the new contract index stood at 87.41. Each series starts from a different underlying rent level. Subtracting their index values cannot tell a tenant how many dirhams they would save by moving. The renewal series is available for context and has no weight in the headline.

## Sources and interpretation

Taza calculated these figures from [public monthly city aggregates](inputs/index-monthly.csv) and [city yield estimates](inputs/city-levels.csv) based on [Dubai Land Department open data](https://dubailand.gov.ae/en/open-data/real-estate-data/). The original sales and Ejari files were dated 1 December 2026 and the service-charge register was dated 22 September 2026. The [method and dictionary](METHOD.md) explain the reference period, update rules and coverage. The [calculation example](notebook.py) reproduces the autumn comparison.

The index covers finished apartments. It measures an annual income rate at monthly market levels. It excludes capital gains, borrowing costs and all operating costs beyond the service charge. Taza publishes it for research, without endorsement by the Dubai Land Department. It provides neither a property valuation nor an investment recommendation.

## بالعربية

ارتفع مؤشر تازا لصافي عائد شقق دبي من **86.40 نقطة في أغسطس 2026 إلى 88.42 نقطة في نوفمبر**. وخلال هذه الأشهر الثلاثة استعاد المؤشر نحو 15٪ من الفارق بين مستوى أغسطس ومستوى فترة الأساس الممتدة من ديسمبر 2025 إلى فبراير 2026، حين بلغ العائد السنوي 6.49٪.

قدّر النموذج العائد السنوي في نوفمبر بنحو **5.74٪ بعد خصم رسوم الخدمات وحدها**، مقارنةً بنحو 5.61٪ في أغسطس و6.40٪ في نوفمبر 2025. انخفضت إيجارات العقود الجديدة بنسبة 11٪ على أساس سنوي، بينما انخفضت أسعار إعادة البيع بنسبة 3٪ تقريباً.

يعتمد الحساب الشهري على مؤشري إيجارات العقود الجديدة وأسعار إعادة بيع الشقق الجاهزة، مع تثبيت مبلغ رسوم الخدمات السنوية بالدرهم. وبلغ متوسط العائد المقدّر من سبتمبر إلى نوفمبر 5.68٪، في حين قدّرت دراسة تازا للعينة نفسها عبر الفترتين العائد عند مستوى الخريف بنحو 5.75٪. ويستبعد الحساب فترات الشغور وتكاليف الصيانة والإدارة والتمويل والشراء.

## What is in this release

What annual rent would match the Dubai benchmark after your service charge? [Open the tool](https://taza-ae-dubai-indices.static.hf.space/dubai-net-yield-index/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-indices.static.hf.space/dubai-net-yield-index/dubai-net-yield-index.zip) includes an offline copy in `explore.html`.

**Main table · 24 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [scenarios.csv](scenarios.csv) · 216 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Updates and release policy

Taza checks for new observations each month. `latest_period` is the latest observation accepted for this series. A new check alone does not change that date. The feature above preserves the context of the first edition. For the current reading use [latest.json](latest.json) or the [live feed](https://taza-ae-dubai-indices.static.hf.space/dubai-net-yield-index/latest.json). The series may lag the calendar when a source is delayed.

Run `python3 refresh.py` in a **separate working copy** for a source check and local rebuild. This command can update the working data files. The downloaded release remains a fixed, citable edition. Compare the result against the previous tables and review revisions before using a new observation.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Bridge](bridge.svg) · [Chart](chart.svg) · [Sizes](sizes.svg) · [Trend](trend.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Taza Net Yield Index" src="https://taza.ae/research/desk/dubai-net-yield-index/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-net-yield-index/">Taza Research (taza.ae)</a> · Taza Net Yield Index<br>Data from Taza city aggregates from Dubai Land Department open data.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-net-yield-index/), “Taza Net Yield Index” v1.0.0. Data from Taza city aggregates from Dubai Land Department open data. https://doi.org/10.5281/zenodo.25676962

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Taza Dubai Affordability Index](https://github.com/taza-ae/dubai-affordability-index)
- [Taza Housing Supply Monitor](https://github.com/taza-ae/dubai-housing-supply-monitor)
- [When does Dubai rent stop covering the mortgage?](https://github.com/taza-ae/dubai-rent-vs-mortgage)
- [Why a cheaper service charge can take more rent](https://github.com/taza-ae/dubai-service-charge-days)
- [Dubai home prices in 19 currencies](https://github.com/taza-ae/dubai-home-prices-in-foreign-currencies)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
