"""Capturas y gráfico destacado para Google Play de Caduca, Cumple, Desaparecidos, Inventario, Mascotas, Turnos y Wifi.

Entrada: pantallas de ScreensTest (STORE_LANG=es|en) en <trabajo>/<Repo>/app/build/screenshots/store/<idioma>/.
Uso: python3 capturas.py <trabajo> [apps separadas por comas] [cartas]
Con «iphone» escribe las de la App Store (store/<app>/{es,en}/iphone-N.png e ipad-N.png) con APPS_IOS: solo pantallas que
existen en iPhone. Las pantallas i_* y p_* salen de store/tools/pantallas_iphone.py, que las añade a una copia de ScreensTest.
Las fotos de ejemplo están en store/tools/fotos (variable STORE_PHOTOS de ScreensTest).
Con «cartas» solo escribe las tarjetas que encuentra en cada pantalla, para elegir la que se agranda.
"""
import base64, io, json, pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image

WORK = pathlib.Path(sys.argv[1])
STORE = pathlib.Path(__file__).resolve().parent.parent
TMP = pathlib.Path(tempfile.mkdtemp())

# pantalla, desde qué píxel se ve, tarjeta que se agranda (número, (tarjeta, desde, hasta) o filas por idioma), fondo, texto, giro, títulos
APPS = {
    'caduca': dict(repo='Caduca', name='Caduca', font='Caduca', dark='#17352A', motif='rayas', hero=('Que no caduque<br>nada más', 'Nothing goes off<br>unnoticed'), shots=[
        ('1_inicio', 0, 0, '#F08A4B', '#17352A', -2, ('Que no caduque<br>nada más', 'Comida, medicinas y papeles'), ('Nothing goes off<br>unnoticed', 'Food, medicines and documents')),
        ('3_nuevo_escaner', 0, (0, 0, 446), '#1F5A43', '#FFFFFF', 2, ('Escanea<br>y listo', 'El nombre se rellena solo'), ('Scan it<br>and done', 'The name fills itself in')),
        ('4_compra', 0, 0, '#FFD166', '#17352A', -2, ('La compra,<br>con sus ofertas', 'Por tienda y con el precio'), ('Your shopping,<br>with the offers', 'By shop and with prices')),
        ('4_cupones', 0, 0, '#B8412F', '#FFFFFF', 2, ('Cupones que<br>sí se usan', 'Te avisamos el día antes'), ('Coupons you<br>actually use', 'A reminder the day before')),
        ('4_historial', 0, 0, '#A9DCC3', '#17352A', -2, ('Lo que usas<br>y lo que tiras', 'Mes a mes, con su precio'), ('What you use<br>and what you bin', 'Month by month, with its cost')),
    ]),
    'cumple': dict(repo='Cumple', name='Cumple', font='Cumple', dark='#241A3A', motif='confeti', hero=('Ni un cumpleaños<br>sin felicitar', 'Never miss<br>a birthday'), shots=[
        ('t_inicio', 0, 0, '#E0457B', '#FFFFFF', -2, ('Ni un cumpleaños<br>sin felicitar', 'Con aviso y cuenta atrás'), ('Never miss<br>a birthday', 'With a reminder and countdown')),
        ('3_persona', 0, 1, '#FFC53D', '#241A3A', 2, ('El regalo,<br>pensado a tiempo', 'Ideas, gustos y presupuesto'), ('The right gift,<br>in good time', 'Ideas, tastes and budget')),
        ('8_mensaje', 0, {'es': (898, 1330), 'en': (1000, 1432)}, '#6B4EE6', '#FFFFFF', -2, ('Felicita<br>con un toque', 'Mensajes listos para enviar'), ('Send wishes<br>in one tap', 'Messages ready to send')),
        ('t_importar', 0, {'es': (574, 1154), 'en': (502, 1082)}, '#A8DDF5', '#241A3A', 2, ('Trae las fechas<br>de tu agenda', 'Sin escribirlas una a una'), ('Bring the dates<br>from your contacts', 'No typing them one by one')),
        ('9_resumen', 0, 2, '#241A3A', '#FFFFFF', -2, ('Tu año<br>en cumpleaños', 'Regalos y números redondos'), ('Your year<br>in birthdays', 'Gifts and big milestones')),
    ]),
    'desaparecidos': dict(repo='Desaparecidos', name='Desaparecidos', font='Desaparecidos', dark='#1B2A3A', motif='cartel', hero=('Más ojos para<br>encontrarlos', 'More eyes to<br>find them'), shots=[
        ('t_inicio', 0, 0, '#F5C244', '#1B2A3A', -2, ('Más ojos para<br>encontrarlos', 'Personas y mascotas cerca de ti'), ('More eyes to<br>find them', 'People and pets near you')),
        ('t_aviso', 0, -1, '#C8372F', '#FFFFFF', 2, ('¿Lo has visto?<br>Avisa al momento', 'Le llega a quien lo busca'), ('Seen them?<br>Say so right away', 'It goes to whoever is looking')),
        ('t_recorrido', 0, {'es': (4654, 5614), 'en': (4582, 5542)}, '#1B2A3A', '#FFFFFF', -2, ('Cada pista,<br>en el mapa', 'Solo lo ve quien publicó el aviso'), ('Every sighting<br>on the map', 'Only whoever posted it can see it')),
        ('t_publicar', 0, 0, '#2F6F8F', '#FFFFFF', 2, ('Publica un aviso<br>en cuatro pasos', 'Con cartel y código QR'), ('Post a notice<br>in four steps', 'With a poster and QR code')),
        ('t_mis_avisos', 0, 0, '#DDE3E8', '#1B2A3A', -2, ('Gratis<br>y sin anuncios', 'Revisamos los avisos de personas'), ('Free and<br>without ads', 'Notices about people are reviewed')),
    ]),
    'inventario': dict(repo='Inventario', name='Inventario', font='Inventario', dark='#1F344E', motif='plano', hero=('¿Dónde está?<br>En su sitio', 'Where is it?<br>Right here'), shots=[
        ('t_plano', 0, {'es': (900, 1792), 'en': (900, 1792)}, '#3B7DD8', '#FFFFFF', -2, ('¿Dónde está?<br>Se ilumina', 'En el plano de tu casa'), ('Where is it?<br>It lights up', 'On the plan of your home')),
        ('1_inicio', 0, 0, '#F5C244', '#1F344E', 2, ('Todo lo de casa<br>y lo que vale', 'Habitación por habitación'), ('Everything at home<br>and its value', 'Room by room')),
        ('t_habitacion', 0, 0, '#1F344E', '#FFFFFF', -2, ('Qué hay en<br>cada caja', 'Con etiquetas QR para pegar'), ('What’s in<br>every box', 'With QR labels to stick on')),
        ('t_cosa', 1500, {'es': (1136, 2074), 'en': (992, 1930)}, '#D9643A', '#FFFFFF', 2, ('La foto y el tique,<br>juntos', 'Y aviso si acaba la garantía'), ('Photo and receipt,<br>together', 'And a warranty reminder')),
        ('t_compartir', 0, 0, '#BFD7F5', '#1F344E', -2, ('Un inventario<br>para toda la casa', 'Un código y lo veis todos'), ('One inventory<br>for the household', 'One code and you all see it')),
    ]),
    'mascotas': dict(repo='Mascotas', name='Mascotas', font='Mascotas', dark='#2A2A5C', motif='bolas', hero=('Sus cuidados,<br>siempre a tiempo', 'Pet care,<br>right on time'), shots=[
        ('t_inicio', 0, 0, '#6A5AE0', '#FFFFFF', -2, ('Sus cuidados,<br>siempre a tiempo', 'Vacunas, pipetas y veterinario'), ('Pet care,<br>right on time', 'Vaccines, flea drops and vet')),
        ('t_ficha', 0, 0, '#FFA552', '#2A2A5C', 2, ('Toda su ficha<br>en el bolsillo', 'Y en PDF para el veterinario'), ('Their full profile<br>in your pocket', 'And as a PDF for the vet')),
        ('t_peso', 0, (0, 0, 1240), '#1F8A70', '#FFFFFF', -2, ('¿Está en<br>su peso?', 'La gráfica, con Premium'), ('Are they at<br>a good weight?', 'Chart included in Premium')),
        ('t_ficha', 1900, 1, '#FFD9E3', '#2A2A5C', 2, ('Que no falte<br>el pienso', 'Aviso una semana antes'), ('Never run out<br>of food', 'A reminder a week ahead')),
        ('12_compartir', 0, 0, '#2A2A5C', '#FFFFFF', -2, ('Toda la familia<br>al día', 'Un código y lo veis todos'), ('The whole family<br>up to date', 'One code and you all see it')),
    ]),
    'turnos': dict(repo='Turnos', name='Turnos', font='Turnos', dark='#14213D', motif='dias', hero=('Tu mes de turnos,<br>de un vistazo', 'Your month of shifts<br>at a glance'), shots=[
        ('1_inicio', 0, {'es': (1170, 2410), 'en': (1170, 2410)}, '#FFB627', '#14213D', -2, ('Tu mes de turnos,<br>de un vistazo', 'Mañanas, tardes, noches y libres'), ('Your month of shifts<br>at a glance', 'Mornings, afternoons, nights, off')),
        ('4_rotacion', 0, 1, '#3D5A80', '#FFFFFF', 2, ('Tu rotación<br>en un minuto', 'Con plantilla o día a día'), ('Your rotation<br>in a minute', 'From a template or day by day')),
        ('1_inicio_despertador', 0, 0, '#14213D', '#FFFFFF', -2, ('El despertador,<br>a su hora', 'Según el turno de mañana'), ('The alarm,<br>right on time', 'Set for tomorrow’s shift')),
        ('6_resumen', 0, -1, '#E76F51', '#FFFFFF', 2, ('Tus horas,<br>ya sumadas', 'Noches, festivos y horas extra'), ('Your hours,<br>added up', 'Nights, holidays and overtime')),
        ('7_calendario_enlace', 0, 1, '#A8DCD1', '#14213D', -2, ('Tus turnos en<br>Google Calendar', 'Y se actualizan solos'), ('Your shifts in<br>Google Calendar', 'And they update themselves')),
    ]),
    'wifi': dict(repo='TemporizadorWifi', name='Cobertura Wifi', font='Wifi', dark='#12324A', motif='ondas', hero=('¿Dónde falla<br>tu wifi?', 'Where does your<br>wifi fail?'), shots=[
        ('1_inicio', 0, 0, '#3DDC97', '#12324A', -2, ('¿Dónde falla<br>tu wifi?', 'Habitación por habitación'), ('Where does your<br>wifi fail?', 'Room by room')),
        ('2_midiendo', 0, 1, '#12324A', '#FFFFFF', 2, ('Mide en<br>15 segundos', 'Velocidad, latencia y señal'), ('Test it in<br>15 seconds', 'Speed, latency and signal')),
        ('3_plano', 0, 0, '#6C4BD8', '#FFFFFF', -2, ('El wifi, en el<br>plano de casa', 'Y dónde poner un repetidor'), ('Your wifi on<br>a home plan', 'And where to put a repeater')),
        ('3_habitacion_bandas', 0, 1, '#FFB627', '#12324A', 2, ('¿2,4 o 5 GHz?<br>Te lo decimos', 'En cada habitación'), ('2.4 or 5 GHz?<br>We tell you', 'In every room')),
        ('2_resultado', 0, -1, '#FF6B57', '#12324A', -2, ('Datos claros<br>para reclamar', 'Informe para tu compañía'), ('Clear figures<br>to complain with', 'A report for your provider')),
    ]),
}

