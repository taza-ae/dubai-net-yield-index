"""Editorial SVGs for the Taza Net Yield Index. All figures are city aggregates."""
from html import escape
from math import ceil, floor, log10

NAVY, TEAL, RUST = '#10284c', '#007567', '#b74319'
GREY, PALE = '#456078', '#d2dfe6'


class Chart:
    def __init__(self, kicker, title, subtitle, description):
        self.items = [
            '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="800" viewBox="0 0 1280 800" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            '<rect width="1280" height="800" fill="white"/>',
            '<g font-family="Arial, Helvetica, sans-serif">']
        self.text(60, 58, 'TAZA   /   NET YIELD INDEX', 22, TEAL, 700)
        self.text(1220, 58, kicker, 22, GREY, 700, 'end')
        self.text(60, 129, title, 48, NAVY, 700)
        self.text(60, 179, subtitle, 27, GREY)

    def text(self, x, y, value, size=24, color=NAVY, weight=400, align='start'):
        self.items.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>')

    def rect(self, x, y, w, h, color):
        self.items.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')

    def line(self, x, y, x1, y1, color=PALE, width=2, dash='none'):
        self.items.append(f'<path d="M{x:.2f} {y:.2f} L{x1:.2f} {y1:.2f}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def dot(self, x, y, radius, color):
        self.items.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')

    def finish(self, foot):
        self.text(60, 693, foot, 23, GREY)
        self.line(60, 720, 1220, 720)
        self.text(60, 766, 'Taza · taza.ae', 24, NAVY, 700)
        self.text(1220, 766, 'Source · Taza calculations from Dubai Land Department open data', 22, GREY, 400, 'end')
        return '\n'.join(self.items + ['</g></svg>',''])


def name(month):
    return 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(month[5:])-1] + ' ' + month[:4]


def nice_step(span):
    factor = 10**floor(log10(span))
    return next(x*factor for x in (1, 2, 2.5, 5, 10) if x*factor >= span)


def trajectory(data):
    rows = data[-24:]
    values = [r['net_yield_index'] for r in rows]
    last = rows[-1]
    first, end = name(rows[0]['month']), name(last['month'])
    chart = Chart(f'{first} – {end}', 'Dubai apartment yields after the service charge',
                  'Monthly model · 100 = a 6.49% annual yield at Dec 2025 to Feb 2026 levels',
                  f'The index runs from {values[0]:.2f} in {first} to {values[-1]:.2f} in {end}.')
    a, b = min(values+[100]), max(values+[100])
    step = nice_step(max(1, (b-a)/5))
    bottom, top = floor(a/step)*step, ceil(b/step)*step
    if bottom == top:
        bottom, top = bottom-step, top+step
    x = lambda i: 135 + 882*i/(len(rows)-1)
    y = lambda level: 583-330*(level-bottom)/(top-bottom)
    for i in range(round((top-bottom)/step)+1):
        mark = bottom + i*step
        chart.text(107, y(mark)+8, f'{mark:g}', 23, GREY, 400, 'end')
        chart.line(135, y(mark), 1017, y(mark), GREY if mark == 100 else PALE, 2, '7 6' if mark == 100 else 'none')
    if (100-bottom) % step:
        chart.line(135, y(100), 1017, y(100), GREY, 2, '7 6')
    for i in [0, 5, 10, 15, 19, 23]:
        chart.text(x(i), 633, name(rows[i]['month']), 22, GREY, 400, 'middle')
    path = ' '.join(f'{x(i):.2f},{y(v):.2f}' for i, v in enumerate(values))
    chart.items.append(f'<polyline points="{path}" stroke="{TEAL}" stroke-width="6" fill="none" stroke-linejoin="round"/>')
    for i, v in enumerate(values):
        chart.dot(x(i), y(v), 5, TEAL)
    chart.dot(x(23), y(values[-1]), 11, RUST)
    chart.text(1050, y(values[-1])-6, f'{values[-1]:.2f}', 36, RUST, 700)
    chart.text(1050, y(values[-1])+32, f"{last['net_yield_pct']:.2f}% yield", 24, NAVY, 700)
    return chart.finish('The model holds the annual charge fixed in dirhams. It excludes all other costs.')


