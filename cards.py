"""Горизонтальные карточки ботов-образцов в палитре гайда: все страницы одним PDF, потом в JPG."""
import itertools, os, subprocess, sys
import fitz

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'guide-generator'))
from fontsinline import fonts_style

# палитры = палитры гайдов
WB, WI, WA, WV = '#fff7ee', '#25163a', '#ff5a45', '#7a4bff'
BB, BI, BA, BW = '#f3f8fb', '#12283a', '#1f6fb5', '#f08a24'
pages = []


def t(x, y, s, size, fill, display=False, weight=400, anchor='start'):
    fam = 'Unbounded' if display else 'Onest'
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{800 if display else weight}" '
            f'font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s}</text>')


def r(x, y, w, h, fill, rx=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def c(x, y, rad, fill, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}" {extra}/>'


def p(d, stroke='none', width=0, fill='none'):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def page(name, bg, body):
    pages.append((name, f'<svg width="1280" height="720" viewBox="0 0 1280 720">{r(0, 0, 1280, 720, bg)}{body}</svg>'))


# ---------- рисунки свадьбы (поле 400x400) ----------
def person(x, y, s, col):
    return c(x, y, 34 * s, col) + p(f'M{x-62*s} {y+130*s} q0 {-86*s} {62*s} {-86*s} q{62*s} 0 {62*s} {86*s} z', fill=col)


def i_family():
    return person(90, 150, 1.1, WV) + person(310, 150, 1.1, WI) + person(200, 220, .8, WA)


def glass(x, angle, col):
    return (f'<g transform="rotate({angle} {x} 200)">' + p(f'M{x-55} 90 h110 q0 100 -55 100 q-55 0 -55 -100z', WI, 10, col)
            + p(f'M{x} 190 v110 M{x-42} 302 h84', WI, 10) + '</g>')


def i_friends():
    return glass(130, 14, WA) + glass(270, -14, WV) + p('M200 40 v-30 M160 55 l-20 -24 M240 55 l20 -24', WI, 10)


def i_work():
    return (r(60, 140, 280, 190, WV, 24) + p('M150 140 v-34 q0 -16 16 -16 h68 q16 0 16 16 v34', WI, 12)
            + r(60, 215, 280, 16, WI) + r(175, 198, 50, 52, WA, 10))


def i_rings(apart):
    g = 105 if apart else 55
    return (c(200 - g, 220, 85, 'none', f'stroke="{WA}" stroke-width="24"')
            + c(200 + g, 220, 85, 'none', f'stroke="{WV}" stroke-width="24"')
            + p(f'M{200-g-22} 128 l22 -34 l22 34 z', fill=WI)
            + (p('M200 150 v40 M200 250 v40', WI, 8) if apart else ''))


def i_mic():
    return (r(145, 40, 110, 180, WI, 55) + p('M145 100 h110 M145 140 h110', WB, 8)
            + p('M105 170 q0 105 95 105 q95 0 95 -105', WA, 18) + p('M200 275 v70 M140 350 h120', WA, 18)
            + p('M300 60 q36 44 0 90 M335 35 q62 68 0 140', WV, 12))


def i_games():
    out = f'<g transform="rotate(-12 140 230)">{r(60, 150, 160, 160, WA, 30)}'
    out += ''.join(c(x, y, 14, WB) for x, y in ((100, 190), (140, 230), (180, 270))) + '</g>'
    out += p('M290 190 q-70 -30 -60 -100 q8 -54 60 -54 q52 0 60 54 q10 70 -60 100z', fill=WV)
    return out + p('M290 190 q30 50 -5 90 q-30 40 10 80', WI, 7)


def i_sit():
    return (p('M120 60 v300 M120 230 h160 v130', WI, 22) + person(205, 105, 1.0, WA).replace(f'fill="{WA}"', f'fill="{WA}"')
            + p('M300 80 l60 60 M360 80 l-60 60', WV, 16))


def i_phone():
    return (r(120, 50, 170, 310, WI, 34) + r(134, 82, 142, 238, WV, 8) + c(205, 340, 10, WB)
            + t(262, 130, 'z', 60, WA, True) + t(306, 86, 'z', 46, WA, True) + t(344, 52, 'z', 34, WA, True)
            + p('M165 190 q18 18 36 0 M215 190 q18 18 36 0', WB, 8))


def art(inner, x=800, y=130, s=1.1, halo='#ffffff'):
    return c(x + 200 * s, y + 205 * s, 238 * s, halo) + f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def booklet(x, y, col, title1, title2):
    return (f'<g transform="translate({x} {y}) rotate(-6)">' + r(14, 14, 190, 250, '#00000022', 14)
            + r(0, 0, 190, 250, col, 14) + t(20, 56, 'ПОДАРОК', 22, '#ffffff', True)
            + t(20, 108, title1, 25, '#ffffff', weight=600) + t(20, 140, title2, 25, '#ffffff', weight=600)
            + r(20, 196, 150, 10, '#ffffff', 5) + r(20, 218, 100, 10, '#ffffff88', 5) + '</g>')


def minute(g, f, d, h):
    return (1110, 1170, 1230)[h] + max(10, (40, 70, 30)[g] - (15 if f else 0) - (10 if d == 2 else 0))


mm = lambda m: '%02d:%02d' % (m // 60, m % 60)
DANGER = (i_mic, i_games, i_sit)

page('w', WB, art(i_phone()) + t(80, 150, 'ПРОГНОЗ ДЛЯ СВАДЬБЫ', 26, WV, weight=600)
     + t(76, 290, 'Во сколько', 68, WI, True) + t(76, 380, 'уснёт ваш', 68, WI, True) + t(76, 470, 'зал?', 68, WA, True)
     + r(80, 540, 330, 74, WA, 37) + t(245, 588, '4 вопроса', 32, '#ffffff', weight=600, anchor='middle'))

for n in (1, 2, 3):
    for k in itertools.product(*[range(3), range(2), range(3)][:n]):
        vals = [minute(*q) for q in itertools.product(*[[k[i]] if i < n else range((3, 2, 3, 3)[i]) for i in range(4)])]
        lo, hi = min(vals), max(vals)
        X = lambda m: 80 + (m - 1080) / 300 * 620
        icon = ((i_family, i_friends, i_work)[k[0]]() if n == 1 else i_rings(k[1]) if n == 2 else DANGER[k[2]]())
        body = art(icon) + t(80, 140, 'ПРОГНОЗ УТОЧНЯЕТСЯ', 26, WV, weight=600) + t(80, 220, 'телефоны достанут', 34, WI)
        body += t(76, 330, mm(lo) + '–' + mm(hi), 66, WA, True)
        body += r(80, 400, 620, 30, '#f2e4d8', 15) + r(X(lo), 400, X(hi) - X(lo), 30, WA, 15)
        body += ''.join(t(X(m), 475, mm(m), 22, '#8d7f9c', anchor='middle') for m in range(1080, 1381, 60))
        body += ''.join(c(96 + i * 52, 610, 17, WV if i < n else '#e7dbef') for i in range(4))
        body += t(305, 620, f'ещё {4 - n}', 28, WI, weight=600)
        page('ws' + ''.join(map(str, k)), WB, body)

for k in itertools.product(range(3), range(2), range(3), range(3)):
    g, f, d, h = k
    m = minute(*k)
    hot = (1110, 1170, 1230)[h]
    X = lambda q: 80 + (q - 1080) / 300 * 620
    curve = (f'M80 560 C{X(hot)-110} 552 {X(hot)-70} 440 {X(hot)} 440 S{X(m)-12} 540 {X(m)} 560 '
             f'S{X(m)+60} 612 {X(m)+85} 606 S{X(m)+130} 570 700 580')
    body = art(DANGER[d](), 800, 70, .92) + t(80, 110, 'ВАША МИНУТА', 26, WV, weight=600)
    body += t(72, 270, mm(m), 150, WA, True) + t(80, 335, 'в зале достают телефоны', 36, WI)
    body += p(curve, WI, 7) + p(f'M{X(m)} 560 V625', WA, 6) + c(X(m), 560, 15, WA, f'stroke="{WB}" stroke-width="6"')
    body += ''.join(t(X(q), 668, mm(q), 22, '#8d7f9c', anchor='middle') for q in range(1080, 1381, 60))
    body += booklet(955, 420, WV, 'Почему гости', 'скучают')
    page('w' + ''.join(map(str, k)), WB, body)


# ---------- балкон: разрез в поле 560x520 ----------
def section(g, u, s, w):
    o = r(0, 0, 150, 440, '#fbe6c6') + r(150, 0, 270, 440, '#ffffff') + r(420, 0, 140, 440, '#dcebf6')
    o += ''.join(c(440 + (i * 47) % 105, 30 + (i * 83) % 390, 5, '#ffffff') for i in range(18))
    o += r(0, -24, 436, 26, BI) + r(0, 440, 436, 26, BI) + r(136, 0, 24, 440, '#9fb0bd') + r(136, 140, 24, 300, '#d5dde3')
    if u:
        o += r(160, 2, 260, 16, BW) + r(160, 424, 260, 16, BW)
    if g < 2:
        o += r(398, 270, 24, 170, '#9fb0bd')
        o += r(400, 0, 20, 270, '#a9d3ef', extra=f'stroke="{"#6d7f8e" if g == 0 else BA}" stroke-width="{4 if g == 0 else 9}"')
        o += r(400, 130, 20, 8, '#6d7f8e')
    else:
        o += r(404, 300, 12, 140, '#6d7f8e') + ''.join(c(x, 430, 22, '#dcebf6') for x in range(190, 400, 40))
    if g < 2 and s == 0:
        o += ''.join(p(f'M{378-(i%3)*9} {y} q11 17 0 22 q-11 -5 0 -22z', fill=BA) for i, y in enumerate(range(30, 270, 40)))
        o += ''.join(c(x, y, q, '#5f7d46') for x, y, q in ((182, 424, 22), (207, 434, 13), (390, 425, 20), (182, 22, 17)))
    if g < 2 and s == 1:
        for y in (300, 355, 410):
            o += p(f'M410 {y} q-30 -22 -60 0 t-60 0 t-60 0 t-60 0 t-60 0', BA, 7) + p(f'M130 {y-15} l-22 15 l22 15', BA, 7)
    if w == 0:
        o += ''.join(r(x, y, a, a, '#d3a368', 6, f'stroke="{BI}" stroke-width="4"') for x, y, a in ((200, 360, 78), (284, 376, 62), (214, 298, 60)))
    if w == 1:
        o += p('M175 150 H390', BI, 5) + r(190, 152, 54, 120, '#e4572e', 4) + r(258, 152, 50, 90, '#9fd0c4', 4) + r(322, 152, 56, 140, BA, 4)
    if w == 2:
        o += r(215, 335, 170, 16, BI, 6) + r(228, 350, 10, 90, BI) + r(362, 350, 10, 90, BI) + r(265, 258, 78, 56, BI, 8) + r(272, 265, 64, 42, BW, 4)
    return o


def sec(g, u, s, w, x=668, y=118, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})">{section(g, u, s, w)}</g>'


def temps(g, u):
    val = '+16°' if g == 1 and u else ('0°', '+12°', '−18°')[g]
    return ''.join(t(x, 640, v, 40, col, True) + t(x, 675, lab, 22, '#6a7f8f')
                   for x, v, lab, col in ((80, '+22°', 'комната', BW), (300, val, 'балкон', BI), (520, '−18°', 'улица', BA)))


def head(title, y, col, size=60):
    words, lines = title.split(), ['']
    for word in words:
        if len(lines[-1]) + len(word) > 12 and lines[-1]:
            lines.append(word)
        else:
            lines[-1] = (lines[-1] + ' ' + word).strip()
    return ''.join(t(76, y + i * (size + 18), ln, size, col, True) for i, ln in enumerate(lines))


page('b', BB, sec(1, 1, 0, 2) + t(80, 150, 'ПРОГНОЗ ДЛЯ БАЛКОНА', 26, BW, weight=600) + head('Что будет с ним в январе?', 290, BI, 58)
     + r(80, 560, 330, 74, BA, 37) + t(245, 608, '4 вопроса', 32, '#ffffff', weight=600, anchor='middle'))

for n in (1, 2, 3):
    for k in itertools.product(*[range(3), range(2), range(3)][:n]):
        g, u, s = (list(k) + [None, None])[:3]
        title = (('Стёкла холодные', 'Окна тёплые', 'Пока это улица')[g] if n == 1 else
                 ('Бетон голый', 'Утепление есть')[u] if n == 2 else ('Сырость уже есть', 'Холод идёт в дом', 'Пока сухо')[s])
        body = sec(g, u, s, None) + t(80, 130, f'СОБИРАЕМ ВАШ БАЛКОН · {n} ИЗ 4', 24, BW, weight=600) + head(title, 270, BA, 54) + temps(g, u)
        page('bs' + ''.join(map(str, k)), BB, body)

for k in itertools.product(range(3), range(2), range(3), range(3)):
    g, u, s, w = k
    title = ('Снег на полу' if g == 2 else ('Лёд на стёклах' if g == 0 else 'Плесень в углах') if s == 0 else
             'Тянет в комнату' if s == 1 else 'Мокрые стёкла' if w == 1 else
             ('Работа в куртке' if g == 0 or not u else 'Слабые стыки') if w == 2 else 'Холодный склад')
    body = sec(g, u, s, w) + t(80, 110, 'ВАШ БАЛКОН В ЯНВАРЕ', 26, BW, weight=600) + head(title, 225, BA, 56) + temps(g, u)
    body += booklet(390, 325, BW, 'Балкон без', 'сюрпризов')
    page('b' + ''.join(map(str, k)), BB, body)

html = ('<!doctype html><meta charset="utf-8">' + fonts_style() +
        '<style>@page{size:1280px 720px;margin:0}body{margin:0}svg{display:block;break-after:page}'
        '*{-webkit-print-color-adjust:exact}</style>' + ''.join(s for _, s in pages))
src, pdf = os.path.join(here, '_cards.html'), os.path.join(here, '_cards.pdf')
open(src, 'w', encoding='utf-8').write(html)
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                '--virtual-time-budget=20000', '--print-to-pdf=' + pdf, 'file:///' + src.replace('\\', '/')], capture_output=True, timeout=300)
doc = fitz.open(pdf)
assert doc.page_count == len(pages), (doc.page_count, len(pages))
os.makedirs(os.path.join(here, 'cards2'), exist_ok=True)
for (name, _), pg in zip(pages, doc):
    z = 1280 / pg.rect.width
    pg.get_pixmap(matrix=fitz.Matrix(z, z)).save(os.path.join(here, 'cards2', name + '.jpg'), jpg_quality=90)
doc.close()
os.remove(src)
os.remove(pdf)
print(len(pages))
