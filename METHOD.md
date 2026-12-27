# Taza Net Yield Index

Taza measures how the annual rental yield of a Dubai apartment changes when new lease rents and finished apartment resale prices move, keeping the annual service charge fixed in dirhams. The index is a monthly model. It does not measure actual monthly net receipts. It is independent of the Dubai Land Department (DLD).

## Source tables and scope

The two small inputs contain public city aggregates. The initial edition uses 24 consecutive months from December 2024 through November 2026. Both tables come from Taza, [Dubai net rental yields, 12 months to 30 November 2026](https://taza.ae/research/dubai-net-yields-2026/). Source of the records is Dubai Land Department open data.

| Bundled table | Original public table at the reference release | Role |
|---|---|---|
| [inputs/index-monthly.csv](inputs/index-monthly.csv) | [Monthly city indices](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/data/index-monthly.csv) | Reference history and, in later editions, new complete months |
| [inputs/city-levels.csv](inputs/city-levels.csv) | [Study yield levels](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/data/city-levels.csv) | Fixed reference, comparison periods and chart by size |

The first edition draws on [DLD sales and Ejari rental contracts](https://dubailand.gov.ae/en/open-data/real-estate-data/) from files dated 1 December 2026 and the [service-charge register](https://data.dubai/en/l/466633) dated 22 September 2026. The portal may restrict automated access. The bundled inputs suffice to reproduce the index. A sale enters by registration date and a lease by contract start date. See the [source study method](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/METHOD.md) and [source dictionary](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/DATA-DICTIONARY.md).

The city rent and price indices compare like apartment sizes within the same completed properties over time. They have separate samples. The yield study covers completed apartments with a recorded charge and enough sale and rental evidence. Its published size breakdown runs from studios to three bedrooms. The [original method](https://github.com/taza-ae/dubai-net-rental-yields/blob/ab17370480c0d32442c59d27bf37bdb4df4a0802/METHOD.md) uses new leases in 1,111 of 1,131 property and size combinations and includes renewals in 20 where the new sample was thin. Its reference yields are weighted by contract counts. The index uses the study’s published all-sizes estimates as its starting point and the broader monthly city series for movement. A weighted mean of yields can differ from a yield calculated on averaged inputs.

### Monthly input fields

- `month` is the calendar month, YYYY-MM. All three component series are normalised to 100 at the December 2025 to February 2026 reference level.
- `resale_price_index` measures resale price per square foot. `resale_sales` counts its observations.
- `new_contract_rent_index` measures annual rent on new leases. `new_contracts` counts its observations.
- `renewal_rent_index` and `renewals` give the corresponding renewal index and count, included solely for comparison. Each rent series has its own reference rent. Their ratio cannot recover a cash premium between contract types.

### City study fields

`scope` denotes all apartment sizes together or a single size. `gross_pre` and `net_pre` are annual percentage yields at December 2025 to February 2026 market levels. Their `_now` counterparts refer specifically to September through November 2026, even in later editions. The `_12m` values use the full year ending November 2026. Net means after service charges only.

`sc_share_pre` and `sc_share_now` are study averages of charges as percentages of rent, and `years_pre` and `years_now` give prices in years of gross rent. `rent_chg` and `price_chg` are the study sample’s changes between the two market levels in percent. `buildings`, `pairs`, `sales` and `contracts` are counts of covered properties, property and bedroom-size combinations, registered sales and rental agreements. Only `gross_pre` and `net_pre` of the all-sizes row enter the headline model. The other fields support comparisons and the chart by size.

## Monthly calculation

Let R denote the monthly new contract rent index divided by 100 and P the monthly resale index divided by 100. Use percentage units throughout. At reference price 100, gross annual rent G is 7.66. The reference after-charge income N is 6.49. The difference C = G − N = 1.17 is a fixed annual bill on this scale, equivalent to AED 11,700 on an illustrative reference price of AED 1 million.

| Quantity | Formula | Unit |
|---|---|---|
| Gross yield | G × R / P | % per year |
| After-charge yield Y | (G × R − C) / P | % per year |
| Taza Net Yield Index | 100 × Y / N | index points |
| Service charge drag | 100 × C / P | basis points of yield |
| Charge share of rent | 100 × C / (G × R) | % of rent |
| Rent contribution | 100 × G × (R − 1) | basis points from reference |
| Price contribution | 100 × (Y − (G × R − C)) | basis points from reference |
| Rent change to restore N | 100 × ((N × P + C) / (G × R) − 1) | % from model rent |
| Price change to restore N | 100 × (Y / N − 1) | % from model price |

When R = P = 1 the index equals 100 exactly. The reference describes a joint state of the two component indices. A simple mean of the three winter monthly ratios need not equal 100, given the separate component normalisations and the nonlinearity of division. In this edition the simple winter mean is 100.04.

The residual C is the difference between the two published reference yields. C divided by G gives a model share of 15.27%. The study’s 14.6% is a separately weighted mean of individual charge shares. Mixing that mean into this calculation would fail to reproduce the reference net yield.

Rent moves first at the reference price. Price then moves with rent already changed. Contributions sum to 100 × (Y − N) before rounding. Reversing their order reallocates the interaction term. The order has no effect on Y.

**Example for November 2026.** R = 0.8741 and P = 0.9629. Annual income after the charge on the illustrative scale is AED 76,600 × 0.8741 − AED 11,700 = AED 55,256.06. Dividing by AED 962,900 gives a yield of about 5.7385%. Divide by 6.49% and multiply by 100 to obtain **88.42**.

The September to November 2026 comparison takes an equal-weight mean of the three monthly model yields. The study’s autumn yield estimates the matched sample at that period’s market levels. It is a separate cross-check. The fraction of the August gap recovered is (November Y − August Y) / (6.49 − August Y). The analysis uses unrounded model results from the published component levels.

## Output dictionary

[data.csv](data.csv) and [records.json](records.json) have one row per month, earliest first. Missing prior comparisons are empty CSV cells and JSON null. The seven source monthly columns above pass through unchanged in value.

| Additional field | Meaning |
|---|---|
| `net_yield_index` | After-charge yield relative to the winter reference of 100 |
| `net_yield_pct`, `gross_yield_pct` | Annual model yields in percent, after and before the charge |
| `charge_drag_bp`, `charge_share_pct` | Charge in basis points of yield and percent of annual rent |
| `vs_base_bp` | After-charge yield minus 6.49%, in basis points |
| `rent_effect_bp`, `price_effect_bp` | Ordered contributions from rent and price in basis points |
| `mom_bp`, `yoy_bp` | Change in after-charge yield from one and twelve months earlier, in basis points |
| `rent_to_base_pct`, `price_to_base_pct` | Separate rent or price change needed to restore 6.49%, holding the other input fixed |

One basis point is 0.01 percentage point. The input levels have at most two decimals. Model yields are stored to five decimals for reproducibility and other derived fields to two. Small differences can arise when subtracting display values. Precision in the files serves calculation and does not imply statistical accuracy.

The calculator uses the selected month’s stored yield. Given an annual bill F, annual rent A and purchase price V in AED, it calculates 100 × (A − F) / V and target rent F + V × Y / 100. Its sensitivity table varies only the annual bill. The benchmark remains fixed when changing the user’s bill.

## Reproduction and updates

Use Python 3.9 or newer with its standard library. Run these commands from the root of this dataset.

```sh
python3 build.py --check
python3 notebook.py
python3 build.py
```

The first command verifies the two reference inputs and compares a fresh in-memory calculation with the distributed outputs, byte for byte. The example independently calculates the August to November comparison in dirhams. The last command rebuilds the CSV, JSON, selector settings, metadata and three SVGs offline. The first two charts track the latest release. The size comparison stays tied to the original study period.

### How new months enter

Taza freezes the initial 24 months. For a new complete vintage of the registers, each component’s latest month and its preceding month are estimated jointly in that vintage. For each component separately, divide the new month’s level by the previous month’s level in that same vintage. Multiply the previous **published** level by that ratio and round to two decimals. Apply this step in month order if several months are added. Each new month carries its counts from the vintage used for the extension. The published past stays unchanged even if the register subsequently receives late records.

The open build starts with those city-level aggregates. It can reproduce the yield series from the published component tables. It does not reconstruct the underlying component estimates from individual registrations.

```sh
python3 refresh.py
python3 refresh.py --monthly-csv monthly.csv
python3 build.py --check
```

The first command checks the [public monthly table](https://raw.githubusercontent.com/taza-ae/dubai-net-rental-yields/main/data/index-monthly.csv). The second is an alternative for a compatible Taza aggregate file, either the full series or a consecutive extension. It must follow the same vintage convention, field names, order, units and reference. The updater cannot infer a change of statistical definition from a row of numbers alone.

The public table must preserve the 24-month reference history. Overlapping months must agree exactly in value. A lagging unchanged public source leaves the series intact. The updater requires complete calendar months in Dubai time, chronological sequence, all three levels and all three counts. For appended months it stops for review if any component lies outside 20 to 500, moves below 0.8 or above 1.25 times its prior level, or a count falls outside 35% to 400% of its preceding three-month median. Absolute minimum counts are 400 resales, 1,000 new leases and 800 renewals. These are ingestion checks, not statistical confidence thresholds. They cannot guarantee that every late registration has arrived.

A successful refresh prints the local and source end months. Missing, revised or suspect data require review before publication. No synthetic row, estimated missing price, later fee schedule or calendar advance substitutes for a new observation. The latest release can lag the calendar until Taza publishes or supplies comparable city aggregates. A change to the fixed charge or reference would require a separately documented series.

## Limits and reuse

The benchmark describes completed apartments and a new letting. It excludes villas, townhouses, construction-stage purchases and the economics of keeping a particular sitting tenant. It assumes a full year at the quoted rent and deducts only the fixed service charge. Vacancy, management, repairs, insurance, financing, acquisition expenses and capital gains lie outside the measure. The older the reference, the more an actual annual bill can diverge. A contract-weighted sample also gives more influence to actively rented sizes.

Taza adapted the [original tables](https://github.com/taza-ae/dubai-net-rental-yields) into a monthly benchmark and derived comparisons. These data and charts are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Taza, link to the [original study](https://taza.ae/research/dubai-net-yields-2026/), identify Dubai Land Department open data as the underlying source and indicate changes. The underlying registers remain subject to the Dubai Open Data Licence. DLD has not reviewed or endorsed the index.

## Sensitivity tables

The published size rows omit two pairs, 18 sales and 50 contracts relative to the all-sizes total. We use the published total directly.

The launch article fixes the November 2026 price index at 96.29. Insert each rent level I into (7.66 × I − 117) / 96.29 to obtain percentage yields. The three values of I are 87.41, 98.23 and 98.23 × 115.84 / 113.91. The two DDSE readings come from [Dubai Data, Residential Rent Price Index, Units – New](https://data.dubai/en/l/250159075), November 2025 and November 2026. The official inputs retain their upstream terms.

[scenarios.csv](scenarios.csv) varies each month's rent by −5%, 0% and +5% relative to its modelled level, and the fixed annual charge by −10%, 0% and +10%. The price is held at that month's modelled price. These nine tests per month are hypothetical. The changes are relative percentages and the last column is a percentage yield.
