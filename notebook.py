"""How much of the reference-to-August loss had the yield recovered by November?"""
import csv
from statistics import mean

with open('inputs/city-levels.csv', encoding='utf-8') as source:
    city = next(x for x in csv.DictReader(source) if x['scope'] == 'all sizes')
with open('inputs/index-monthly.csv', encoding='utf-8') as source:
    monthly = {x['month']: x for x in csv.DictReader(source)}

# Translate the two component indices into dirhams on a reference AED 1 million.
price0 = 1_000_000
rent0 = price0 * float(city['gross_pre']) / 100
fee = rent0 - price0 * float(city['net_pre']) / 100

def annual_yield(period):
    row = monthly[period]
    rent = rent0 * float(row['new_contract_rent_index']) / 100
    price = price0 * float(row['resale_price_index']) / 100
    return 100 * (rent - fee) / price

for year in (2025, 2026):
    summer = annual_yield(f'{year}-08')
    autumn = annual_yield(f'{year}-11')
    print(f'{year} · August to November · {100*(autumn-summer):.1f} basis points')
recovered = (autumn - summer) / (float(city['net_pre']) - summer)
print(f'Share of August 2026 shortfall recovered by November · {recovered:.1%}')
assert 0.148 < recovered < 0.149

average = mean(annual_yield(f'2026-{m:02d}') for m in (9, 10, 11))
print(f'Autumn model mean {average:.2f}% · separate study estimate {city["net_now"]}%')
assert round(100*autumn/float(city['net_pre']), 2) == 88.42
assert round(100 * (float(city['net_now']) - average), 1) == 6.7
