# Taza Net Yield Index

Apply the monthly new lease index to a reference gross yield of 7.66%, deduct the fixed fee of 1.17% of reference price, then divide by the resale price factor and rebase to 6.49% = 100.

### Main table · 24 rows

Field | Type | Definition
---|---|---
| `month` | string | Calendar month, YYYY-MM |
| `net_yield_index` | number | Modelled yield after the fixed service charge, reference = 100 |
| `net_yield_pct` | number | Modelled annual yield after service charge only, % |
| `gross_yield_pct` | number | Modelled annual gross yield, % |
| `charge_drag_bp` | number | Gross less after-charge yield, basis points |
| `charge_share_pct` | number | Fixed charge as a share of modelled annual rent, % |
| `vs_base_bp` | number | Change from 6.49%, basis points |
| `rent_effect_bp` | number | Move rent first at the base price, basis points from base |
| `price_effect_bp` | number | Then move price at this month’s rent, basis points |
| `mom_bp` | number | Monthly change in modelled yield, basis points |
| `yoy_bp` | number | Change over 12 months in modelled yield, basis points |
| `rent_to_base_pct` | number | Rent change needed for a 6.49% yield at current price and fixed charge, % |
| `price_to_base_pct` | number | Price change needed for a 6.49% yield at current rent and fixed charge, % |
| `resale_price_index` | number | Taza resale price per sq ft, winter reference = 100 |
| `new_contract_rent_index` | number | Taza new lease rent, winter reference = 100 |
| `renewal_rent_index` | number | Taza renewal rent, winter reference = 100, context only |
| `resale_sales` | integer | Sales entering the resale index |
| `new_contracts` | integer | Contracts entering the new lease index |
| `renewals` | integer | Contracts entering the renewal index |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
