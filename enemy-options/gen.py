import math
def sh(d,cls='f'):  # filled + stroked shape
    return f'<path class="{cls}" d="{d}"/>'
def ln(d,cls='s'): return f'<path class="{cls}" d="{d}"/>'
def mir(p,half,center=''):
    return f'<g id="{p}h">{half}</g><use href="#{p}h" transform="scale(-1 1)"/>{center}'
def outline(p,d):
    # d is open half outline starting at center top, ending at center bottom
    return f'<path class="fo" d="{d} Z"/><use href="#{p}fo" />'
def head(p,d):
    # filled silhouette (no stroke), plus stroke outline, mirrored separately
    return f'<path class="fo" d="{d} Z"/><path class="s" d="{d}"/>'

def hound(p):
    half=(sh("M22 -40 L46 -98 L58 -28 Z")+ln("M32 -46 L45 -84 L50 -40",'t')+
      sh("M56 -14 L84 -8 L58 4 L86 18 L54 22 L78 38 L44 40 Z")+
      head(p,"M0 -52 C30 -52 54 -36 58 -6 C60 20 46 40 30 54 L18 76 L0 80")+
      ln("M6 -24 L38 -38")+sh("M10 -16 L36 -26 L30 -10 Z",'eye')+ln("M12 30 C16 40 14 50 8 58",'t')+
      sh("M10 64 L14 86 L19 64 Z",'tooth')+ln("M20 62 L23 70 L26 60",'t'))
    ctr='<ellipse class="f" cx="0" cy="46" rx="9" ry="6"/><ellipse class="eye" cx="0" cy="-34" rx="4" ry="8"/>'
    return mir(p,half,ctr)

def halo(r1,r2,n,rot=0):
    pts=[]
    for i in range(n*2):
        a=rot+i*math.pi/n; r=r2 if i%2==0 else r1
        pts.append(f"{r*math.cos(a):.1f} {r*math.sin(a):.1f}")
    return '<path class="halo" d="M'+' L'.join(pts)+' Z"/>'

def idol(p,angry=False):
    half=(sh("M42 -14 C54 -6 54 30 44 46 C40 36 40 20 42 8 Z")+
      head(p,"M0 -50 C28 -50 44 -34 44 -8 C44 20 30 44 0 50")+
      ''.join(f'<circle class="t" cx="{x}" cy="{y}" r="5"/>' for x,y in [(12,-46),(24,-42),(34,-34)])+
      ln("M8 -20 C18 -28 30 -26 38 -18" if not angry else "M6 -16 L22 -26 L38 -22")+
      (sh("M10 -10 C18 -16 28 -16 34 -8 C26 -10 18 -8 10 -6 Z",'eye') if not angry else sh("M10 -12 L34 -16 L30 -4 L14 -4 Z",'eye'))+
      ln("M4 -4 C6 8 10 14 6 18",'t')+ln("M0 28 C10 30 20 28 26 22")+sh("M12 29 L16 40 L20 28 Z",'tooth'))
    ctr=('<circle class="f" cx="0" cy="-58" r="16"/><ellipse class="eye" cx="0" cy="-28" rx="3" ry="7"/>'
         '<path class="crack" d="M-22 -42 L-12 -28 L-18 -16 L-6 0"/>')
    return mir(p,half,ctr)

D=[]
# 1 storm dragon
h=(sh("M30 -44 C58 -72 78 -88 96 -96 C80 -70 64 -50 46 -30 Z")+sh("M40 -26 C62 -36 76 -40 90 -38 C74 -30 62 -22 48 -12 Z")+
   sh("M46 -4 C70 2 86 18 96 38 C76 28 62 22 47 14 Z")+head('d1',"M0 -58 C28 -58 46 -42 48 -16 C50 6 40 28 28 46 L16 70 L0 74")+
   sh("M6 -28 L40 -34 L32 -20 Z")+sh("M14 -16 L34 -20 L28 -10 Z",'eye')+ln("M5 42 L12 48",'t')+
   ln("M14 -45 l8 6 M20 -2 l8 6 M14 14 l8 6",'t')+ln("M4 60 L8 70 L12 61 M14 56 L18 65 L21 54")+ln("M20 52 C40 64 50 82 70 94",'t'))
