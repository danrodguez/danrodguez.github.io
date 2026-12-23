"""Capturas y gráfico destacado de Comemos para Google Play, en 9 idiomas.

Entrada: pantallas de ScreensTest (STORE_LANG=<idioma>) en <pantallas>/<idioma>/ y los platos en <pantallas>/platos.png.
Uso: python3 capturas.py <pantallas> <repo de Comemos> [idiomas]
"""
import base64, io, json, pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image

SHOTS, REPO = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
OUT = pathlib.Path(__file__).resolve().parent.parent
TMP = pathlib.Path(tempfile.mkdtemp())
DIRS = {'es': 'es', 'en': 'en', 'pt': 'pt', 'fr': 'fr', 'de': 'de', 'it': 'it', 'nl': 'nl', 'tr': 'tr', 'id': 'id'}
LANGS = sys.argv[3:] or list(DIRS)

NAVY, COBALT, YELLOW, TOMATO, GREEN, SKY = '#14286B', '#1F3FBF', '#FFD23F', '#C2334D', '#1F8A5B', '#A9C1EB'

# pantalla, fondo, texto, plato, giro de la pieza
LOOK = [
    ('1_semana', COBALT, '#FFFFFF', 10, -2),
    ('7_compra', YELLOW, NAVY, 25, 2),
    ('4_elegir', TOMATO, '#FFFFFF', 53, -2),
    ('3_plato', GREEN, '#FFFFFF', 0, 2),
    ('8_gustos', SKY, NAVY, 14, -2),
    ('9_compartir', NAVY, '#FFFFFF', 26, 2),
]

COPY = {
    'es': [('La semana entera,<br>en un toque', 'Comidas y cenas variadas'), ('La compra,<br>ya sumada', 'Por pasillos y para los que sois'),
           ('¿No apetece?<br>Se cambia', 'Tú mandas en el menú'), ('57 recetas fáciles<br>y las tuyas', 'Con ingredientes y pasos'),
           ('Sin lo que<br>no coméis', 'Carne, cerdo, pescado o lo que sea'), ('El mismo menú<br>para toda la casa', 'Un código y lo veis todos')],
    'en': [('The whole week<br>in one tap', 'Varied lunches and dinners'), ('Your groceries,<br>added up', 'By aisle and for all of you'),
           ('Not in the mood?<br>Swap it', 'You have the last word'), ('57 easy recipes,<br>plus your own', 'With ingredients and steps'),
           ('Without what<br>you don’t eat', 'Meat, pork, fish or anything else'), ('One menu for<br>the whole family', 'Share a code and you all see it')],
    'pt': [('A semana inteira<br>em um toque', 'Almoços e jantares variados'), ('As compras,<br>já somadas', 'Por corredor e para todos da casa'),
           ('Não deu vontade?<br>É só trocar', 'Quem manda no cardápio é você'), ('57 receitas fáceis<br>e as suas', 'Com ingredientes e passos'),
           ('Sem o que<br>vocês não comem', 'Carne, porco, peixe ou o que for'), ('Um só cardápio<br>para toda a casa', 'Um código e todos veem')],
    'fr': [('Toute la semaine<br>en un geste', 'Des repas variés, midi et soir'), ('Les courses,<br>déjà calculées', 'Par rayon et pour toute la maison'),
           ('Pas envie ?<br>On change', 'Le dernier mot est à vous'), ('57 recettes simples<br>et les vôtres', 'Avec ingrédients et étapes'),
           ('Sans ce que vous<br>ne mangez pas', 'Viande, porc, poisson ou autre'), ('Un seul menu pour<br>toute la famille', 'Un code et tout le monde le voit')],
    'de': [('Die ganze Woche<br>mit einem Tipp', 'Mittag- und Abendessen, immer anders'), ('Der Einkauf, schon<br>zusammengerechnet', 'Nach Regalen und für euch alle'),
           ('Keine Lust drauf?<br>Tausch es', 'Du entscheidest, was es gibt'), ('57 einfache Rezepte<br>und deine eigenen', 'Mit Zutaten und Schritten'),
           ('Ohne das, was<br>ihr nicht esst', 'Fleisch, Schwein, Fisch oder anderes'), ('Ein Essensplan<br>für alle zu Hause', 'Ein Code, und alle sehen ihn')],
    'it': [('Tutta la settimana<br>in un tocco', 'Pranzi e cene sempre vari'), ('La spesa,<br>già sommata', 'Per reparto e per quanti siete'),
           ('Non ti va?<br>Si cambia', 'Sul menù decidi tu'), ('57 ricette facili<br>e le tue', 'Con ingredienti e passaggi'),
           ('Senza quello che<br>non mangiate', 'Carne, maiale, pesce o altro'), ('Un solo menù<br>per tutta la casa', 'Un codice e lo vedete tutti')],
    'nl': [('De hele week<br>met één tik', 'Gevarieerde lunches en diners'), ('Je boodschappen,<br>al opgeteld', 'Per schap en voor iedereen thuis'),
           ('Geen zin in?<br>Kies iets anders', 'Jij bepaalt wat er komt'), ('57 makkelijke recepten<br>en die van jou', 'Met ingrediënten en stappen'),
           ('Zonder wat jullie<br>niet eten', 'Vlees, varken, vis of iets anders'), ('Eén menu voor<br>het hele gezin', 'Eén code en iedereen ziet het')],
    'tr': [('Tek dokunuşla<br>bütün hafta', 'Çeşitli öğle ve akşam yemekleri'), ('Alışveriş listesi<br>toplanmış hazır', 'Reyonlara ve kişi sayınıza göre'),
           ('Canın çekmedi mi?<br>Değiştir', 'Menüde son söz senin'), ('57 kolay tarif<br>ve seninkiler', 'Malzemeleri ve adımlarıyla'),
           ('Yemediğiniz şeyler<br>olmadan', 'Et, domuz, balık ya da başkası'), ('Bütün aileye<br>tek menü', 'Bir kod, herkes görür')],
    'id': [('Seminggu penuh<br>satu ketukan', 'Makan siang dan malam bervariasi'), ('Daftar belanja<br>sudah dijumlah', 'Per lorong, sesuai jumlah orang'),
           ('Lagi tidak ingin?<br>Ganti saja', 'Kamu yang menentukan menu'), ('57 resep mudah<br>dan resepmu', 'Dengan bahan dan langkah'),
           ('Tanpa yang tidak<br>kalian makan', 'Daging, babi, ikan, atau lainnya'), ('Satu menu untuk<br>seisi rumah', 'Satu kode, semua melihatnya')],
}
HERO = {'es': 'Menú semanal y lista<br>de la compra', 'en': 'Weekly menu and<br>grocery list', 'pt': 'Cardápio semanal e<br>lista de compras',
        'fr': 'Menu de la semaine et<br>liste de courses', 'de': 'Essensplan und<br>Einkaufsliste', 'it': 'Menù settimanale e<br>lista della spesa',
        'nl': 'Weekmenu en<br>boodschappenlijst', 'tr': 'Haftalık menü ve<br>alışveriş listesi', 'id': 'Menu mingguan dan<br>daftar belanja'}


