"""Append complete, comparable city aggregates and rebuild the monthly index."""
import argparse
from datetime import datetime, timedelta, timezone
import os
from pathlib import Path
import sys
import tempfile
from urllib.request import urlopen

sys.dont_write_bytecode = True
import build

URL = 'https://raw.githubusercontent.com/taza-ae/dubai-net-rental-yields/main/data/index-monthly.csv'


def combine(old, incoming, current_month, public=True):
    build.validate(old)
    if public:
        build.validate(incoming)
    index = {r['month']: r for r in old}
    result = old[:]
    for row in incoming:
        m = row['month']
        build.require(m < current_month, f'{m} has not closed in Dubai')
        if m in index:
            build.require(index[m] == row, f'revision at {m} requires review')
        else:
            build.require(m == build.next_month(result[-1]['month']), f'unexpected month {m}')
            result.append(row)
    build.validate(result)
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--monthly-csv', type=Path, help='same public city schema, full history or consecutive new months')
    args = cli.parse_args()
    if args.monthly_csv:
        raw = args.monthly_csv.read_bytes()
    else:
        with urlopen(URL, timeout=30) as response:
            raw = response.read(1000001)
    build.require(len(raw) <= 1000000, 'oversize monthly file')
    old = build.parse(build.MONTHLY.read_bytes())
    incoming = build.parse(raw)
    now = datetime.now(timezone(timedelta(hours=4))).strftime('%Y-%m')
    merged = combine(old, incoming, now, public=args.monthly_csv is None)
    products = build.outputs(merged)
    files = {build.MONTHLY: build.as_csv(merged)}
    files.update({build.ROOT/name: text for name, text in products.items()})
    # All validation and chart creation precede the first write.
    with tempfile.TemporaryDirectory(dir=build.ROOT) as tmp:
        staged = {}
        for path, text in files.items():
            if path.exists() and path.read_bytes() == text.encode():
                continue
            staged[path] = Path(tmp)/path.name
            staged[path].write_bytes(text.encode())
        for target, replacement in staged.items():
            os.replace(replacement, target)
    state = f'{len(merged)-len(old)} added' if len(merged) > len(old) else 'no new months'
    print(f"Taza Net Yield Index · {state} · through {merged[-1]['month']} · source through {incoming[-1]['month']}")


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        sys.exit('Taza Net Yield Index · stopped · ' + ' '.join(str(exc).splitlines()))