# App Store: cambia solo las capturas que en iPhone son distintas (sin escáner, fotos, etiquetas QR, señal ni despertador)
IOS = {
    'desaparecidos': {
        1: ('t_aviso', 1040, {'es': (1967, 2333), 'en': (1895, 2261)}, '#C8372F', '#FFFFFF', 2, ('¿Lo has visto?<br>Avisa al momento', 'Le llega a quien lo busca'), ('Seen them?<br>Say so right away', 'It goes to whoever is looking')),
        2: ('t_recorrido', 1080, {'es': (1322, 2250), 'en': (1490, 2418)}, '#1B2A3A', '#FFFFFF', -2, ('Cada pista,<br>en el mapa', 'Solo lo ve quien publicó el aviso'), ('Every sighting<br>on the map', 'Only whoever posted it can see it'))},
    'caduca': {1: ('i_cenas', 0, 0, '#1F5A43', '#FFFFFF', 2, ('¿Qué ceno<br>hoy?', 'Con lo que caduca antes'), ('What’s for<br>dinner?', 'With what expires first'))},
    'inventario': {
        2: ('i_habitacion', 0, 0, '#1F344E', '#FFFFFF', -2, ('Qué hay en<br>cada caja', 'Sin tener que abrirla'), ('What’s in<br>every box', 'Without opening it')),
        3: ('i_ficha', 0, 0, '#D9643A', '#FFFFFF', 2, ('Precio y garantía,<br>a mano', 'Y aviso un mes antes'), ('Price and warranty<br>at hand', 'And a reminder a month ahead'))},
    'mascotas': {
        0: ('i_inicio', 0, 0, '#6A5AE0', '#FFFFFF', -2, ('Sus cuidados,<br>siempre a tiempo', 'Vacunas, pipetas y veterinario'), ('Pet care,<br>right on time', 'Vaccines, flea drops and vet')),
        1: ('i_ficha', 0, 0, '#FFA552', '#2A2A5C', 2, ('Toda su ficha<br>en el bolsillo', 'Chip, veterinario y alergias'), ('Their full profile<br>in your pocket', 'Chip, vet and allergies')),
        2: ('i_peso', 0, (0, 0, 1240), '#1F8A70', '#FFFFFF', -2, ('¿Está en<br>su peso?', 'La gráfica, con Premium'), ('Are they at<br>a good weight?', 'Chart included in Premium')),
        3: ('i_ficha', 1900, 1, '#FFD9E3', '#2A2A5C', 2, ('Que no falte<br>el pienso', 'Aviso una semana antes'), ('Never run out<br>of food', 'A reminder a week ahead'))},
    'turnos': {
        0: ('1_inicio', 0, {'es': (664, 1302), 'en': (664, 1302)}, '#FFB627', '#14213D', -2, ('Tu mes de turnos,<br>de un vistazo', 'Mañanas, tardes, noches y libres'), ('Your month of shifts<br>at a glance', 'Mornings, afternoons, nights, off')),
        3: ('6_resumen', 0, 0, '#E76F51', '#FFFFFF', 2, ('Tus horas,<br>ya sumadas', 'Noches, festivos y horas extra'), ('Your hours,<br>added up', 'Nights, holidays and overtime')),
        2: ('i_hoy', 0, 0, '#14213D', '#FFFFFF', -2, ('Tu día,<br>lo primero', 'Ficha y apunta las horas extra'), ('Your day<br>comes first', 'Clock in and log overtime')),
        4: ('i_calendario', 0, 1, '#A8DCD1', '#14213D', -2, ('Tus turnos en<br>tu calendario', 'Y se actualizan solos'), ('Your shifts in<br>your calendar', 'And they update themselves'))},
    'wifi': {
        0: ('i_inicio', 0, 0, '#3DDC97', '#12324A', -2, ('¿Dónde falla<br>tu wifi?', 'Habitación por habitación'), ('Where does your<br>wifi fail?', 'Room by room')),
        1: ('i_midiendo', 0, 1, '#12324A', '#FFFFFF', 2, ('Mide en<br>15 segundos', 'Velocidad y latencia'), ('Test it in<br>15 seconds', 'Speed and latency')),
        2: ('i_plano', 0, 0, '#6C4BD8', '#FFFFFF', -2, ('El wifi, en el<br>plano de casa', 'Y dónde poner un repetidor'), ('Your wifi on<br>a home plan', 'And where to put a repeater')),
        3: ('i_habitacion', 0, 1, '#FFB627', '#12324A', 2, ('Cada habitación,<br>con su nota', 'Y qué hacer para mejorarla'), ('Every room<br>gets a score', 'And how to improve it')),
        4: ('i_resultado', 0, -1, '#FF6B57', '#12324A', -2, ('¿Para qué<br>te da?', 'Series, videollamadas o juegos'), ('What is it<br>good for?', 'Series, video calls or games'))},
}
# el texto de debajo de la tarjeta nombra otra plataforma
IOS_CUT = {('wifi', 1)}
IPHONE = 'iphone' in sys.argv


