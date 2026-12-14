# Génère les images du profil GitHub : python3 make.py
import subprocess, os
CSS='''<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#101c26;color:#f4f1ea;font-family:'IBM Plex Sans',sans-serif;overflow:hidden}
h1,h2{font-family:'Bricolage Grotesque',sans-serif;letter-spacing:-.02em}.a{color:#e5a855}.m{font-family:'IBM Plex Mono',monospace}.g{color:#a7b2bc}
.chips{display:flex;gap:8px;flex-wrap:wrap}.chips span{border:1px solid #31424f;border-radius:6px;padding:4px 10px;font-size:14px;color:#cfd6dc}
.box{border:1.5px solid #3a4d5c;border-radius:8px;padding:8px 14px;font-size:15px;background:#172733;white-space:nowrap}
.row{display:flex;align-items:center;gap:10px;justify-content:center}.line{width:22px;height:1.5px;background:#e5a855}</style>'''
if not os.path.exists('_shot.png'):
    from PIL import Image
    subprocess.run(['google-chrome','--headless=new','--disable-gpu','--hide-scrollbars','--window-size=1280,760','--virtual-time-budget=15000',f'--screenshot={os.getcwd()}/_f.png','https://www.finavators.com'],check=True,capture_output=True)
    Image.open('_f.png').crop((0,0,1280,608)).save('_shot.png'); os.remove('_f.png')
def shot(name,w,h,body):
    open('_t.html','w').write('<!doctype html><meta charset="utf-8">'+CSS+body)
    subprocess.run(['google-chrome','--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=2',
      f'--window-size={w},{h}','--virtual-time-budget=10000',f'--screenshot={os.getcwd()}/{name}.png',f'file://{os.getcwd()}/_t.html'],check=True,capture_output=True)

shot('banner',1000,270,'''<div style="height:270px;padding:52px 60px;position:relative">
<svg style="position:absolute;right:56px;bottom:56px" width="250" height="150">'''+''.join(
 f'<rect x="{i*36}" y="{150-h}" width="28" height="{h}" rx="3" fill="{"#e5a855" if i==6 else "#243644"}"/>' for i,h in enumerate([34,58,46,84,72,112,140]))+'''</svg>
<div class="m a" style="font-size:15px">Ziguinchor, Sénégal</div>
<h1 style="font-size:68px;margin:10px 0 4px">Yaya Drame</h1>
<div style="font-size:23px">Full-stack developer</div>
<div class="g" style="font-size:17px;margin-top:22px">Java &amp; Spring Boot &nbsp;·&nbsp; TypeScript, NestJS, Next.js &nbsp;·&nbsp; Angular</div></div>''')

shot('finavators',1000,430,'''<div style="display:flex;height:430px">
<div style="width:400px;padding:40px 34px;display:flex;flex-direction:column;justify-content:center;gap:16px">
<div class="m a" style="font-size:13px">In production · team of two</div>
<h2 style="font-size:38px">Finavators</h2>
<p class="g" style="font-size:17px;line-height:1.55">Sales, stock, cash and finances for small African businesses, with an assistant that answers in French.</p>
<div class="chips"><span>Next.js</span><span>NestJS</span><span>PostgreSQL</span></div>
<div class="a" style="font-size:15px">finavators.com →</div></div>
<div style="flex:1;overflow:hidden;position:relative"><img src="_shot.png" style="position:absolute;top:46px;left:6px;width:860px;border:1px solid #31424f;border-radius:10px"></div></div>''')

def card(name,tag,title,text,diagram,chips):
    shot(name,490,400,f'''<div style="height:400px;padding:30px;display:flex;flex-direction:column">
<div class="m a" style="font-size:13px">{tag}</div><h2 style="font-size:27px;margin:8px 0 10px">{title}</h2>
<p class="g" style="font-size:15.5px;line-height:1.5">{text}</p>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px">{diagram}</div>
<div class="chips">{"".join(f"<span>{c}</span>" for c in chips)}</div></div>''')
b=lambda t:f'<div class="box">{t}</div>'; l='<div class="line"></div>'
card('microservices','Personal project · 2024','Microservices platform','Services that find each other, share their configuration and talk over gRPC.',
 f'<div class="row">{b("Angular 19")}{l}{b("API Gateway")}{l}{b("Services")}</div><div class="row">{b("Eureka")}{b("Config Server")}{b("MongoDB")}</div>',
 ['Spring Cloud','gRPC','GraphQL','Docker'])
card('study-trips','Internship · DISI, UASZ · 2025','Study trip management','Moves the university&#39;s study trip paperwork online, which shortens processing times.',
 f'<div class="row">{b("Angular 19")}{l}{b("Spring Boot API")}{l}{b("MySQL")}</div>',
 ['Spring Boot','Angular 19','MySQL'])
os.remove('_t.html')
