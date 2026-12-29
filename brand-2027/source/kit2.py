import re,subprocess,os,xml.etree.ElementTree as ET
src=open('mix5.py').read(); exec(src.split('# ================= 1 FRESH CUT')[0]); exec('def L5b('+src.split('def L5b(')[1].split('\nbody=')[0])
N,MT,BE,LS,W='#0d2925','#ddf4ec','#8c2f47','#cdec60','#ffffff'
OUTD=os.path.expanduser('~/Downloads/Groundbreaker Rebrand Logos'); T=S+'/kit'; os.makedirs(T,exist_ok=True)
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
def chrome(*a): subprocess.run([CH,'--headless=new','--disable-gpu','--allow-file-access-from-files',f'--user-data-dir={S}/cp','--virtual-time-budget=7000',*a],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,check=True)
FONT='<link href="https://fonts.googleapis.com/css2?family=Gloock&display=block" rel="stylesheet">'
def topdf(svg,w,h,out,font=''):
    open(T+'/t.html','w').write(f'<!doctype html>{font}<style>@page{{size:{w}px {h}px;margin:0}}body{{margin:0}}svg{{display:block}}</style>{svg}')
    chrome('--no-pdf-header-footer',f'--print-to-pdf={out}',f'file://{T}/t.html')
# 1. outline the lettering once
raw=L5b(1330,'#111111','#222222'); topdf(raw,1330,266,T+'/raw.pdf',FONT)
subprocess.run(['pdftocairo','-svg','-f','1','-l','1',T+'/raw.pdf',T+'/raw.svg'],check=True)
r=ET.parse(T+'/raw.svg').getroot(); X='{http://www.w3.org/1999/xlink}href'; q=lambda e:e.tag.split('}')[1]
print(r.attrib); ids={e.get('id'):e for e in r.iter() if e.get('id')}
gl=[]
def walk(e,tr):
    if q(e)=='defs':return
    t=tr+([e.get('transform')] if e.get('transform') else [])
    if q(e)=='use' and 'glyph' in (e.get(X) or ''):
        d=' '.join(p.get('d') for p in ids[e.get(X)[1:]].iter() if q(p)=='path')
        gl.append((' '.join(t+[f"translate({e.get('x')} {e.get('y')})"]),d)); return
    for c in e: walk(c,t)
walk(r,[]); print(len(gl),'glyphs')
k=1330/float(re.sub('[a-z]','',r.get('width')))
letters=lambda c:f'<g fill="{c}" transform="scale({k:.6f})">'+''.join(f'<path transform="{t}" d="{d}"/>' for t,d in gl)+'</g>'
mk=lambda c,cut:f'<g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{M_BODY}"/><path fill="{cut}" d="{M_CUT}"/></g>'
def logo(c,cut): return (1330,266,f'<g transform="translate(0 10) scale(.29)">{mk(c,cut)}</g>{letters(c)}')
def gm(c,cut): return (908,796,mk(c,cut))
def sq(bg,c,cut): return (1080,1080,f'<rect width="1080" height="1080" fill="{bg}"/><g transform="translate(222 262) scale(.70)">{mk(c,cut)}</g>')
V={'on-dark':(MT,LS),'on-light':(N,BE),'on-berry':(W,MT),'one-color-dark':(N,N),'one-color-white':(W,W)}
J={}
for n,(a,b) in V.items():
    J[f'Full logo/groundbreaker-logo-{n}']=logo(a,b); J[f'GM mark/groundbreaker-mark-{n}']=gm(a,b)
J['Profile picture/groundbreaker-profile-green']=sq(N,MT,LS); J['Profile picture/groundbreaker-profile-berry']=sq(BE,W,LS)
for n,(w,h,inner) in J.items():
    d,b=n.split('/'); os.makedirs(f'{OUTD}/{d}',exist_ok=True)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Groundbreaker Marketing">{inner}</svg>'
    p=f'{OUTD}/{d}/{b}'; open(p+'.svg','w').write(svg); topdf(svg,w,h,p+'.pdf')
    chrome('--default-background-color=00000000',f'--force-device-scale-factor={1 if d=="Profile picture" else 3}',f'--window-size={w},{h}',f'--screenshot={p}.png',f'file://{T}/t.html')
bgs={'on-dark':N,'on-light':W,'on-berry':BE,'one-color-dark':W,'one-color-white':N}
cells=''.join(f'<div style="background:{bgs[v]};padding:30px;display:flex;gap:30px;align-items:center"><img src="file://{OUTD}/Full logo/groundbreaker-logo-{v}.svg" width=520><img src="file://{OUTD}/GM mark/groundbreaker-mark-{v}.png" width=110></div>' for v in V)
cells+=f'<div style="display:flex">'+''.join(f'<img src="file://{OUTD}/Profile picture/groundbreaker-profile-{x}.png" width=190>' for x in('green','berry'))+'</div>'
open(T+'/s.html','w').write(f'<body style="margin:0;background:#bbb;display:grid;grid-template-columns:1fr 1fr;gap:6px">{cells}<div style="grid-column:1/3;background:{N}"><img src="file://{OUTD}/Full logo/groundbreaker-logo-on-dark.png" width=1440></div>')
chrome('--window-size=1470,960',f'--screenshot={T}/s.png',f'file://{T}/s.html')
