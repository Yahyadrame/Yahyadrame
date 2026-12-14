# Génère les images du profil GitHub : python3 make.py
import subprocess, os
CSS='''<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#101c26;color:#f4f1ea;font-family:'IBM Plex Sans',sans-serif;overflow:hidden}
h1,h2{font-family:'Bricolage Grotesque',sans-serif;letter-spacing:-.02em}.a{color:#e5a855}.m{font-family:'IBM Plex Mono',monospace}.g{color:#a7b2bc}
.chips{display:flex;gap:8px;flex-wrap:wrap}.chips span{border:1px solid #31424f;border-radius:6px;padding:4px 10px;font-size:14px;color:#cfd6dc}
.box{border:1.5px solid #3a4d5c;border-radius:8px;padding:8px 14px;font-size:15px;background:#172733;white-space:nowrap}
.row{display:flex;align-items:center;gap:10px;justify-content:center}.line{width:22px;height:1.5px;background:#e5a855}</style>'''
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

N,D,L,A,W='#101c26','#1b2c39','#3a4d5c','#e5a855','#f4f1ea'
def r(x,y,w,h,f,s='none',rx=6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="2"/>'
def ln(d,c=L,w=2,extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def dot(x,y,rad,f): return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}"/>'
def scene(inner): return f'<svg width="100%" height="190" viewBox="0 0 440 190" style="display:block;background:#152430">{inner}</svg>'

# Finavators : une boutique, sa caisse et ses ventes
shop=(ln('M20 168H420')+r(52,78,130,90,D,L,3)+''.join(f'<path d="M{46+i*24} 52h24v26a12 12 0 0 1-24 0z" fill="{A if i%2==0 else W}"/>' for i in range(6))
 +r(46,40,144,14,L,rx=3)+r(68,108,34,60,N,L,3)+r(116,106,50,34,N,L,3)+ln('M141 106v34M116 123h50')
 +r(220,42,176,108,D,L,10)+''.join(r(240+i*28,132-h,18,h,A if i==4 else L,rx=3) for i,h in enumerate([26,42,34,56,72]))+ln('M238 60h56')
 +r(352,112,48,56,W,rx=4)+ln('M362 126h28M362 138h28M362 150h16',N,3))
# Microservices : une passerelle reliée aux services
def srv(x,y): return r(x,y,64,44,D,L,8)+dot(x+14,y+15,4,A)+ln(f'M{x+26} {y+15}h24M{x+12} {y+30}h38')
net=(ln('M110 95H178M262 95C300 95 300 40 334 40M262 95H334M262 95C300 95 300 150 334 150',A)
 +r(36,62,74,66,D,L,8)+ln('M36 78h74')+dot(46,70,3,A)+dot(56,70,3,W)+ln('M50 96h46M50 110h30')
 +r(178,66,84,58,A,rx=12)+ln('M200 85h38l-9-9M240 105h-38l9 9',N,4)+srv(334,18)+srv(334,73)+srv(334,128))
# Voyages d'études : un bus, un trajet et un dossier validé
bus=(ln('M20 156H420')+ln('M62 62C130 10 250 90 356 42',A,3,'stroke-dasharray="2 10"')+dot(62,62,7,W)
 +f'<path d="M356 50c-10-14-16-21-16-29a16 16 0 0 1 32 0c0 8-6 15-16 29z" fill="{A}"/>'+dot(356,21,6,N)
 +r(72,84,186,60,A,rx=14)+''.join(r(86+i*34,96,26,22,N,rx=4) for i in range(4))+r(226,96,22,40,N,rx=4)
 +''.join(dot(x,146,15,N)+dot(x,146,9,L)+dot(x,146,3,W) for x in (112,218))
 +r(300,82,76,68,W,rx=6)+ln('M314 100h48M314 114h48M314 128h22',N,3)+dot(370,142,16,'#3f8f6b')+ln('M362 142l6 6 11-12',W,3))

def card(name,w,art,tag,title,text,chips,side=False):
    chips=''.join(f'<span>{c}</span>' for c in chips)
    button=f'<div style="background:{A};color:{N};font-weight:500;font-size:14px;padding:9px 16px;border-radius:7px;align-self:flex-start">{"Visit the site" if side else "View the code"} →</div>'
    head=f'<div class="m a" style="font-size:13px">{tag}</div><h2 style="font-size:{34 if side else 25}px">{title}</h2><p class="g" style="font-size:15.5px;line-height:1.5">{text}</p><div class="chips">{chips}</div>'
    if side: body=f'<div style="display:flex;height:330px;align-items:center"><div style="width:460px;padding:0 34px;display:flex;flex-direction:column;gap:13px">{head}{button}</div><div style="flex:1;padding-right:24px"><div style="border-radius:12px;overflow:hidden">{art}</div></div></div>'; h=330
    else: body=f'{art}<div style="padding:22px 26px;display:flex;flex-direction:column;gap:12px;height:250px">{head}<div style="flex:1"></div>{button}</div>'; h=440
    shot(name,w,h,f'<div style="height:{h}px;border:2px solid #31424f;border-radius:14px;overflow:hidden">{body}</div>')

card('finavators',1000,scene(shop),'In production · team of two','Finavators','Sales, stock, cash and finances for small African businesses, with an assistant that answers in French.',['Next.js','NestJS','PostgreSQL'],True)
card('microservices',490,scene(net),'Personal project · 2024','Microservices platform','Services that find each other, share their configuration and talk over gRPC.',['Spring Cloud','gRPC','GraphQL','Angular 19'])
card('study-trips',490,scene(bus),'Internship · DISI, UASZ · 2025','Study trip management','The university&#39;s study trip paperwork, moved online so it gets processed faster.',['Spring Boot','Angular 19','MySQL'])
os.remove('_t.html')
