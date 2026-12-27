"""Rebuild the Taza Net Yield Index from the two bundled public city tables."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from statistics import median

sys.dont_write_bytecode = True
from plots import charts

ROOT = Path(__file__).resolve().parent
MONTHLY = ROOT / 'inputs/index-monthly.csv'
CITY = ROOT / 'inputs/city-levels.csv'
BASE = 'Dec 2025–Feb 2026 = 100 at a 6.49% after-charge yield'
FIELDS = 'month resale_price_index resale_sales new_contract_rent_index new_contracts renewal_rent_index renewals'.split()
BASE_SHA = '9d778e4265039f2108314eca32ff056efcea9a94f3fc8c2e05f1165cb7f25438'
CITY_SHA = 'd1cd23b94ad5ec34a39ed9a793c42896c61dbd15d67a6e76a96c9810a1c5db6b'
DICTIONARY = {
    'month': 'Calendar month, YYYY-MM',
    'net_yield_index': 'Modelled yield after the fixed service charge, reference = 100',
    'net_yield_pct': 'Modelled annual yield after service charge only, %',
    'gross_yield_pct': 'Modelled annual gross yield, %',
    'charge_drag_bp': 'Gross less after-charge yield, basis points',
    'charge_share_pct': 'Fixed charge as a share of modelled annual rent, %',
    'vs_base_bp': 'Change from 6.49%, basis points',
    'rent_effect_bp': 'Move rent first at the base price, basis points from base',
    'price_effect_bp': 'Then move price at this month’s rent, basis points',
    'mom_bp': 'Monthly change in modelled yield, basis points',
    'yoy_bp': 'Change over 12 months in modelled yield, basis points',
    'rent_to_base_pct': 'Rent change needed for a 6.49% yield at current price and fixed charge, %',
    'price_to_base_pct': 'Price change needed for a 6.49% yield at current rent and fixed charge, %',
    'resale_price_index': 'Taza resale price per sq ft, winter reference = 100',
    'new_contract_rent_index': 'Taza new lease rent, winter reference = 100',
    'renewal_rent_index': 'Taza renewal rent, winter reference = 100, context only',
    'resale_sales': 'Sales entering the resale index',
    'new_contracts': 'Contracts entering the new lease index',
    'renewals': 'Contracts entering the renewal index',
}


def as_csv(rows):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def as_json(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + '\n'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def next_month(period):
    y, m = map(int, period.split('-'))
    return f'{y + (m == 12):04d}-{1 if m == 12 else m + 1:02d}'


def month_name(period):
    y, m = period.split('-')
    names = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    return names[int(m)-1] + ' ' + y


def parse(payload):
    raw = csv.reader(io.StringIO(payload.decode('utf-8-sig')), strict=True)
    require(next(raw, None) == FIELDS, 'unexpected monthly columns')
    rows = []
    for i, cells in enumerate(raw, 2):
        require(len(cells) == len(FIELDS), f'incomplete record on line {i}')
        m = cells[0]
        require(re.fullmatch(r'20[0-9]{2}-(0[1-9]|1[0-2])', m), f'invalid month on line {i}')
        if rows:
            require(m == next_month(rows[-1]['month']), f'duplicate or nonconsecutive month {m}')
        row = {'month': m}
        for k, value in zip(FIELDS[1:], cells[1:]):
            if k.endswith('_index'):
                require(re.fullmatch(r'[0-9]{1,3}(\.[0-9]{1,2})?', value), f'invalid {k} at {m}')
                row[k] = float(value)
                require(20 <= row[k] <= 500, f'{k} outside review range at {m}')
            else:
                require(re.fullmatch(r'[1-9][0-9]{0,6}', value), f'invalid {k} at {m}')
                row[k] = int(value)
        rows.append(row)
    require(rows, 'empty monthly table')
    return rows


def validate(rows):
    require(hashlib.sha256(as_csv(rows[:24]).encode()).hexdigest() == BASE_SHA,
            'initial history or basis changed, manual review required')
    for i, row in enumerate(rows[24:], 24):
        m = row['month']
        require(m == next_month(rows[i-1]['month']), f'missing month before {m}')
        for key in FIELDS[1::2]:
            require(.8 <= row[key] / rows[i-1][key] <= 1.25, f'check {key} movement in {m}')
        for key, floor in zip(FIELDS[2::2], (400, 1000, 800)):
            typical = median(r[key] for r in rows[i-3:i])
            require(max(floor, typical * .35) <= row[key] <= typical * 4,
                    f'check {key} coverage in {m}')


def anchor():
    raw = CITY.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == CITY_SHA, 'winter reference table changed')
    scopes = list(csv.DictReader(io.StringIO(raw.decode())))
    return scopes[0], scopes[1:]


def calculate(rows, city):
    gross0, net0 = float(city['gross_pre']), float(city['net_pre'])
    cost = gross0 - net0
    levels, result = [], []
    for x in rows:
        r, p = x['new_contract_rent_index']/100, x['resale_price_index']/100
        income = gross0*r - cost
        net = income/p
        before_price = income - net0
        after_price = net - income
        require(abs(before_price+after_price-(net-net0)) < 1e-9, 'inconsistent contributions')
        def delta(n):
            return round(100*(net-levels[-n]), 2) if len(levels) >= n else None
        record = dict(month=x['month'], net_yield_index=round(net/net0*100, 2),
                      net_yield_pct=round(net, 5), gross_yield_pct=round(gross0*r/p, 5),
                      charge_drag_bp=round(100*cost/p, 2), charge_share_pct=round(100*cost/(gross0*r), 2),
                      vs_base_bp=round(100*(net-net0), 2), rent_effect_bp=round(100*before_price, 2),
                      price_effect_bp=round(100*after_price, 2), mom_bp=delta(1), yoy_bp=delta(12),
                      rent_to_base_pct=round(100*((net0*p+cost)/(gross0*r)-1), 2),
                      price_to_base_pct=round(100*(net/net0-1), 2))
        record.update({k: x[k] for k in FIELDS[1::2] + FIELDS[2::2]})
        require(list(record) == list(DICTIONARY), 'output fields differ from dictionary')
        levels.append(net)
        result.append(record)
    return result


def describe(rows):
    last = rows[-1]
    month = last['month']
    name = month_name(month)
    level, net = last['net_yield_index'], last['net_yield_pct']
    gross, mom, yoy = last['gross_yield_pct'], last['mom_bp'], last['yoy_bp']
    return dict(
        key='yield', title='Taza Net Yield Index', period=f'Dec 2024 – {name}',
        latest_period=month, latest_value=level, unit='index points', base=BASE, frequency='monthly',
        signal='Dubai apartment yield after a fixed service charge',
        trend=[[r['month'], r['net_yield_index']] for r in rows],
        summary=(f'The Taza Net Yield Index stood at {level:.2f} in {name} ({BASE}). '
                 f'The model puts Dubai apartment yields at {gross:.2f}% gross and {net:.2f}% after the service charge alone.'),
        context=(f'The modelled after-charge yield changed by {mom:+.1f} basis points over the month '
                 f'and {yoy:+.1f} basis points over the year.'),
        limitations=('Modelled city benchmark with a fixed annual charge. Vacancy, repairs, management, finance '
                     'and purchase costs are excluded. Late registrations can affect the latest month.'),
        method=('Apply the monthly new lease index to a reference gross yield of 7.66%, deduct the fixed fee '
                'of 1.17% of reference price, then divide by the resale price factor and rebase to 6.49% = 100.'),
        provider='Taza city aggregates from Dubai Land Department open data',
        summary_ar=(f'بلغ مؤشر تازا لعائد شقق دبي في {month} نحو {level:.2f} نقطة، وبلغ العائد السنوي '
                    f'المقدّر {net:.2f}٪ بعد خصم رسوم الخدمات الثابتة وحدها.'),
        license='CC BY 4.0',
        terms=('Taza, [Dubai net rental yields, 12 months to 30 November 2026](https://taza.ae/research/dubai-net-yields-2026/). '
               'Source of the records is Dubai Land Department open data. Taza adapted the [city aggregates]'
               '(https://github.com/taza-ae/dubai-net-rental-yields) into a fixed-charge monthly model, '
               'comparisons and charts. The input tables and derived figures are available under '
               '[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The underlying registers remain under '
               'the Dubai Open Data Licence. The Dubai Land Department has not endorsed this index.'),
        question='What annual rent would match the Dubai benchmark after your service charge?',
        category='Rental yields',
        hero=['Taza Net Yield Index','Dubai apartments · fixed charge model', f'{level:.2f}',f'{net:.2f}%',
              'Index points','Modelled annual yield','Dec 2025 to Feb 2026 reference = 100',
              f'{name} · Taza from Dubai Land Department data'],
        dictionary=DICTIONARY,
        keywords=['Dubai', 'rental yields', 'service charges', 'Ejari', 'apartment prices'])


def controls(rows):
    return [
        ['period', 'Benchmark month', [r['month'] for r in reversed(rows)], rows[-1]['month']],
        ['price', 'Purchase price (AED)', dict(min=1, max=1000000000, step=1), '1000000'],
        ['rent', 'Annual rent (AED)', dict(min=0, max=100000000, step=1), '70000'],
        ['fee', 'Annual service charge (AED)', dict(min=0, max=10000000, step=1), '12000'],
    ]


def outputs(rows):
    validate(rows)
    city, sizes = anchor()
    data = calculate(rows, city)
    meta = describe(data)
    require(data[23]['net_yield_index'] == 88.42 and data[23]['net_yield_pct'] == 5.7385,
            'reference example changed')
    scenarios = []
    for row in data:
        for rent in [-5, 0, 5]:
            for charge in [-10, 0, 10]:
                y = (7.66 * row['new_contract_rent_index'] * (1 + rent/100) - 117 * (1 + charge/100)) / row['resale_price_index']
                scenarios.append(dict(month=row['month'],rent_change_pct=rent,charge_change_pct=charge,net_yield_pct=round(y, 4)))
                if rent == charge == 0:
                    require(abs(round(y,4)-row['net_yield_pct']) < 0.00011, 'sensitivity mismatch')
    return {'scenarios.csv': as_csv(scenarios), 'data.csv': as_csv(data), 'records.json': as_json(data), 'meta.json': as_json(meta),
            'controls.json': as_json(controls(data)), **charts(data, sizes)}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check', action='store_true')
    args = cli.parse_args()
    rows = parse(MONTHLY.read_bytes())
    files = outputs(rows)
    for name, content in files.items():
        if args.check:
            require((ROOT/name).read_bytes() == content.encode(), f'{name} differs from rebuild')
        else:
            (ROOT/name).write_bytes(content.encode())
    print(f"Taza Net Yield Index · {len(rows)} months to {rows[-1]['month']} · {len(files)} outputs {'verified' if args.check else 'built'}")


if __name__ == '__main__':
    main()