def uri(im, fmt='PNG'):
    b = io.BytesIO(); im.save(b, fmt); return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()


def font(w):
    return 'data:font/ttf;base64,' + base64.b64encode((REPO / f'iosApp/Menu/display-{w}.ttf').read_bytes()).decode()


CSS = ''.join(f'@font-face{{font-family:G;font-weight:{w};src:url({font(w)})}}' for w in (600, 800)) + '*{margin:0;padding:0;box-sizing:border-box}'
PLATES = Image.open(SHOTS / 'platos.png').convert('RGB')


def plate(n):
    s = PLATES.width // 4
    im = PLATES.crop((n % 4 * s, n // 4 * s, n % 4 * s + s, n // 4 * s + s)).resize((440, 440), Image.LANCZOS)
    y, x = np.ogrid[:440, :440]
    d = np.sqrt((x - 219.5) ** 2 + (y - 219.5) ** 2)
    im = im.convert('RGBA'); a = np.array(im); a[..., 3] = np.clip(213 - d, 0, 1) * 255
    return Image.fromarray(a)


def cards(im):
    """Tarjetas blancas de la pantalla, de arriba abajo."""
    a = np.asarray(im)[:, 72:78].astype(int)
    white = (a > 250).all(axis=(1, 2)); out, start = [], None
    for y, w in enumerate(list(white) + [False]):
        if w and start is None: start = y
        if not w and start is not None:
            if y - start > 90: out.append((start, y))
            start = None
    return out


def edge(im, y):
    row = (np.asarray(im)[y].astype(int) > 250).all(axis=1); xs = np.flatnonzero(row[:im.width])
    return int(xs[0]), int(xs[-1]) + 1


def piece(name, im):
    a = np.asarray(im).astype(int)
    if name == '1_semana':
        yellow = (abs(a - [255, 210, 63]).sum(axis=2) < 12)
        ys = np.flatnonzero(yellow[:2200].sum(axis=1) > 400); xs = np.flatnonzero(yellow[ys[0] + 20:ys[-1] - 20].any(axis=0))
        return im.crop((xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)), (ys[0] + ys[-1]) / 2
    c = cards(im)
    if name == '7_compra':
        y0, y1 = max(c[:3], key=lambda r: r[1] - r[0])
        y1 = min(y1, y0 + 645)
    elif name == '4_elegir':
        y0, y1 = [r for r in c if r[1] - r[0] > 150][-6]
    elif name == '3_plato':
        y0, y1 = c[-1]
    elif name == '8_gustos':
        y0, y1 = c[1]
    else:
        y0, y1 = c[0]
    x0, x1 = edge(im, y0 + 14)
    return im.crop((x0, y0, x1, y1)), (y0 + y1) / 2


def grid(bg, size):
    line = 'rgba(20,40,107,.10)' if bg in (YELLOW, SKY) else 'rgba(255,255,255,.10)'
    return f'background-color:{bg};background-image:linear-gradient({line} 4px,transparent 4px),linear-gradient(90deg,{line} 4px,transparent 4px);background-size:{size}px {size}px'


FIT = """<script>document.fonts.load('800 50px G').then(()=>document.fonts.load('600 50px G')).then(()=>{for(const e of document.querySelectorAll('[data-fit]')){
let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>+e.dataset.fit&&f>30){f-=2;e.style.fontSize=f+'px'}}document.body.dataset.ready=1})</script>"""
jobs = []


def page(name, w, h, body, out):
    p = TMP / f'{name}.html'
    p.write_text(f'<!doctype html><meta charset=utf-8><style>{CSS}body{{width:{w}px;height:{h}px;overflow:hidden;position:relative;font-family:G}}</style><body>{body}{FIT}')
    jobs.append([str(p), str(out), w, h])


def screen(lang, name):
    return Image.open(SHOTS / lang / f'{name}.png').convert('RGB')


for lang in LANGS:
    (OUT / DIRS[lang]).mkdir(exist_ok=True)
    for i, (name, bg, ink, dish, tilt) in enumerate(LOOK):
        im = screen(lang, name); title, sub = COPY[lang][i]
        pop, center = piece(name, im)
        w, x, y = 900, 90, 590
        tall = 1000 * pop.height / pop.width
        lift = min(y + 42 + center * 868 / im.width - tall / 2, 1920 - 90 - tall)
        page(f'{lang}{i}', 1080, 1920, f"""<div style='position:absolute;inset:0;{grid(bg, 216)}'></div>
<div style='position:absolute;left:72px;top:92px;color:{ink}'>
<div data-fit=936 style='font-weight:800;font-size:124px;line-height:1.02;letter-spacing:-2px;white-space:nowrap;width:936px'>{title}</div>
<div data-fit=780 style='font-weight:600;font-size:50px;margin-top:26px;white-space:nowrap;width:780px'>{sub}</div></div>
<div style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:1400px;border-radius:72px 72px 0 0;background:#0A1433;padding:16px 16px 0'>
<div style='border-radius:56px 56px 0 0;overflow:hidden;height:100%;background:#DCE8FA;padding-top:26px'><img src='{uri(im.crop((0, 0, im.width, min(im.height, 1900))))}' style='width:100%;display:block'></div></div>
<img src='{uri(plate(dish))}' style='position:absolute;right:-80px;top:346px;width:290px;filter:drop-shadow(0 14px 18px rgba(10,20,51,.35))'>
<img src='{uri(pop)}' style='position:absolute;left:40px;width:1000px;top:{lift:.0f}px;transform:rotate({tilt}deg);border-radius:10px;border:5px solid {COBALT if name != '1_semana' else '#14286B'};box-shadow:0 26px 50px rgba(10,20,51,.45)'>""",
             OUT / DIRS[lang] / f'captura-{i + 1}.png')
    wall = ''.join(f"<div style='position:absolute;left:{560 + c * 166}px;top:{1 + r * 166}px;width:166px;height:166px;background:{[COBALT, YELLOW, '#FFFFFF'][(c + r * 2) % 3]};border:2px solid {NAVY}22'><img src='{uri(plate(n))}' style='width:140px;position:absolute;left:11px;top:11px'></div>"
                   for (c, r), n in zip([(c, r) for r in range(3) for c in range(3)], [10, 25, 14, 0, 53, 26, 11, 45, 13]))
    icon = Image.open(OUT / 'icono-512.png').convert('RGB')
    page(f'{lang}g', 1024, 500, f"""<div style='position:absolute;inset:0;{grid('#DCE8FA', 166)}'></div>{wall}
<div style='position:absolute;left:52px;top:96px;color:{NAVY}'><div style='display:flex;align-items:center;gap:22px'><img src='{uri(icon)}' style='width:112px;border-radius:26px'>
<span style='font-weight:800;font-size:78px;letter-spacing:-2px'>Comemos</span></div>
<div data-fit=470 style='margin-top:40px;width:470px;font-weight:600;font-size:48px;line-height:1.12;white-space:nowrap'>{HERO[lang]}</div></div>""", OUT / DIRS[lang] / 'grafico-destacado.png')

(TMP / 'jobs.json').write_text(json.dumps(jobs))
subprocess.run(['node', '-e', f"""const{{chromium}}=require('playwright');const jobs=require('{TMP}/jobs.json');(async()=>{{const b=await chromium.launch();
await Promise.all([0,1,2,3].map(async k=>{{const p=await b.newPage();for(let i=k;i<jobs.length;i+=4){{const[h,o,w,t]=jobs[i];await p.setViewportSize({{width:w,height:t}});await p.goto('file://'+h);
await p.waitForSelector('body[data-ready]');await p.screenshot({{path:o}})}}}}));await b.close()}})()"""], check=True)
for _, o, w, h in jobs:
    im = Image.open(o).convert('RGB'); assert im.size == (w, h); im.save(o, optimize=True)
print(len(jobs), 'imágenes')
