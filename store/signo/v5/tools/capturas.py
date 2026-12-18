import base64, json, pathlib

D = pathlib.Path('/tmp/claude-0/sc')
FONTS = pathlib.Path('/home/user/Signo/iosApp/Fonts')
ICON = pathlib.Path('/home/user/danrodguez.github.io/store/signo/v5/icono-play-512.png')
OFF = json.loads((D / 'off.json').read_text())
LANGS = ['es', 'en', 'pt', 'fr', 'de', 'it', 'nl', 'tr', 'id']


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


CSS = '\n'.join(
    f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(data:font/ttf;base64,{b64(FONTS / n)})}}"
    for n, fam, w, st in [
        ('SignoSerif-600.ttf', 'Serif', 600, 'normal'),
        ('SignoSerif-500-italic.ttf', 'Serif', 500, 'italic'),
        ('SignoSans-500.ttf', 'Sans', 500, 'normal'),
        ('SignoSans-700.ttf', 'Sans', 700, 'normal'),
    ])

# glow, glow2, pop crop in screen pixels (860x1340), zoom, tilt, round
LOOK = {
    1: ('#E9B95B', '#2E7D6B', (40, 500, 735, 1000), 1.12, -2, False),
    2: ('#E86A9A', '#4B2C9B', (40, 548, 816, 1040), 1.07, -2, False),
    3: ('#F0A35E', '#7A2E6B', (222, 362, 638, 1036), 1.22, 4, False),
    4: ('#8E7CF0', '#1E5E8E', (60, 240, 800, 980), 1.16, 0, True),
    5: ('#5FCFC2', '#3B2A8C', (40, 412, 818, 586), 1.14, -2, False),
    6: ('#7FB2F5', '#5B2A8C', (44, 406, 816, 842), 1.1, 2, False),
    7: ('#F28A66', '#6B2C7A', (190, 756, 670, 902), 1.6, -3, False),
    8: ('#F2C66D', '#4B2C9B', (44, 920, 820, 1000), 1.14, -2, False),
}