def contributions(r):
    changes = [r['rent_effect_bp'], r['price_effect_bp'], r['vs_base_bp']]
    chart = Chart(name(r['month']), 'How rent and price change the yield',
                  'Difference from the 6.49% reference yield · basis points',
                  f'Rent {changes[0]:+.2f} bp, then price {changes[1]:+.2f} bp. Total {changes[2]:+.2f} bp.')
    extent = nice_step(max(5, max(map(abs, changes)))/2)*2
    zero = 760
    scale = 300/extent
    for m in (-extent, -extent/2, 0, extent/2, extent):
        pos = zero + m*scale
        if m == 0:
            chart.line(pos, 274, pos, 615, GREY, 2)
        else:
            chart.line(pos, 266, pos, 278, GREY, 2)
        chart.text(pos, 251, f'{m:+g}' if m else '0', 23, GREY, 400, 'middle')
    for i, (label, note, value, color) in enumerate(zip(
            ['New lease rents','Resale prices','Combined change'],
            ['At reference prices','At the new rent',f"Yield of {r['net_yield_pct']:.2f}%"],
            changes, [RUST, TEAL, NAVY])):
        y = 326 + 118*i
        chart.text(60, y-3, label, 28, NAVY, 700)
        chart.text(60, y+30, note, 23, GREY)
        end = zero + value*scale
        chart.rect(min(end, zero), y-23, abs(end-zero), 46, color)
        chart.text(end+(16 if value >= 0 else -16), y+9, f'{value:+.2f}', 28, color, 700, 'start' if value >= 0 else 'end')
    return chart.finish('Rent moves first, then price. Reversing the order changes the split and leaves the total unchanged.')


def bedroom(sizes):
    ordered = sorted(sizes, key=lambda a: -float(a['net_pre']))
    chart = Chart('Study comparison · 2026', 'The yield gap by apartment size',
                  'Annual yield after the service charge · Taza study estimates',
                  'Each size had a lower estimated yield in September to November 2026 than in the winter reference period.')
    for pos, label, color in ((75,'Sep–Nov 2026',RUST),(375,'Dec 2025–Feb 2026',TEAL)):
        chart.dot(pos, 240, 10, color)
        chart.text(pos+24, 249, label, 25, NAVY, 700)
    chart.text(1215, 249, 'Change in bp', 23, GREY, 700, 'end')
    x = lambda z: 310+(z-4)*180
    for k in range(4,9):
        chart.line(x(k), 279, x(k), 590)
        chart.text(x(k), 634, f'{k}%', 23, GREY, 400, 'middle')
    for i, row in enumerate(ordered):
        y = 314 + i*82
        older, newer = float(row['net_pre']), float(row['net_now'])
        title = 'Studio' if row['scope']=='studio' else row['scope'][0]+' bedroom'
        chart.text(60, y+9, title, 27, NAVY, 700)
        chart.line(x(older), y, x(newer), y, '#92b9b5', 6)
        chart.dot(x(older), y, 11, TEAL)
        chart.dot(x(newer), y, 11, RUST)
        chart.text(x(newer)-20, y+9, f'{newer:.2f}%', 25, RUST, 700, 'end')
        chart.text(x(older)+20, y+9, f'{older:.2f}%', 25, TEAL, 700)
        chart.text(1215, y+9, f'{100*(newer-older):+.0f}', 28, NAVY, 700, 'end')
    return chart.finish('Separate period estimates by size. One basis point (bp) equals 0.01 percentage point.')


def charts(data, sizes):
    return {'chart.svg': trajectory(data), 'bridge.svg': contributions(data[-1]), 'sizes.svg': bedroom(sizes)}