def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def screen(app, lang, name):
    return Image.open(WORK / APPS[app]['repo'] / f'app/build/screenshots/store/{lang}/{name}.png').convert('RGB')


def cards(im):
    """Tarjetas (y0, y1) de arriba abajo: lo que ocupa el ancho de la pantalla con otro color que el fondo."""
    a = np.asarray(im).astype(int); bg = a[60, 10]
    side = np.abs(a - bg).sum(axis=2) > 6
    full = side[:, 90:1090].mean(axis=1) > .93
    full &= side[:, 72:76].all(axis=1)
    out, start = [], None
    for y, w in enumerate(list(full) + [False]):
        if w and start is None: start = y
        if not w and start is not None:
            if y - start > 110: out.append((start - 24, y + 24))
            start = None
    return out


def piece(im, which, lang):
    if isinstance(which, dict):
        y0, y1 = which[lang]; return im.crop((60, y0, im.width - 60, y1)), (y0 + y1) / 2
    cut = which if isinstance(which, tuple) else (which, 0, None)
    y0, y1 = cards(im)[cut[0]]
    if cut[2]: y1 = y0 + cut[2]
    y0 += cut[1]
    a = np.asarray(im).astype(int); bg = a[60, 10]
    mask = np.abs(a - bg).sum(axis=2) > 6
    rows = np.flatnonzero(mask[y0:y1, 300:800].mean(axis=1) > .9)
    y0, y1 = y0 + rows[0], y0 + rows[-1] + 1
    cols = np.flatnonzero(mask[y0 + 40:y1 - 40].mean(axis=0) > .9)
    return im.crop((cols[0], y0, cols[-1] + 1, y1)), (y0 + y1) / 2