COPY = {
    'es': [
        ('HORÓSCOPO DIARIO', 'Tu día,<br><i>escrito</i> en el cielo', 'Horóscopo · Tarot · Carta astral'),
        ('AFINIDAD', 'Mira cómo<br><i>encajáis</i>', 'Pareja · Amigos · Familia'),
        ('TAROT', 'Una carta<br><i>para hoy</i>', 'Pasado · Presente · Futuro'),
        ('CARTA ASTRAL', 'Sol, Luna<br>y <i>Ascendente</i>', 'Con la posición real de los astros'),
        ('PREGUNTA A LOS ASTROS', '¿Qué quieres<br><i>saber</i>?', 'Tres cartas · Una respuesta'),
        ('AGENDA ASTRAL', 'Lo que viene<br><i>en el cielo</i>', 'Lunas · Temporadas · Retrógrados'),
        ('COMPARTIR', 'Llévalo a<br>tus <i>stories</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'Todo el cielo,<br><i>solo para ti</i>', 'Mensual · Anual · Pago único'),
    ],
    'en': [
        ('DAILY HOROSCOPE', 'Your day,<br><i>written</i> in the stars', 'Horoscope · Tarot · Birth chart'),
        ('COMPATIBILITY', 'See how<br>you <i>match</i>', 'Partner · Friends · Family'),
        ('TAROT', 'A card<br><i>for today</i>', 'Past · Present · Future'),
        ('BIRTH CHART', 'Sun, Moon<br>&amp; <i>Rising</i>', 'With the real position of the stars'),
        ('ASK THE STARS', 'What do you<br>want to <i>know</i>?', 'Three cards · One answer'),
        ('ASTRO CALENDAR', 'What’s coming<br><i>in the sky</i>', 'Moons · Seasons · Retrogrades'),
        ('SHARE', 'Post it to<br>your <i>stories</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'The whole sky,<br><i>just for you</i>', 'Monthly · Yearly · One-time'),
    ],
    'pt': [
        ('HORÓSCOPO DIÁRIO', 'Seu dia,<br><i>escrito</i> no céu', 'Horóscopo · Tarô · Mapa astral'),
        ('AFINIDADE', 'Veja como<br>vocês <i>combinam</i>', 'Amor · Amigos · Família'),
        ('TARÔ', 'Uma carta<br><i>para hoje</i>', 'Passado · Presente · Futuro'),
        ('MAPA ASTRAL', 'Sol, Lua<br>e <i>Ascendente</i>', 'Com a posição real dos astros'),
        ('PERGUNTE AOS ASTROS', 'O que você<br>quer <i>saber</i>?', 'Três cartas · Uma resposta'),
        ('AGENDA ASTRAL', 'O que vem<br><i>no céu</i>', 'Luas · Temporadas · Retrógrados'),
        ('COMPARTILHE', 'Leve para<br>seus <i>stories</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'O céu inteiro,<br><i>só para você</i>', 'Mensal · Anual · Pagamento único'),
    ],
    'fr': [
        ('HOROSCOPE DU JOUR', 'Ta journée,<br><i>écrite</i> dans le ciel', 'Horoscope · Tarot · Thème astral'),
        ('AFFINITÉ', 'Découvre<br>tes <i>affinités</i>', 'Couple · Amis · Famille'),
        ('TAROT', 'Ta carte<br><i>du jour</i>', 'Passé · Présent · Futur'),
        ('THÈME ASTRAL', 'Soleil, Lune<br>et <i>Ascendant</i>', 'Avec la vraie position des astres'),
        ('DEMANDE AUX ASTRES', 'Que veux-tu<br><i>savoir</i> ?', 'Trois cartes · Une réponse'),
        ('AGENDA ASTRAL', 'Ce qui arrive<br><i>dans le ciel</i>', 'Lunes · Saisons · Rétrogrades'),
        ('PARTAGER', 'Partage-le<br>en <i>story</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'Tout le ciel,<br><i>rien que pour toi</i>', 'Mensuel · Annuel · Paiement unique'),
    ],
    'de': [
        ('TAGESHOROSKOP', 'Dein Tag<br>in den <i>Sternen</i>', 'Horoskop · Tarot · Geburtshoroskop'),
        ('VERBINDUNG', 'Wie gut<br><i>passt ihr</i>?', 'Partner · Freunde · Familie'),
        ('TAROT', 'Deine Karte<br><i>für heute</i>', 'Vergangenheit · Gegenwart · Zukunft'),
        ('GEBURTSHOROSKOP', 'Sonne, Mond<br>&amp; <i>Aszendent</i>', 'Mit der echten Stellung der Sterne'),
        ('FRAG DIE STERNE', 'Was willst<br>du <i>wissen</i>?', 'Drei Karten · Eine Antwort'),
        ('ASTRO-KALENDER', 'Was kommt<br><i>am Himmel</i>', 'Monde · Saisons · Rückläufigkeiten'),
        ('TEILEN', 'Teile es in<br>deinen <i>Stories</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'Der ganze Himmel,<br><i>nur für dich</i>', 'Monatlich · Jährlich · Einmalig'),
    ],
    'it': [
        ('OROSCOPO DEL GIORNO', 'Il tuo giorno<br><i>nelle stelle</i>', 'Oroscopo · Tarocchi · Tema natale'),
        ('AFFINITÀ', 'Scopri quanto<br>siete <i>affini</i>', 'Coppia · Amici · Famiglia'),
        ('TAROCCHI', 'Una carta<br><i>per oggi</i>', 'Passato · Presente · Futuro'),
        ('TEMA NATALE', 'Sole, Luna<br>e <i>Ascendente</i>', 'Con la posizione reale degli astri'),
        ('CHIEDI AGLI ASTRI', 'Cosa vuoi<br><i>sapere</i>?', 'Tre carte · Una risposta'),
        ('AGENDA ASTRALE', 'Cosa arriva<br><i>nel cielo</i>', 'Lune · Stagioni · Retrogradi'),
        ('CONDIVIDI', 'Portalo nelle<br>tue <i>storie</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'Tutto il cielo,<br><i>solo per te</i>', 'Mensile · Annuale · Pagamento unico'),
    ],
    'nl': [
        ('DAGHOROSCOOP', 'Jouw dag<br>in de <i>sterren</i>', 'Horoscoop · Tarot · Geboortehoroscoop'),
        ('KLIK', 'Zie hoe goed<br>jullie <i>klikken</i>', 'Partner · Vrienden · Familie'),
        ('TAROT', 'Een kaart<br><i>voor vandaag</i>', 'Verleden · Heden · Toekomst'),
        ('GEBOORTEHOROSCOOP', 'Zon, Maan<br>en <i>Ascendant</i>', 'Met de echte stand van de sterren'),
        ('VRAAG HET DE STERREN', 'Wat wil je<br><i>weten</i>?', 'Drie kaarten · Eén antwoord'),
        ('ASTRO-AGENDA', 'Wat er komt<br><i>aan de hemel</i>', 'Manen · Seizoenen · Retrogrades'),
        ('DELEN', 'Deel het in<br>je <i>stories</i>', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'De hele hemel,<br><i>alleen voor jou</i>', 'Maandelijks · Jaarlijks · Eenmalig'),
    ],
    'tr': [
        ('GÜNLÜK BURÇ YORUMU', 'Günün<br><i>yıldızlarda</i> yazılı', 'Burç yorumu · Tarot · Doğum haritası'),
        ('UYUM', 'Ne kadar<br><i>uyumlusunuz</i>?', 'Sevgili · Arkadaş · Aile'),
        ('TAROT', 'Bugünün<br><i>kartı</i>', 'Geçmiş · Şimdi · Gelecek'),
        ('DOĞUM HARİTASI', 'Güneş, Ay<br>ve <i>Yükselen</i>', 'Gezegenlerin gerçek konumuyla'),
        ('YILDIZLARA SOR', 'Ne <i>bilmek</i><br>istiyorsun?', 'Üç kart · Tek cevap'),
        ('ASTRO AJANDA', 'Gökyüzünde<br><i>neler var</i>', 'Aylar · Sezonlar · Retrolar'),
        ('PAYLAŞ', '<i>Hikâyende</i><br>paylaş', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'Tüm gökyüzü,<br><i>sadece senin</i>', 'Aylık · Yıllık · Tek seferlik'),
    ],
    'id': [
        ('HOROSKOP HARIAN', 'Harimu,<br><i>tertulis</i> di bintang', 'Horoskop · Tarot · Peta kelahiran'),
        ('KECOCOKAN', 'Lihat seberapa<br>kalian <i>cocok</i>', 'Pasangan · Teman · Keluarga'),
        ('TAROT', 'Satu kartu<br><i>untuk hari ini</i>', 'Masa lalu · Kini · Nanti'),
        ('PETA KELAHIRAN', 'Matahari, Bulan<br>&amp; <i>Ascendant</i>', 'Dengan posisi nyata bintang'),
        ('TANYA BINTANG', 'Apa yang ingin<br>kamu <i>tahu</i>?', 'Tiga kartu · Satu jawaban'),
        ('AGENDA ASTRO', 'Yang akan datang<br><i>di langit</i>', 'Bulan · Musim · Retrograde'),
        ('BAGIKAN', 'Bagikan ke<br><i>story</i>-mu', 'Instagram · WhatsApp · TikTok'),
        ('SIGNO PREMIUM', 'Seluruh langit,<br><i>untukmu</i>', 'Bulanan · Tahunan · Sekali bayar'),
    ],
}

STARS = """<canvas id=st style='position:absolute;inset:0'></canvas><script>
const c=document.getElementById('st');c.width=1080;c.height=1920;const g=c.getContext('2d');
let s=%d;const r=()=>{s=(s*16807)%%2147483647;return s/2147483647};
for(let i=0;i<900;i++){const x=r()*1080,y=r()*1920,z=r();g.fillStyle=`rgba(255,244,220,${0.12+z*0.55})`;g.beginPath();g.arc(x,y,z*1.7+0.3,0,7);g.fill()}
</script>"""

FIT = """<script>
document.fonts.ready.then(()=>{
 const t=document.getElementById('t');let fs=124;
 while(fs>70&&(t.scrollWidth>t.clientWidth||t.offsetHeight>fs*2.15)){fs-=4;t.style.fontSize=fs+'px'}
 const c=document.getElementById('c');let cs=34;
 while(cs>22&&c.scrollWidth>c.clientWidth){cs-=1;c.style.fontSize=cs+'px'}
 document.body.dataset.ready=1});
</script>"""

PX, PY, PW = 150, 700, 960
SX, SY, SK = PX + 22, PY + 22, (PW - 44) / 860


def html(lang, n):
    glow, glow2, (x0, y0, x1, y1), zoom, tilt, rnd = LOOK[n]
    kicker, title, chips = COPY[lang][n - 1]
    dy = OFF.get(f'{lang}-{n}', 0)
    y0, y1 = y0 + dy, y1 + dy
    img = f"data:image/png;base64,{b64(D / lang / f'screen{n}.png')}"
    k = SK * zoom
    pw, ph = (x1 - x0) * k, (y1 - y0) * k
    px = SX + (x0 + x1) / 2 * SK - pw / 2
    py = SY + (y0 + y1) / 2 * SK - ph / 2
    radius = '50%' if rnd else '34px'
    pop = f"""<div style='position:absolute;left:{px - 60:.0f}px;top:{py - 60:.0f}px;width:{pw + 120:.0f}px;height:{ph + 120:.0f}px;border-radius:{radius};
background:radial-gradient(closest-side,{glow}55,transparent);filter:blur(20px)'></div>
<div style='position:absolute;left:{px:.0f}px;top:{py:.0f}px;width:{pw:.0f}px;height:{ph:.0f}px;border-radius:{radius};overflow:hidden;
transform:rotate({tilt}deg);border:3px solid {glow}D0;box-shadow:0 40px 90px rgba(0,0,0,.7)'>
<div style='width:860px;height:1340px;background:url({img}) no-repeat;transform-origin:0 0;transform:scale({k:.4f}) translate({-x0}px,{-y0}px)'></div></div>"""
    chip_html = ''.join(
        f"<span style='flex:none;padding:.4em .9em;border-radius:999px;border:2px solid rgba(255,244,220,.3);background:rgba(255,244,220,.08)'>{c}</span>"
        for c in chips.split(' · '))
    brand = ''
    if n == 1:
        brand = f"""<div style='display:flex;align-items:center;gap:22px;margin-bottom:34px'>
<img src='data:image/png;base64,{b64(ICON)}' style='width:92px;height:92px;border-radius:22px;box-shadow:0 10px 30px rgba(0,0,0,.5)'>
<span style='font-family:Serif;font-weight:600;font-size:54px'>Signo</span></div>"""
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{background:#0B0820;font-family:Sans;color:#FFF4DC;position:relative}}
i{{font-family:Serif;font-style:italic;font-weight:500;color:{glow}}}</style></head><body>
<div style='position:absolute;inset:0;background:
radial-gradient(900px 700px at 85% 8%,{glow}55,transparent 70%),
radial-gradient(1000px 900px at 0% 95%,{glow2}88,transparent 70%),
linear-gradient(180deg,#140D33,#0B0820)'></div>
{STARS % (n * 13 + 5)}
<div style='position:absolute;left:84px;top:{70 if n == 1 else 120}px;right:70px'>
 {brand}
 <div style='font-weight:700;font-size:32px;letter-spacing:7px;color:{glow}'>{kicker}</div>
 <div id=t style='margin-top:24px;font-family:Serif;font-weight:600;font-size:124px;line-height:1.02;letter-spacing:-1px;white-space:nowrap'>{title}</div>
 <div id=c style='margin-top:38px;display:flex;gap:14px;font-weight:500;font-size:34px;white-space:nowrap;overflow:hidden'>{chip_html}</div>
</div>
<div style='position:absolute;left:{PX}px;top:{PY + (40 if n == 1 else 0)}px;width:{PW}px;height:1500px;border-radius:110px;padding:22px;
background:linear-gradient(150deg,#5B4BA8,#21184F 60%,#120C30);box-shadow:-30px 40px 120px rgba(0,0,0,.6)'>
 <div style='width:100%;height:100%;border-radius:90px;overflow:hidden;background:#0B0820'>
  <img src='{img}' style='width:100%;display:block'></div></div>
{pop.replace(f"top:{py:.0f}px", f"top:{py + (40 if n == 1 else 0):.0f}px").replace(f"top:{py - 60:.0f}px", f"top:{py - 20 if n == 1 else py - 60:.0f}px")}
{FIT}
</body></html>"""


jobs = []
for lang in LANGS:
    (D / 'out' / lang).mkdir(parents=True, exist_ok=True)
    for n in range(1, 9):
        p = D / 'html' / f'{lang}-{n}.html'
        p.parent.mkdir(exist_ok=True)
        p.write_text(html(lang, n))
        jobs.append([str(p), str(D / 'out' / lang / f'captura-{n}.png')])
(D / 'jobs.json').write_text(json.dumps(jobs))
