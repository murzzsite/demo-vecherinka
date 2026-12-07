"""Карточки ботов: иллюстрация справа, крупный текст слева. python cards3.py <папка с иллюстрациями>"""
import base64, io, itertools, os, subprocess, sys
import fitz
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'guide-generator'))
from fontsinline import fonts_style

src = sys.argv[1]
WI, WA, WV = '#25163a', '#ff5a45', '#7a4bff'
BI, BA, BW = '#12283a', '#1f6fb5', '#e0761a'
ids = [903, 904] + list(range(911, 918)) + list(range(921, 933))
art, bg = {}, {}
for n in ids:
    im = Image.open(os.path.join(src, f'{n}.png')).convert('RGB').resize((720, 720), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=90)
    art[n] = base64.b64encode(buf.getvalue()).decode()
    px = [im.getpixel((x, y)) for x in range(4, 20) for y in range(4, 700, 8)]
    px.sort(key=sum, reverse=True)
    bg[n] = '#%02x%02x%02x' % px[len(px) // 4]


def t(x, y, s, size, fill, display=False, weight=400, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-family="{"Unbounded" if display else "Onest"}" font-weight="{800 if display else weight}" '
            f'font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s}</text>')


def r(x, y, w, h, fill, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'


def pill(x, y, s, w, col):
    return r(x, y, w, 68, col, 34) + t(x + w / 2, y + 44, s, 28, '#ffffff', weight=600, anchor='middle')


names, svgs, used = [], [], set()


def page(name, n, body):
    # каждая картинка описана один раз, дальше переиспользуется
    names.append(name)
    first = n not in used
    used.add(n)
    svgs.append(f'<svg width="1280" height="720"><rect width="1280" height="720" fill="{bg[n]}"/>'
                f'<image x="560" y="0" width="720" height="720" href="data:image/jpeg;base64,{art[n]}"/>'
                f'<defs><linearGradient id="g{name}"><stop offset="0" stop-color="{bg[n]}"/><stop offset="1" stop-color="{bg[n]}" stop-opacity="0"/></linearGradient></defs>'
                f'<rect x="559" y="0" width="130" height="720" fill="url(#g{name})"/>{body}</svg>')


def minute(g, f, d, h):
    return (1110, 1170, 1230)[h] + max(10, (40, 70, 30)[g] - (15 if f else 0) - (10 if d == 2 else 0))


mm = lambda m: '%02d:%02d' % (m // 60, m % 60)
DANGER = (903, 916, 917)

page('w', 904, t(70, 270, 'Во сколько', 58, WI, True) + t(70, 350, 'уснёт ваш', 58, WI, True) + t(70, 430, 'зал?', 58, WA, True)
     + pill(70, 500, '4 вопроса', 240, WA))
for n in (1, 2, 3):
    for k in itertools.product(*[range(3), range(2), range(3)][:n]):
        vals = [minute(*q) for q in itertools.product(*[[k[i]] if i < n else range((3, 2, 3, 3)[i]) for i in range(4)])]
        img = (911, 912, 913)[k[0]] if n == 1 else (914, 915)[k[1]] if n == 2 else DANGER[k[2]]
        body = t(70, 250, 'телефоны достанут', 32, WI) + t(66, 350, mm(min(vals)) + '–' + mm(max(vals)), 54, WA, True)
        body += ''.join(r(70 + i * 84, 430, 70, 12, WV if i < n else '#d9c8e6', 6) for i in range(4))
        body += t(70, 492, 'уточняю вашу минуту', 26, WI)
        page('ws' + ''.join(map(str, k)), img, body)
for k in itertools.product(range(3), range(2), range(3), range(3)):
    body = (t(70, 210, 'ваша минута', 34, WI) + t(64, 360, mm(minute(*k)), 112, WA, True) + t(70, 430, 'в зале достают', 34, WI)
            + t(70, 476, 'телефоны', 34, WI) + pill(70, 560, 'внутри подарок: гайд', 340, WV))
    page('w' + ''.join(map(str, k)), DANGER[k[2]], body)


def head(title, y, col, size):
    lines = ['']
    for word in title.split():
        if lines[-1] and len(lines[-1]) + len(word) > 11:
            lines.append(word)
        else:
            lines[-1] = (lines[-1] + ' ' + word).strip()
    return ''.join(t(66, y + i * (size + 20), s, size, col, True) for i, s in enumerate(lines))


page('b', 921, head('Что будет с ним в январе?', 260, BI, 48) + pill(70, 540, '4 вопроса', 240, BA))
for n in (1, 2, 3):
    for k in itertools.product(*[range(3), range(2), range(3)][:n]):
        if n == 1:
            img, title = (922, 923, 924)[k[0]], ('Стёкла холодные', 'Окна тёплые', 'Пока это улица')[k[0]]
        elif n == 2:
            img, title = (925, 926)[k[1]], ('Бетон голый', 'Утепление есть')[k[1]]
        else:
            img, title = (927, 928, 929)[k[2]], ('Сырость уже есть', 'Холод идёт в дом', 'Пока сухо')[k[2]]
        body = t(70, 190, 'ваш балкон', 32, BI) + head(title, 290, BA, 46)
        body += ''.join(r(70 + i * 84, 540, 70, 12, BW if i < n else '#c4d6e2', 6) for i in range(4))
        page('bs' + ''.join(map(str, k)), img, body)
for k in itertools.product(range(3), range(2), range(3), range(3)):
    g, u, s, w = k
    title = ('Снег на полу' if g == 2 else ('Лёд на стёклах' if g == 0 else 'Плесень в углах') if s == 0 else
             'Тянет в комнату' if s == 1 else 'Мокрые стёкла' if w == 1 else
             ('Работа в куртке' if g == 0 or not u else 'Слабые стыки') if w == 2 else 'Холодный склад')
    img = 924 if g == 2 else (922 if g == 0 else 927) if s == 0 else 928 if s == 1 else (930, 931, 932)[w]
    page('b' + ''.join(map(str, k)), img, t(70, 180, 'в январе будет', 32, BI) + head(title, 280, BA, 50) + pill(70, 560, 'внутри подарок: гайд', 340, BW))

os.makedirs(os.path.join(here, 'cards3'), exist_ok=True)
fonts = fonts_style()
h, pdf = os.path.join(src, '_c.html'), os.path.join(src, '_c.pdf')
for start in range(0, len(svgs), 20):  # порциями, иначе страница слишком тяжёлая
    open(h, 'w', encoding='utf-8').write('<!doctype html><meta charset="utf-8">' + fonts +
        '<style>@page{size:1280px 720px;margin:0}body{margin:0}svg{display:block;break-after:page}*{-webkit-print-color-adjust:exact}</style>'
        + ''.join(svgs[start:start + 20]))
    subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=20000', '--print-to-pdf=' + pdf, 'file:///' + h.replace('\\', '/')], capture_output=True, timeout=300)
    doc = fitz.open(pdf)
    chunk = names[start:start + 20]
    assert doc.page_count == len(chunk), (doc.page_count, len(chunk))
    for name, pg in zip(chunk, doc):
        z = 1280 / pg.rect.width
        pg.get_pixmap(matrix=fitz.Matrix(z, z)).save(os.path.join(here, 'cards3', name + '.jpg'), jpg_quality=86)
    doc.close()
    os.remove(pdf)
os.remove(h)
print(len(names))