def motif(kind, w, h, ink):
    line = '#000' if ink != '#FFFFFF' else '#fff'
    s = []
    if kind == 'rayas':
        s = [f'<path d="M{x} -20L{x - h * .6:.0f} {h + 20}" stroke="{line}" stroke-width="46"/>' for x in range(0, int(w * 2.2), 170)]
    elif kind == 'confeti':
        rng = np.random.default_rng(7)
        for x, y, r, k in zip(rng.uniform(0, w, 70), rng.uniform(0, h, 70), rng.uniform(0, 180, 70), range(70)):
            s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{[34, 20][k % 2]}" height="{[14, 20][k % 2]}" rx="{[4, 10][k % 2]}" fill="{line}" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/>')
    elif kind == 'cartel':
        s = [f'<rect x="{x}" y="{y}" width="230" height="310" fill="none" stroke="{line}" stroke-width="10" transform="rotate({r} {x} {y})"/>' for x, y, r in [(820, 40, 8), (-90, 420, -7), (900, 470, -5), (560, -190, 4), (60, 1000, 6), (860, 1100, 7)]]
    elif kind == 'plano':
        s = [f'<path d="M0 {y}H{w}" stroke="{line}" stroke-width="3"/>' for y in range(0, h, 90)] + [f'<path d="M{x} 0V{h}" stroke="{line}" stroke-width="3"/>' for x in range(0, w, 90)]
    elif kind == 'bolas':
        s = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{line}"/>' for x, y, r in [(980, 120, 230), (40, 620, 170), (1010, 760, 120), (120, 1500, 260), (700, 30, 60)]]
    elif kind == 'dias':
        s = [f'<rect x="{c * 180 + 14}" y="{r * 180 + 14}" width="152" height="152" rx="26" fill="{line}"/>' for r in range(h // 180 + 1) for c in range(w // 180 + 1) if (c + r * 6) % 7 not in (4, 5)]
    elif kind == 'ondas':
        s = [f'<circle cx="{w - 60}" cy="120" r="{r}" fill="none" stroke="{line}" stroke-width="44"/>' for r in range(120, 1900, 150)]
    return f'<svg style="position:absolute;inset:0;opacity:.07" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(s)}</svg>'


FIT = """<script>document.fonts.load('800 50px G').then(()=>document.fonts.load('600 50px G')).then(()=>{for(const e of document.querySelectorAll('[data-fit]')){
let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>+e.dataset.fit&&f>30){f-=2;e.style.fontSize=f+'px'}}document.body.dataset.ready=1})</script>"""
jobs = []


def page(css, w, h, body, out):
    p = TMP / f'{len(jobs)}.html'
    p.write_text(f'<!doctype html><meta charset=utf-8><style>{css}body{{width:{w}px;height:{h}px;overflow:hidden;position:relative;font-family:G}}</style><body>{body}{FIT}')
    out.parent.mkdir(parents=True, exist_ok=True); jobs.append([str(p), str(out), w, h])


def make(app):
    a = APPS[app]; out = STORE / app / 'play'
    font = lambda w: base64.b64encode((WORK / a['repo'] / f"iosApp/{a['font']}/display-{w}.ttf").read_bytes()).decode()
    css = ''.join(f'@font-face{{font-family:G;font-weight:{w};src:url(data:font/ttf;base64,{font(w)})}}' for w in (600, 800)) + '*{margin:0;padding:0;box-sizing:border-box}'
    for l, lang in enumerate(('es', 'en')):
        for i, (name, top, which, bg, ink, tilt, *copy) in enumerate(a['shots']):
            im = screen(app, lang, name); title, sub = copy[l]
            if top: im = im.crop((0, top, im.width, im.height))
            pop, center = piece(im, which, lang)
            tall = 1000 * pop.height / pop.width; y = 590
            lift = max(y + 120, min(y + 42 + center * 868 / im.width - tall / 2, 1920 - 70 - tall))
            paper = '#%02x%02x%02x' % im.getpixel((10, 60)); r = 1000 / pop.width
            page(css, 1080, 1920, f"""<div style='position:absolute;inset:0;background:{bg}'></div>{motif(a['motif'], 1080, 1920, ink)}
<div style='position:absolute;left:72px;top:96px;color:{ink}'>
<div data-fit=936 style='font-weight:800;font-size:128px;line-height:1.04;letter-spacing:-1px;white-space:nowrap;width:936px'>{title}</div>
<div data-fit=936 style='font-weight:600;font-size:52px;margin-top:28px;white-space:nowrap;width:936px'>{sub}</div></div>
<div style='position:absolute;left:90px;top:{y}px;width:900px;height:1400px;border-radius:72px 72px 0 0;background:#0B0F18;padding:16px 16px 0;box-shadow:0 0 60px rgba(0,0,0,.25)'>
<div style='border-radius:56px 56px 0 0;overflow:hidden;height:100%;background:{paper};padding-top:26px'><img src='{uri(im.crop((0, 0, im.width, min(im.height, 1900))))}' style='width:100%;display:block'></div></div>
<img src='{uri(pop)}' style='position:absolute;left:40px;width:1000px;top:{lift:.0f}px;transform:rotate({tilt}deg);border-radius:{RADIUS[app] * r:.0f}px;box-shadow:0 26px 60px rgba(8,12,24,.5),0 0 0 5px {a['dark']}'>""",
                 out / lang / f'captura-{i + 1}.png')
        name, top, which, bg, ink, *_ = a['shots'][0]; im = screen(app, lang, name); pop, _ = piece(im, which, lang)
        icon = Image.open(out / 'icono-512.png').convert('RGB')
        page(css, 1024, 500, f"""<div style='position:absolute;inset:0;background:{bg}'></div>{motif(a['motif'], 1024, 500, ink)}
<div style='position:absolute;left:592px;top:56px;width:390px;height:700px;border-radius:40px;background:#0B0F18;padding:9px;transform:rotate(5deg);box-shadow:0 20px 50px rgba(8,12,24,.4)'><div style='border-radius:32px;overflow:hidden;height:100%'><img src='{uri(im.crop((0, 0, im.width, min(im.height, 2200))))}' style='width:100%;display:block'></div></div>
<div style='position:absolute;left:52px;top:84px;color:{ink}'><div style='display:flex;align-items:center;gap:20px'><img src='{uri(icon)}' style='width:96px;border-radius:22px;box-shadow:0 0 0 4px {ink}'>
<span data-fit=380 style='font-weight:600;font-size:56px;white-space:nowrap;max-width:380px'>{a['name']}</span></div>
<div data-fit=500 style='margin-top:44px;width:500px;font-weight:800;font-size:72px;line-height:1.06;white-space:nowrap'>{a['hero'][l]}</div></div>""", out / lang / 'grafico-destacado.png')


def make_ios(app):
    """App Store: iPhone de 6,9" (1320 x 2868) e iPad de 13" (2048 x 2732)."""
    a = APPS[app]; shots = [IOS.get(app, {}).get(i, s) for i, s in enumerate(a['shots'])]
    font = lambda w: base64.b64encode((WORK / a['repo'] / f"iosApp/{a['font']}/display-{w}.ttf").read_bytes()).decode()
    css = ''.join(f'@font-face{{font-family:G;font-weight:{w};src:url(data:font/ttf;base64,{font(w)})}}' for w in (600, 800)) + '*{margin:0;padding:0;box-sizing:border-box}'
    for l, lang in enumerate(('es', 'en')):
        for i, (name, top, which, bg, ink, tilt, *copy) in enumerate(shots):
            im = screen(app, lang, name); title, sub = copy[l]
            if top: im = im.crop((0, top, im.width, im.height))
            pop, center = piece(im, which, lang)
            if (app, i) in IOS_CUT: im = im.crop((0, 0, im.width, int(center + pop.height / 2)))
            W, H, y, inner = 1320, 2868, 760, 1068
            tall = 1230 * pop.height / pop.width
            lift = max(y + 150, min(y + 50 + center * inner / im.width - tall / 2, H - 90 - tall))
            paper = '#%02x%02x%02x' % im.getpixel((10, 60)); r = 1230 / pop.width
            page(css, W, H, f"""<div style='position:absolute;inset:0;background:{bg}'></div>{motif(a['motif'], W, H, ink)}
<div style='position:absolute;left:88px;top:150px;color:{ink}'>
<div data-fit=1144 style='font-weight:800;font-size:158px;line-height:1.04;letter-spacing:-1px;white-space:nowrap;width:1144px'>{title}</div>
<div data-fit=1144 style='font-weight:600;font-size:64px;margin-top:34px;white-space:nowrap;width:1144px'>{sub}</div></div>
<div style='position:absolute;left:106px;top:{y}px;width:1108px;height:2300px;border-radius:96px 96px 0 0;background:#0B0F18;padding:20px 20px 0;box-shadow:0 0 70px rgba(0,0,0,.25)'>
<div style='border-radius:76px 76px 0 0;overflow:hidden;height:100%;background:{paper};padding-top:30px'><img src='{uri(im.crop((0, 0, im.width, min(im.height, 2500))))}' style='width:100%;display:block'></div></div>
<img src='{uri(pop)}' style='position:absolute;left:45px;width:1230px;top:{lift:.0f}px;transform:rotate({tilt}deg);border-radius:{RADIUS[app] * r:.0f}px;box-shadow:0 30px 70px rgba(8,12,24,.5),0 0 0 6px {a['dark']}'>""",
                 STORE / app / lang / f'iphone-{i + 1}.png')
        pads = (('p_1', shots[0], shots[0][6 + l]), ('p_2', shots[1], ('Y en modo<br>oscuro', 'El mismo inicio, de noche') if l == 0 else ('And in<br>dark mode', 'The same home, at night')))
        for i, (name, (_, _, _, bg, ink, *_), (title, sub)) in enumerate(pads):
            im = screen(app, lang, name); paper = '#%02x%02x%02x' % im.getpixel((10, 60)); W, H = 2048, 2732
            page(css, W, H, f"""<div style='position:absolute;inset:0;background:{bg}'></div>{motif(a['motif'], W, H, ink)}
<div style='position:absolute;left:150px;top:160px;color:{ink}'>
<div data-fit=1748 style='font-weight:800;font-size:220px;line-height:1.04;letter-spacing:-2px;white-space:nowrap;width:1748px'>{title}</div>
<div data-fit=1748 style='font-weight:600;font-size:92px;margin-top:40px;white-space:nowrap;width:1748px'>{sub}</div></div>
<div style='position:absolute;left:150px;top:900px;width:1748px;height:2400px;border-radius:80px 80px 0 0;background:#0B0F18;padding:36px 36px 0;box-shadow:0 0 90px rgba(0,0,0,.25)'>
<div style='border-radius:46px 46px 0 0;overflow:hidden;height:100%;background:{paper}'><img src='{uri(im)}' style='width:100%;display:block'></div></div>""",
                 STORE / app / lang / f'ipad-{i + 1}.png')


RADIUS = {'caduca': 14, 'cumple': 66, 'desaparecidos': 12, 'inventario': 12, 'mascotas': 72, 'turnos': 30, 'wifi': 60}
apps = sys.argv[2].split(',') if len(sys.argv) > 2 else list(APPS)
if 'cartas' in sys.argv:
    for app in apps:
        for lang in ('es', 'en'):
            for s in ([IOS.get(app, {}).get(i, s) for i, s in enumerate(APPS[app]['shots'])] if IPHONE else APPS[app]['shots']):
                im = screen(app, lang, s[0]); print(app, lang, s[0], im.size, [(p, q) for p, q in cards(im.crop((0, s[1], im.width, im.height)))])
    sys.exit()
for app in apps: (make_ios if IPHONE else make)(app)
(TMP / 'jobs.json').write_text(json.dumps(jobs))
subprocess.run(['node', '-e', f"""const{{chromium}}=require('playwright');const jobs=require('{TMP}/jobs.json');(async()=>{{const b=await chromium.launch();
await Promise.all([0,1,2,3].map(async k=>{{const p=await b.newPage();for(let i=k;i<jobs.length;i+=4){{const[h,o,w,t]=jobs[i];await p.setViewportSize({{width:w,height:t}});await p.goto('file://'+h);
await p.waitForSelector('body[data-ready]');await p.screenshot({{path:o}})}}}}));await b.close()}})()"""], check=True)
for _, o, w, h in jobs:
    im = Image.open(o).convert('RGB'); assert im.size == (w, h); im.save(o, optimize=True)
print(len(jobs), 'imágenes')
