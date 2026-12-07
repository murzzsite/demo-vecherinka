exec(open('make_cards.py', encoding='utf-8').read().split("for k in itertools.product(range(3), range(2)")[0])

def minute(g, f, d, h):
    return (1110, 1170, 1230)[h] + max(10, (40, 70, 30)[g] - (15 if f else 0) - (10 if d == 2 else 0))

def wstep(p):
    n = len(p)
    opts = [range(3), range(2), range(3), range(3)]
    all_ = [minute(*k) for k in itertools.product(*[[p[i]] if i < n else opts[i] for i in range(4)])]
    lo, hi = min(all_), max(all_)
    accent = '#a8323f'
    im, d = canvas()
    text(d, 80, 90, 'ПРОГНОЗ УТОЧНЯЕТСЯ', F('bahnschrift.ttf', 34), MUTED)
    text(d, 80, 230, 'телефоны достанут', F('georgiai.ttf', 52))
    text(d, 72, 320, mm(lo) + '–' + mm(hi), F('georgiab.ttf', 148), accent)
    X = lambda t: 80 + (t - 1080) / 300 * 920
    box(d, [80, 660, 1000, 700], fill='#ece4d6')
    box(d, [X(lo), 660, X(hi), 700], fill=accent)
    for t in range(1080, 1381, 60):
        text(d, X(t), 720, mm(t), F('bahnschrift.ttf', 30), MUTED, 'ma')
    for i in range(4):
        dot(d, 100 + i * 66, 940, 20, fill=accent if i < n else '#ece4d6')
    text(d, 370, 920, 'ещё %d, и назову минуту' % (4 - n) if n < 3 else 'последний вопрос, и назову минуту', F('segoeui.ttf', 34), MUTED)
    save(im, 'ws' + ''.join(map(str, p)) + '.jpg')

src = open('make_cards.py', encoding='utf-8').read()
body = src[src.index('def balcony('):src.index('def cover(')]
body = body.replace('def balcony(g, u, s, w):', 'def bstep(p):\n    g, u, s = (list(p) + [None, None])[:3]\n    w = None', 1)
a = body.index('    title = ('); b = body.index('    accent = wet')
body = body[:a] + """    title = (('Стёкла холодные', 'Окна тёплые', 'Пока это улица')[g] if u is None else
             ('Бетон голый', 'Утепление есть')[u] if s is None else
             ('Сырость уже есть', 'Холод идёт в дом', 'Пока сухо')[s])
""" + body[b:]
body = body.replace("'ВАШ БАЛКОН В ЯНВАРЕ'", "'СОБИРАЕМ ВАШ БАЛКОН · %d ИЗ 4' % len(p)")
body = body.replace('    else:\n        box(d, [455, 720', '    elif w == 2:\n        box(d, [455, 720')
body = body.replace("'b%d%d%d%d.jpg' % (g, u, s, w)", "'bs' + ''.join(map(str, p)) + '.jpg'")
exec(body)
for n in (1, 2, 3):
    for p in itertools.product(*[range(3), range(2), range(3)][:n]):
        wstep(p); bstep(p)
print(len([f for f in os.listdir('cards') if f[1] == 's']))
