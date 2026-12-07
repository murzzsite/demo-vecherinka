"""Карточки результатов ботов-образцов. Ключ файла = ответы человека."""
import itertools, math, os
from PIL import Image, ImageDraw, ImageFont

S = 2  # рисуем крупнее и уменьшаем: ровные края
W, H = 1080 * S, 1080 * S
os.makedirs('cards', exist_ok=True)
F = lambda name, size: ImageFont.truetype('C:/Windows/Fonts/' + name, size * S)
INK, MUTED, PAPER = '#1d1a17', '#8b8278', '#fbf7f0'


def canvas():
    im = Image.new('RGB', (W, H), PAPER)
    return im, ImageDraw.Draw(im)


def text(d, x, y, s, font, fill=INK, anchor='la'):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def wrap(d, s, font, width):
    lines, cur = [], ''
    for word in s.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=font) > width * S and cur:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]


def save(im, name):
    im.resize((1080, 1080), Image.LANCZOS).save('cards/' + name, quality=90)


def box(d, a, **kw):
    d.rectangle([v * S for v in a], **kw)


def line(d, pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint='curve')


def dot(d, x, y, r, **kw):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], **kw)


mm = lambda m: '%02d:%02d' % (m // 60, m % 60)


def wedding(g, f, dg, h):
    accent = ('#a8323f', '#c4571c', '#2f5d8a')[dg]
    hot = (1110, 1170, 1230)[h]
    minute = hot + max(10, (40, 70, 30)[g] - (15 if f else 0) - (10 if dg == 2 else 0))
    im, d = canvas()
    text(d, 80, 80, 'ВАША МИНУТА', F('bahnschrift.ttf', 34), MUTED)
    text(d, 66, 120, mm(minute), F('georgiab.ttf', 300), accent)
    text(d, 80, 468, 'в зале достают телефоны', F('georgiai.ttf', 52))
    # кривая вечера 17:30-23:30
    x0, x1, base, top = 80, 1000, 860, 620
    X = lambda t: x0 + (t - 1050) / 360 * (x1 - x0)

    def level(t):
        up = 0.35 + 0.6 * math.exp(-((t - hot) / 70) ** 2)
        drop = 0.62 * math.exp(-((t - minute - 12) / 26) ** 2)
        return max(0.08, up - drop * (1 if t > minute - 25 else 0))

    pts = [(X(t), base - level(t) * (base - top)) for t in range(1050, 1411, 4)]
    d.polygon([(x * S, y * S) for x, y in [(x0, base)] + pts + [(x1, base)]], fill='#f0e8da')
    line(d, pts, INK, 5)
    mx, my = X(minute), base - level(minute) * (base - top)
    line(d, [(mx, my), (mx, base)], accent, 4)
    dot(d, mx, my, 17, fill=accent, outline=PAPER, width=6 * S)
    for t in range(1080, 1411, 60):
        text(d, X(t), base + 18, mm(t), F('bahnschrift.ttf', 28), MUTED, 'ma')
    text(d, x0, top - 40, 'настроение зала', F('segoeui.ttf', 28), MUTED)
    foot = ('Риск вечера: тост на двадцать минут', 'Риск вечера: конкурсы без предупреждения',
            'Риск вечера: «мы не танцуем»')[dg]
    box(d, [80, 940, 92, 1000], fill=accent)
    text(d, 118, 950, foot, F('segoeui.ttf', 38))
    save(im, 'w%d%d%d%d.jpg' % (g, f, dg, h))


def balcony(g, u, s, w):
    cold, warm, wet = '#2f6fb0', '#d9822b', '#6b7f3a'
    title = ('Снег на полу' if g == 2 else
             ('Лёд на раздвижках' if g == 0 else 'Плесень в углах') if s == 0 else
             'Тянет в комнату' if s == 1 else
             'Мокрые стёкла' if w == 1 else
             ('Работа в куртке' if g == 0 or not u else 'Слабое место в стыках') if w == 2 else
             'Холодный склад')
    accent = wet if (s == 0 and g == 1) else cold
    im, d = canvas()
    text(d, 80, 70, 'ВАШ БАЛКОН В ЯНВАРЕ', F('bahnschrift.ttf', 34), MUTED)
    size = 88
    while d.textlength(title, font=F('georgiab.ttf', size)) > 920 * S:
        size -= 4
    text(d, 76, 128, title, F('georgiab.ttf', size), accent)
    # разрез: комната слева, балкон посередине, улица справа
    box(d, [80, 300, 360, 880], fill='#f6e3c4')
    box(d, [730, 300, 1000, 880], fill='#dbe7f2')
    box(d, [360, 300, 730, 880], fill='#eef0ee')
    for y in (270, 880):
        box(d, [80, y, 760, y + 34], fill='#8f877d')
        if u:
            box(d, [360, y + (34 if y == 270 else -16), 730, y + (50 if y == 270 else 0)], fill=warm)
    box(d, [340, 304, 370, 880], fill='#b9b0a4')  # стена с дверью
    box(d, [340, 470, 370, 880], fill='#d8cfc0')
    if g < 2:
        box(d, [700, 640, 730, 880], fill='#b9b0a4')
        frame = '#7d8791' if g == 0 else '#ffffff'
        box(d, [704, 304, 726, 640], fill='#a9cbe6', outline=frame, width=(3 if g == 0 else 6) * S)
        for y in (415, 527):
            box(d, [704, y, 726, y + 8], fill=frame)
    else:
        box(d, [712, 700, 724, 880], fill='#7d8791')
    for i, (x, y) in enumerate(itertools.product((775, 855, 935), (360, 470, 580, 690, 800))):
        dot(d, x + (i % 2) * 22, y + (i % 3) * 14, 6, fill='#ffffff')
    if g == 2:
        for x in range(390, 710, 46):
            dot(d, x, 870, 24, fill='#ffffff')
    elif s == 0:
        for i, y in enumerate(range(340, 640, 42)):
            dot(d, 688 - (i % 3) * 8, y, 9, fill=cold)
        for x, y, r in ((384, 862, 26), (412, 872, 17), (706, 866, 22), (680, 874, 14), (386, 322, 20)):
            dot(d, x, y, r, fill=wet)
    elif s == 1:
        for y in (660, 750, 840):
            pts = [(x, y + math.sin(x / 26) * 11) for x in range(700, 190, -10)]
            line(d, pts, cold, 7)
            line(d, [(212, y - 18), (186, y + math.sin(190 / 26) * 11), (214, y + 20)], cold, 7)
    if w == 0:
        for a in ([420, 760, 520, 878], [525, 800, 625, 878], [440, 690, 515, 758]):
            box(d, a, fill='#c9a06a', outline=INK, width=3 * S)
    elif w == 1:
        line(d, [(390, 520), (690, 520)], INK, 4)
        for x, c, hh in ((410, '#a8323f', 150), (500, '#ffffff', 110), (585, '#2f5d8a', 170)):
            box(d, [x, 522, x + 66, 522 + hh], fill=c)
    else:
        box(d, [455, 720, 660, 742], fill=INK)
        for x in (475, 630):
            box(d, [x, 742, x + 12, 880], fill=INK)
        box(d, [520, 620, 610, 700], fill='#444a52')
    for x, label, t in ((220, 'комната', '+22°'), (545, 'балкон', ('0°', '+12°', '−18°')[g] if not (g == 1 and u) else '+16°'),
                        (865, 'улица', '−18°')):
        text(d, x, 940, t, F('georgiab.ttf', 54), INK, 'ma')
        text(d, x, 1008, label, F('segoeui.ttf', 30), MUTED, 'ma')
    save(im, 'b%d%d%d%d.jpg' % (g, u, s, w))


def cover(name, kicker, big, small, accent):
    im, d = canvas()
    text(d, 80, 90, kicker, F('bahnschrift.ttf', 34), MUTED)
    y = 300
    for ln in big.split('\n'):
        text(d, 76, y, ln, F('georgiab.ttf', 128), INK)
        y += 160
    box(d, [80, y + 40, 260, y + 54], fill=accent)
    text(d, 80, y + 100, small, F('georgiai.ttf', 52), MUTED)
    save(im, name)


for k in itertools.product(range(3), range(2), range(3), range(3)):
    wedding(*k)
    balcony(*k)
cover('w.jpg', 'ПРОГНОЗ ДЛЯ СВАДЬБЫ', 'Во сколько\nуснёт ваш\nзал?', 'четыре вопроса', '#a8323f')
cover('b.jpg', 'ПРОГНОЗ ДЛЯ БАЛКОНА', 'Что будет\nс ним\nв январе?', 'четыре вопроса', '#2f6fb0')
print(len(os.listdir('cards')))