D.append(('d1','Storm dragon','Dragon','Long swept horns and whiskers. Bullets pour from its jaw.','#3df0ff','#ffd23d',mir('d1',h,'<circle class="eye" cx="0" cy="66" r="5"/>')))
# 2 bone wyrm
h=(sh("M20 -50 L28 -92 L36 -51 Z")+sh("M38 -44 L60 -84 L54 -38 Z")+sh("M52 -26 L88 -56 L54 -8 Z")+sh("M48 4 L84 16 L42 22 Z")+
   head('d2',"M0 -50 L30 -52 L52 -30 L50 0 L38 22 L30 50 L14 66 L0 66")+
   '<path class="sock" d="M10 -24 L36 -30 L40 -12 L18 -8 Z"/><circle class="eye" cx="27" cy="-18" r="4"/>'+
   sh("M4 26 L12 18 L12 32 Z")+ln("M6 54 L10 64 L14 54 M18 50 L22 60 L26 48")+ln("M30 -40 l-6 10 l4 6 M44 -8 l-8 4",'crack'))
D.append(('d2','Bone wyrm','Dragon','A crowned dragon skull with a molten core in its open mouth.','#ff8a3d','#ffd23d',mir('d2',h,'<ellipse class="eye" cx="0" cy="74" rx="10" ry="5"/>')))
D.append(('d3','Hellhound','Demon dog','Three eyes, a spiked mane and long fangs.','#ff3d8b','#ffd23d',hound('d3')))
cer=(f'<g transform="translate(-62 26) scale(.55)">{hound("d4a")}</g><g transform="translate(62 26) scale(.55)">{hound("d4b")}</g>'
     f'<g transform="translate(0 -8) scale(.72)">{hound("d4c")}</g>')
D.append(('d4','Three-headed hound','Demon dog','Three heads, so later levels can fire from three mouths at once.','#ff5a3d','#ffe066',cer))
D.append(('d5','Fallen idol','Demon idol','A cracked stone idol with a calm smile, slit eyes and a halo of flame.','#ffd23d','#a66bff',halo(64,82,20)+'<circle class="ring" r="62"/>'+idol('d5')))
arms=''.join(f'<path class="arm" d="M26 40 C{50+i*6} {36-i*30} {70+i*4} {14-i*34} {e[0]} {e[1]}"/><circle class="f" cx="{e[0]}" cy="{e[1]}" r="7"/><circle class="eye" cx="{e[0]}" cy="{e[1]}" r="2.5"/>'
             for i,e in enumerate([(92,60),(96,10),(82,-46)]))
D.append(('d6','Wrath idol','Demon idol','The same idol, enraged: six arms, a wider halo and burning eyes.','#ff3d5a','#ffd23d',
   halo(72,96,24,.1)+f'<g id="d6arm">{arms}</g><use href="#d6arm" transform="scale(-1 1)"/>'+idol('d6',True)))

cards=''
for i,(p,name,kind,blurb,c,a,body) in enumerate(D,1):
    cards+=f'''<figure class="card" style="--c:{c};--a:{a}"><div class="stage"><svg viewBox="-110 -110 220 220" role="img" aria-label="{name}">{body}</svg></div>
<figcaption><b>{i}. {name}</b><span>{kind}</span><p>{blurb}</p></figcaption></figure>'''
html=open('/tmp/tpl.html').read().replace('%%CARDS%%',cards)
open('/mnt/project-files/game/enemy-options/index.html','w').write(html)

# ---- standalone sprites for the game ----
import json,base64
def mix(h,p,base='#07060f'):
    a=[int(h[i:i+2],16) for i in (1,3,5)];b=[int(base[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{round(x*p+y*(1-p)):02x}' for x,y in zip(a,b))
MOUTH={'d1':66,'d2':74,'d3':70,'d4':42,'d5':30,'d6':30}
out=[]
for p,name,kind,blurb,c,a,body in D:
    m=mix(c,.14)
    css=(f".f,.fo{{fill:{m}}}.f{{stroke:{c};stroke-width:2.4;stroke-linejoin:round}}.fo{{stroke:{m};stroke-width:1.5}}"
         f".s{{fill:none;stroke:{c};stroke-width:2.4;stroke-linejoin:round;stroke-linecap:round}}"
         f".t{{fill:none;stroke:{c};stroke-width:1.4;opacity:.75;stroke-linecap:round}}.eye{{fill:{a}}}"
         f".tooth{{fill:#fff;stroke:{c};stroke-width:1}}.sock{{fill:#000;stroke:{c};stroke-width:2}}"
         f".crack{{fill:none;stroke:{a};stroke-width:1.4;opacity:.8}}.halo{{fill:{a};fill-opacity:.18;stroke:{a};stroke-width:1.6;stroke-linejoin:round}}"
         f".ring{{fill:none;stroke:{a};stroke-width:1;opacity:.6}}.arm{{fill:none;stroke:{c};stroke-width:5;stroke-linecap:round}}")
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="-110 -110 220 220" width="440" height="440"><style>{css}</style>{body.replace("href=","xlink:href=")}</svg>'
    out.append({'name':name,'c':c,'mouth':MOUTH[p],'src':'data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()})
open('/tmp/enemies.json','w').write(json.dumps(out))
