import base64, pathlib, json
V=pathlib.Path(__file__).resolve().parent.parent; D=pathlib.Path('/tmp/signo-grafico'); D.mkdir(exist_ok=True); F=pathlib.Path('/home/user/Signo/iosApp/Fonts')
b=lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
CSS='\n'.join(f"@font-face{{font-family:{f};font-weight:{w};font-style:{s};src:url(data:font/ttf;base64,{b(F/n)})}}" for n,f,w,s in [
('SignoSerif-600.ttf','Serif',600,'normal'),('SignoSerif-500-italic.ttf','Serif',500,'italic'),('SignoSans-700.ttf','Sans',700,'normal'),('SignoSans-500.ttf','Sans',500,'normal')])
import importlib.util
sp=importlib.util.spec_from_file_location('cap',str(V/'tools'/'capturas.py'));cap=importlib.util.module_from_spec(sp)
src=open(sp.origin).read();ns={};exec(src[src.index('COPY = {'):src.index('\n}\n',src.index('COPY = {'))+3],ns)
COPY={l:(v[0][2].upper(),v[0][1]) for l,v in ns['COPY'].items()}
from PIL import Image
for l in COPY: Image.open(V/l/'captura-1.png').convert('RGB').crop((150,700,1080,1920)).save(D/f'ph-{l}-1.png')
STARS="""<canvas id=st style='position:absolute;inset:0'></canvas><script>const c=document.getElementById('st');c.width=1024;c.height=500;const g=c.getContext('2d');let s=7;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let i=0;i<260;i++){const x=r()*1024,y=r()*500,z=r();g.fillStyle=`rgba(255,244,220,${0.12+z*0.5})`;g.beginPath();g.arc(x,y,z*1.4+0.3,0,7);g.fill()}</script>"""
jobs=[]
for l,(k,t) in COPY.items():
    ph=lambda n,x,y,w,rot,z: f"<div style='position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z};filter:drop-shadow(-20px 30px 40px rgba(0,0,0,.6))'><img src='data:image/png;base64,{b(D/f'ph-{l}-{n}.png')}' style='width:100%;display:block'></div>"
    h=f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1024px;height:500px;overflow:hidden}}
body{{background:#0B0820;font-family:Sans;color:#FFF4DC;position:relative}}i{{font-family:Serif;font-style:italic;font-weight:500;color:#E9B95B}}</style></head><body>
<div style='position:absolute;inset:0;background:radial-gradient(600px 420px at 80% 0%,#E9B95B55,transparent 70%),radial-gradient(600px 500px at 0% 110%,#2E7D6B88,transparent 70%),linear-gradient(180deg,#140D33,#0B0820)'></div>{STARS}
{ph(1,640,46,380,5,2)}
<div style='position:absolute;left:60px;top:62px;width:540px'>
<div style='display:flex;align-items:center;gap:16px;margin-bottom:30px'><img src='data:image/png;base64,{b(V/'icono-play-512.png')}' style='width:68px;height:68px;border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.5)'><span style='font-family:Serif;font-weight:600;font-size:44px'>Signo</span></div>
<div id=k style='font-weight:700;font-size:19px;letter-spacing:4px;color:#E9B95B;white-space:nowrap'>{k}</div>
<div style='margin-top:16px;font-family:Serif;font-weight:600;font-size:92px;line-height:1.04;letter-spacing:-1px;white-space:nowrap' id=t>{t}</div></div>
<script>document.fonts.ready.then(()=>{{const t=document.getElementById('t');let f=92;while(f>48&&t.scrollWidth>540){{f-=2;t.style.fontSize=f+'px'}};const k=document.getElementById('k');let ls=4;while(ls>1&&k.scrollWidth>540){{ls-=0.5;k.style.letterSpacing=ls+'px'}};let kf=19;while(kf>14&&k.scrollWidth>540){{kf-=1;k.style.fontSize=kf+'px'}}}})</script></body></html>"""
    p=D/f'fg3-{l}.html'; p.write_text(h); jobs.append([str(p),str(V/l/'grafico-destacado.png')])
(D/'jobs.json').write_text(json.dumps(jobs))
import subprocess
subprocess.run(['node','-e',"const {chromium}=require('playwright');const jobs=require('/tmp/signo-grafico/jobs.json');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1024,height:500}});for(const [h,o] of jobs){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:o});}await b.close();})();"],check=True)
