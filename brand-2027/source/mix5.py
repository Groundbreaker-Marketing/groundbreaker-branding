import json, math, os, re, sys
S='/private/tmp/claude-502/s/875969520590/scratchpad'
OUT=S+'/canvas/project'; PRE=S+'/preview'
os.makedirs(OUT,exist_ok=True); os.makedirs(PRE,exist_ok=True)
URL=json.load(open(S+'/urls.json')) if os.path.exists(S+'/urls.json') else {'HERO':'HERO','PAIR':'PAIR'}

GF='https://fonts.googleapis.com/css2?family=%s&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap'
def page(fn,title,w,h,font,bg,fg,body):
    body=re.sub(r'\n\s*','\n',body)
    html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{(GF%font).replace('&','&amp;')}">
<style>
body{{margin:0}}
a{{color:inherit;text-decoration:none}}a:hover{{text-decoration:underline}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; background: {bg}; color: {fg}; font-family: 'DM Sans', system-ui, sans-serif">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    final=html.replace('{HERO}',URL['HERO']).replace('{PAIR}',URL['PAIR'])
    open(f'{OUT}/{fn}','w').write(final)
    R='/Users/ashley_1/apps/groundbreaker-website/public/'
    pv=html.replace('{HERO}','file://'+R+'media/septic-install-excavators-home-hero-poster.webp').replace('{PAIR}','file://'+R+'brand/josh-and-ashley-christian-groundbreaker-marketing.jpg').replace('<script src="./support.js"></script>','<style>x-dc,helmet{display:block}</style>')
    open(f'{PRE}/{fn.replace(".dc","")}','w').write(pv)

# ---------- shared pieces ----------
M_BODY="M114 835 c-56 -8 -101 -52 -112 -108 -3 -16 -3 -559 0 -573 6 -29 17 -50 38 -71 20 -20 42 -32 70 -38 13 -2 319 -2 332 0 54 11 95 52 107 105 l2 11 0 83 1 84 -98 61 -97 61 -1 -104 0 -104 -80 0 -80 0 0 198 0 198 80 0 80 0 96 -60 c52 -32 97 -60 98 -61 l2 -1 0 102 c-1 102 -1 103 -3 112 -12 56 -57 97 -111 105 -15 3 -310 3 -324 0z"
M_CUT="M650 577 l-98 -60 0 -95 c0 -75 0 -94 1 -93 1 0 44 27 97 60 53 33 96 59 97 60 1 0 1 -21 1 -103 l0 -104 80 0 80 0 0 198 0 198 -80 0 -81 0 -97 -61z"
def mark(w,c,cut,style=''):
    return f'<svg viewBox="0 0 908 794" style="width: {w}px; height: {round(w*794/908)}px; display: block; flex: none; {style}" role="img" aria-label="GM mark"><g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{M_BODY}"></path><path fill="{cut}" d="{M_CUT}"></path></g></svg>'
def btn(t,bg,fg,r,extra=''):
    return f'<a href="#" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 28px; box-sizing: border-box; background: {bg}; color: {fg}; border-radius: {r}; font-weight: 700; font-size: 17px; {extra}">{t}</a>'
LINE="We'll teach you everything we know for free. If you'd rather run your business, we'll do it for you, and you'll see every call it brings in."
def nav(logo,fg,b):
    items=''.join(f'<a href="#">{t}</a>' for t in ['Services','Case Studies','Podcast','About'])
    return f'<div style="display: flex; align-items: center; justify-content: space-between; padding: 32px 64px; position: relative; color: {fg}">{logo}<div style="display: flex; align-items: center; gap: 36px; font-size: 17px; font-weight: 500">{items}{b}</div></div>'
def swatches(rows):
    o=''
    for n,hx,fg,fl,use in rows:
        edge='; box-shadow: inset 0 0 0 1px rgba(13,41,37,.28)' if fg!='#ffffff' and int(hx[1:3],16)>210 and int(hx[5:7],16)>150 else ''
        o+=f'<div style="flex: {fl} 1 0; background: {hx}; color: {fg}; padding: 24px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: flex-end; gap: 3px{edge}"><div style="font-weight: 700; font-size: 18px">{n}</div><div style="font-size: 15px">{hx.upper()}</div><div style="font-size: 15px">{use}</div></div>'
    return f'<div style="display: flex; height: 210px">{o}</div>'
def typerow(font,fname,sample,bg,fg,size,note):
    return f'''<div style="height: 380px; box-sizing: border-box; background: {bg}; color: {fg}; padding: 56px 72px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 72px; align-items: start">
<div style="display: flex; flex-direction: column; gap: 22px"><div style="font-size: 16px; font-weight: 500">Headlines: {fname}</div><div style="font-family: '{font}', serif; font-size: {size}px; line-height: 1.04">{sample}</div></div>
<div style="display: flex; flex-direction: column; gap: 22px"><div style="font-size: 16px; font-weight: 500">Everything else: DM Sans, same as today</div><div style="font-size: 23px; line-height: 1.5">{LINE}</div><div style="font-size: 16px; line-height: 1.5">{note}</div></div></div>'''
def variants(cells):
    return '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); height: 270px">'+''.join(f'<div style="background: {bg}; display: flex; align-items: center; justify-content: center">{c}</div>' for bg,c in cells)+'</div>'
def fern(L=600,n=26,maxl=150,bend=.5,color='#2F5D50',op=1):
    """one frond along an arc, leaflets taper to the tip"""
    p='';pts=[]
    for i in range(n+1):
        t=i/n; a=bend*t*1.5; pts.append((L*t*math.cos(a*.6),-L*t*math.sin(a*.6),a))
    for i,(x,y,a) in enumerate(pts[1:],1):
        t=i/n; l=maxl*math.sin(math.pi*min(1,.12+t*.88))**.8+8; w=l*.13
        for s in (1,-1):
            ang=-a+s*(1.05-.45*t); ex,ey=x+l*math.cos(ang),y+l*math.sin(ang)
            nx,ny=-math.sin(ang)*w,math.cos(ang)*w; mx,my=x+l*.45*math.cos(ang),y+l*.45*math.sin(ang)
            p+=f'M{x:.0f} {y:.0f}Q{mx+nx:.0f} {my+ny:.0f} {ex:.0f} {ey:.0f}Q{mx-nx:.0f} {my-ny:.0f} {x:.0f} {y:.0f}Z'
    stem='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y,_ in pts)
    return f'<g opacity="{op}"><path d="{p}" fill="{color}"></path><path d="{stem}" fill="none" stroke="{color}" stroke-width="4"></path></g>'

# ---------- logos ----------
def L1(w,c,cut,sub=None):
    # current mark + Young Serif; the i in marketing is dotted with the lime cut
    sub=sub or c
    return f'''<svg viewBox="0 0 1330 266" style="width: {w}px; height: {round(w*266/1330)}px; display: block; flex: none" role="img" aria-label="Groundbreaker Marketing">
<g transform="translate(0 10) scale(.29)"><g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{M_BODY}"></path><path fill="{cut}" d="{M_CUT}"></path></g></g>
<text x="308" y="128" font-family="Young Serif" font-size="136" fill="{c}" textLength="1010" lengthAdjust="spacingAndGlyphs">Groundbreaker</text>
<text x="312" y="232" font-family="Young Serif" font-size="92" fill="{sub}" textLength="455" lengthAdjust="spacingAndGlyphs">marketıng</text>
<path d="M627 157 l28 -11 0 22 -28 11z" fill="{cut}"></path>
</svg>'''
SW="M1066 131 C1080 156 1096 171 1120 169 C1134 168 1145 160 1151 148 C1155 184 1116 205 1056 207 C960 210 860 190 700 190 C520 190 330 204 190 246 C318 194 500 173 700 173 C860 173 1000 198 1096 184 C1078 178 1064 163 1054 144 L1050 131 Z"
def leaf(x,y,r,s,c): return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 0C10 -26 38 -34 66 -26C56 0 28 12 0 0Z" fill="{c}"></path>'
def L2(w,c,lf,sub=True):
    m=f'<text x="590" y="252" font-family="DM Sans" font-weight="500" font-size="38" letter-spacing="13" fill="{c}" text-anchor="middle">MARKETING</text>' if sub else ''
    return f'''<svg viewBox="20 30 1140 240" style="width: {w}px; height: {round(w*240/1140)}px; display: block; flex: none" role="img" aria-label="Groundbreaker Marketing">
<text x="40" y="146" font-family="Gloock" font-size="118" fill="{c}" textLength="1036" lengthAdjust="spacingAndGlyphs">GROUNDBREAKER</text>
<path d="{SW}" fill="{c}"></path>{leaf(192,244,168,.62,lf)}{leaf(206,240,212,.62,lf)}{m}</svg>'''
def L2s(w,c,lf):
    return f'''<svg viewBox="0 20 700 360" style="width: {w}px; height: {round(w*360/700)}px; display: block; flex: none" role="img" aria-label="Groundbreaker">
<text x="586" y="146" text-anchor="end" font-family="Gloock" font-size="118" fill="{c}">GROUND</text>
<text x="586" y="256" text-anchor="end" font-family="Gloock" font-size="118" fill="{c}">BREAKER</text>
<path transform="translate(-490 110)" d="M1066 131 C1080 156 1096 171 1120 169 C1134 168 1145 160 1151 148 C1155 184 1116 205 1056 207 C940 210 900 192 790 196 C720 199 670 212 610 234 C670 200 730 182 790 180 C900 176 1000 198 1096 184 C1078 178 1064 163 1054 144 L1050 131 Z" fill="{c}"></path>{leaf(122,342,168,.6,lf)}{leaf(134,338,212,.6,lf)}</svg>'''
def emblem(w,ring,sky,soil,soil2,sprout,idn,label='Emblem'):
    # cross-section: dug trench with a sprout; strata lines below
    return f'''<svg viewBox="0 0 300 300" style="width: {w}px; height: {w}px; display: block; flex: none" role="img" aria-label="{label}"><defs><clipPath id="{idn}"><circle cx="150" cy="150" r="128"></circle></clipPath></defs>{emb_in(ring,sky,soil,soil2,sprout,idn)}</svg>'''
def emb_in(ring,sky,soil,soil2,sprout,idn):
    return f'''<circle cx="150" cy="150" r="146" fill="{ring}"></circle><circle cx="150" cy="150" r="128" fill="{sky}"></circle>
<g clip-path="url(#{idn})"><path d="M0 158 L92 158 L112 192 L188 192 L208 158 L300 158 L300 300 L0 300Z" fill="{soil}"></path><path d="M0 206 L84 206 L104 236 L196 236 L216 206 L300 206 L300 300 L0 300Z" fill="{soil2}"></path></g>
<g transform="translate(150 200) scale(.86) translate(-150 -200)"><path d="M150 200 L150 112" stroke="{sprout}" stroke-width="13" stroke-linecap="round" fill="none"></path>
<path d="M150 132C146 92 114 66 70 68C74 110 106 136 150 132Z" fill="{sprout}"></path><path d="M150 112C152 74 182 48 226 48C224 90 194 116 150 112Z" fill="{sprout}"></path></g>'''
def L3(w,word,ring,sky,soil,soil2,sprout,idn,sub=None):
    return f'''<svg viewBox="0 0 1330 300" style="width: {w}px; height: {round(w*300/1330)}px; display: block; flex: none" role="img" aria-label="Groundbreaker Marketing"><defs><clipPath id="{idn}"><circle cx="150" cy="150" r="128"></circle></clipPath></defs>{emb_in(ring,sky,soil,soil2,sprout,idn)}
<text x="334" y="168" font-family="Caprasimo" font-size="128" fill="{word}" textLength="984" lengthAdjust="spacingAndGlyphs">groundbreaker</text>
<text x="340" y="256" font-family="Caprasimo" font-size="66" fill="{sub or word}" textLength="352" lengthAdjust="spacingAndGlyphs">marketing</text></svg>'''

def inuse(home,cover,front,back,tile):
    return f'''{home}
<div style="padding: 64px; display: grid; grid-template-columns: 600px minmax(0, 1fr); gap: 40px; height: 728px; box-sizing: border-box">{cover}
<div style="display: flex; flex-direction: column; gap: 32px; min-width: 0"><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px; height: 186px">{front}{back}</div>{tile}</div></div>'''
def cardback(bg,fg,font,extra='',nm=''):
    return f'''<div style="background: {bg}; color: {fg}; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; justify-content: space-between; position: relative; overflow: hidden; {extra}"><div style="font-family: '{font}', serif; font-size: 27px; line-height: 1.1; {nm}">Ashley Christian</div><div style="font-size: 14px; line-height: 1.5">Septic and excavation marketing<br>groundbreakermarketing.com</div></div>'''

# ================= 1 FRESH CUT =================
F,LI,MI,ST,CL='#1c352b','#cdec60','#dcefe6','#f7f8f3','#e8935a'
body=f'''<div style="height: 560px; background: {MI}; display: flex; align-items: center; justify-content: center">{L1(1010,F,'#a9cf2b')}</div>
{variants([(F,L1(370,'#ffffff',LI)),(LI,mark(150,F,'#ffffff')),('#ffffff',L1(370,F,F))])}
{typerow('Young Serif','Young Serif','Build your blue collar legacy',ST,F,72,'The diagonal cut in the GM mark becomes the brand shape: photo corners, panels, and the dot on the i.')}
{swatches([('Forest',F,'#ffffff',3,'Primary, as today'),('Lime',LI,F,2,'Accent, as today'),('Spring Mint',MI,F,2.4,'New: backgrounds'),('Clay',CL,F,1.2,'New: small touches'),('Chalk',ST,F,1.6,'New: page color')])}'''
page('Main.dc.html','Fresh Cut brand board',1440,1420,'Young+Serif',ST,F,body)
home=f'''<div style="height: 820px; background: {MI}; position: relative; overflow: hidden">
{nav(L1(290,F,'#a9cf2b'),F,btn("Let's Talk",F,'#ffffff','10px'))}
<div style="display: grid; grid-template-columns: 600px minmax(0, 1fr); gap: 56px; padding: 32px 0 0 64px; align-items: center">
<div style="display: flex; flex-direction: column; gap: 28px"><h1 style="margin: 0; font-family: 'Young Serif', serif; font-weight: 400; font-size: 88px; line-height: 1; letter-spacing: -.01em">Build your blue collar legacy</h1><div style="font-size: 21px; line-height: 1.5; max-width: 540px">{LINE}</div><div style="display: flex; gap: 14px">{btn('Book a Strategy Call',LI,F,'10px')}{btn('See real results','transparent',F,'10px',f'border: 2px solid {F}')}</div></div>
<div style="height: 620px; position: relative"><div style="position: absolute; inset: 0; background: {LI}; clip-path: polygon(0 26%, 42% 0, 100% 0, 100% 100%, 0 100%)"></div><img src="{{HERO}}" alt="Excavators digging for a septic install" style="position: absolute; left: 24px; top: 24px; width: calc(100% - 24px); height: 596px; object-fit: cover; object-position: 78% 50%; clip-path: polygon(0 25%, 41% 0, 100% 0, 100% 100%, 0 100%)"></div></div></div>'''
cover=f'''<div style="background: {F}; color: #ffffff; position: relative; overflow: hidden; height: 600px"><div style="position: absolute; inset: 0; background: {LI}; clip-path: polygon(0 82%, 100% 56%, 100% 100%, 0 100%)"></div><div style="position: absolute; left: 44px; top: 40px; font-family: 'Young Serif', serif; font-size: 100px; line-height: .98">The #2<br>Septic<br>Podcast</div><div style="position: absolute; left: 44px; right: 44px; bottom: 40px; display: flex; align-items: flex-end; justify-content: space-between; color: {F}"><div style="font-size: 23px; font-weight: 700">Hosted by Ashley Christian</div>{mark(96,F,'#ffffff')}</div></div>'''
front=f'<div style="background: {F}; display: flex; align-items: center; justify-content: center">{L1(256,"#ffffff",LI)}</div>'
back=cardback('#ffffff',F,'Young Serif',f'border-bottom: 10px solid {LI}')
tile=f'''<div style="flex: 1; background: {MI}; padding: 40px 44px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><div style="font-size: 19px; font-weight: 700">Whippoorwill Septic, East Texas</div><div style="display: flex; align-items: flex-end; gap: 28px"><div style="font-family: 'Young Serif', serif; font-size: 150px; line-height: 1; margin-top: -30px">177</div><div style="font-size: 22px; line-height: 1.35; font-weight: 500">calls from Google in 90 days, up from 91 a year earlier</div></div><div style="display: flex; flex-direction: column; gap: 10px"><div style="box-sizing: border-box; height: 40px; background: {F}; color: #ffffff; width: 100%; padding: 0 14px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; font-weight: 700"><span>Now</span><span>177</span></div><div style="box-sizing: border-box; height: 40px; background: {CL}; color: {F}; width: 51.4%; padding: 0 14px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; font-weight: 700"><span>A year earlier</span><span>91</span></div></div></div>'''
page('FreshCut-InUse.dc.html','Fresh Cut in use',1440,1548,'Young+Serif',ST,F,inuse(home,cover,front,back,tile))

# ================= 2 NIGHT GARDEN =================
N,FE,MT,BE,LS='#0d2925','#2c5a4d','#ddf4ec','#8c2f47','#cdec60'
def foliage(w,h,items,vb):
    return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="position: absolute; inset: 0; width: {w}; height: {h}">'+''.join(f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{fern(color=c,op=o,bend=b)}</g>' for x,y,r,s,c,o,b in items)+'</svg>'
hero=foliage('100%','100%',[(-60,600,-52,1.1,FE,.55,.5),(1500,-20,140,1.15,FE,.5,-.5),(1480,640,-150,1,'#1a4239',.9,.5),(-40,-30,30,1,'#1a4239',.9,-.4)],'0 0 1440 560')
body=f'''<div style="height: 560px; background: {N}; position: relative; overflow: hidden; display: flex; align-items: center; justify-content: center">{hero}<div style="position: relative">{L2(1000,MT,LS)}</div></div>
{variants([(BE,L2(390,MT,MT)),('#ffffff',L2s(300,N,BE)),(FE,mark(140,MT,LS))])}
{typerow('Gloock','Gloock','Build your blue collar legacy',MT,N,76,'The last R sweeps back under the name as a line of ground with new leaves at the end. Photos go dark, green and close up.')}
{swatches([('Night Forest',N,MT,3,'Our green, deeper'),('Fern',FE,MT,1.6,'Foliage, panels'),('Pale Mint',MT,N,2.4,'Type and light pages'),('Berry',BE,'#ffffff',1.8,'New: buttons, features'),('Lime',LS,N,.9,'A spark')])}'''
page('NightGarden-Board.dc.html','Night Garden brand board',1440,1420,'Gloock',MT,N,body)
home=f'''<div style="height: 820px; background: {N}; color: {MT}; position: relative; overflow: hidden">
<img src="{{PAIR}}" alt="Josh and Ashley Christian standing together in the woods" style="position: absolute; right: 0; top: 0; width: 700px; height: 820px; object-fit: cover; object-position: 50% 22%"><div style="position: absolute; right: 0; top: 0; width: 720px; height: 820px; background: linear-gradient(90deg, {N} 2%, rgba(13,41,37,.35) 40%, rgba(13,41,37,.12) 100%), linear-gradient(180deg, rgba(13,41,37,.85) 0%, rgba(13,41,37,0) 22%)"></div>
{nav(L2(330,MT,LS,False),MT,btn("Let's Talk",BE,'#ffffff','999px'))}
<div style="position: relative; padding: 72px 0 0 64px; width: 760px; display: flex; flex-direction: column; gap: 30px"><h1 style="margin: 0; font-family: 'Gloock', serif; font-weight: 400; font-size: 104px; line-height: .98">Build your blue collar legacy</h1><div style="font-size: 21px; line-height: 1.55; max-width: 540px">{LINE}</div><div style="display: flex; gap: 14px">{btn('Book a Strategy Call',MT,N,'999px')}{btn('See real results','transparent',MT,'999px',f'border: 1.5px solid {MT}')}</div></div></div>'''
cf=foliage('100%','100%',[(-50,640,-58,1.05,FE,.9,.5),(650,620,-128,1.05,FE,.75,-.5),(640,-40,128,.95,'#1a4239',1,-.4),(-40,-40,48,.95,'#1a4239',1,.4)],'0 0 600 600')
cover=f'''<div style="background: {N}; color: {MT}; position: relative; overflow: hidden; height: 600px">{cf}<div style="position: absolute; inset: 0; background: radial-gradient(circle at 50% 46%, rgba(13,41,37,.92) 30%, rgba(13,41,37,0) 75%)"></div><div style="position: absolute; left: 0; right: 0; top: 118px; text-align: center; font-family: 'Gloock', serif; line-height: 1"><div style="font-size: 62px">THE #2</div><div style="font-size: 116px">SEPTIC</div><div style="font-size: 92px">PODCAST</div></div><div style="position: absolute; left: 0; right: 0; top: 420px; text-align: center; font-size: 22px; font-weight: 500">with Ashley Christian</div><div style="position: absolute; left: 0; right: 0; bottom: 0; background: {BE}; color: #ffffff; text-align: center; padding: 19px 0; font-size: 18px; font-weight: 500">Groundbreaker Marketing</div></div>'''
front=f'<div style="background: {N}; display: flex; align-items: center; justify-content: center">{L2(262,MT,LS)}</div>'
back=cardback('#ffffff',N,'Gloock',f'border-bottom: 10px solid {BE}')
tf=foliage('100%','100%',[(700,420,-150,.9,'#a33d57',.55,.5),(-40,-30,35,.7,'#a33d57',.4,-.4)],'0 0 672 382')
tile=f'''<div style="flex: 1; background: {BE}; color: #ffffff; padding: 44px; box-sizing: border-box; position: relative; overflow: hidden; display: flex; flex-direction: column; justify-content: space-between">{tf}<div style="position: relative; font-family: 'Gloock', serif; font-size: 58px; line-height: 1.06">Everything we know, free. Or done for you, with a return you can count.</div><div style="position: relative; font-size: 19px; font-weight: 500">groundbreakermarketing.com</div></div>'''
page('NightGarden-InUse.dc.html','Night Garden in use',1440,1548,'Gloock',MT,N,inuse(home,cover,front,back,tile))

# ================= 3 GROUNDLINE =================
G,O,CR,SO,LM='#1c352b','#e58a45','#f7ecdb','#6b3f26','#cdec60'
body=f'''<div style="height: 560px; background: {CR}; display: flex; align-items: center; justify-content: center">{L3(1060,G,G,CR,O,SO,'#5f8f2f','a1',SO)}</div>
{variants([(G,L3(380,CR,CR,G,O,SO,LM,'a2',LM)),(O,emblem(210,G,CR,O,SO,G,'a3')),('#ffffff',L3(380,G,G,'#ffffff',G,G,G,'a4'))])}
{typerow('Caprasimo','Caprasimo','Build your blue collar legacy',CR,G,70,'Every page, sign and shirt can sit on the ground line: a cutaway of the soil, with something growing out of the trench.')}
{swatches([('Forest',G,'#ffffff',2.6,'Primary, as today'),('Clay',O,G,2.4,'New: buttons, big shapes'),('Cream',CR,G,2.2,'New: page color'),('Topsoil',SO,'#ffffff',1.4,'New: ground layers'),('Lime',LM,G,1,'New growth only')])}'''
page('Groundline-Board.dc.html','Groundline brand board',1440,1420,'Caprasimo',CR,G,body)
sprout='<path d="M0 0L0 -120" stroke="#5f8f2f" stroke-width="16" stroke-linecap="round" fill="none"></path><path d="M0 -92C-6 -146 -48 -178 -106 -176C-100 -122 -58 -88 0 -92Z" fill="#5f8f2f"></path><path d="M0 -118C2 -170 42 -204 102 -204C98 -148 58 -114 0 -118Z" fill="#8fbf3a"></path>'
ground=f'''<svg viewBox="0 0 1440 360" aria-hidden="true" style="position: absolute; left: 0; bottom: 0; width: 1440px; height: 360px"><path d="M0 120L860 120L912 206L1216 206L1268 120L1440 120L1440 360L0 360Z" fill="{G}"></path><path d="M0 168L832 168L886 254L1242 254L1296 168L1440 168L1440 360L0 360Z" fill="{O}"></path><path d="M0 262L806 262L852 318L1276 318L1322 262L1440 262L1440 360L0 360Z" fill="{SO}"></path><g transform="translate(1064 212)">{sprout}</g></svg>'''
home=f'''<div style="height: 820px; background: {CR}; position: relative; overflow: hidden">{ground}
{nav(L3(300,G,G,CR,O,SO,'#5f8f2f','b1',SO),G,btn("Let's Talk",G,'#ffffff','14px'))}
<div style="position: relative; padding: 28px 64px 0; display: grid; grid-template-columns: 790px minmax(0, 1fr); gap: 56px"><h1 style="margin: 0; font-family: 'Caprasimo', serif; font-weight: 400; font-size: 108px; line-height: .98">Build your blue collar legacy</h1><div style="display: flex; flex-direction: column; gap: 26px; padding-top: 12px"><div style="font-size: 20px; line-height: 1.5">{LINE}</div><div>{btn('Book a Strategy Call',O,G,'14px')}</div></div></div></div>'''
cover=f'''<div style="background: {O}; color: {G}; position: relative; overflow: hidden; height: 600px"><div style="position: absolute; left: 0; right: 0; top: 40px; text-align: center; font-family: 'Caprasimo', serif; line-height: .95"><div style="font-size: 96px">the #2</div><div style="font-size: 136px">septic</div><div style="font-size: 104px">podcast</div></div><svg viewBox="0 0 600 220" aria-hidden="true" style="position: absolute; left: 0; bottom: 0; width: 600px; height: 220px"><path d="M0 76L196 76L228 128L372 128L404 76L600 76L600 220L0 220Z" fill="{G}"></path><path d="M0 0" fill="none"></path><g transform="translate(300 134) scale(.52)"><path d="M0 0L0 -120" stroke="{CR}" stroke-width="16" stroke-linecap="round" fill="none"></path><path d="M0 -92C-6 -146 -48 -178 -106 -176C-100 -122 -58 -88 0 -92Z" fill="{CR}"></path><path d="M0 -118C2 -170 42 -204 102 -204C98 -148 58 -114 0 -118Z" fill="{LM}"></path></g></svg><div style="position: absolute; left: 0; right: 0; bottom: 30px; text-align: center; color: {CR}; font-size: 22px; font-weight: 700">Hosted by Ashley Christian</div></div>'''
front=f'<div style="background: {G}; display: flex; align-items: center; justify-content: center">{L3(262,CR,CR,G,O,SO,LM,"b2",LM)}</div>'
back=cardback('#ffffff',G,'Caprasimo',f'border-bottom: 10px solid {O}')
tile=f'''<div style="flex: 1; background: {G}; color: {CR}; box-sizing: border-box; padding: 40px 44px; display: flex; align-items: center; gap: 40px">{emblem(240,CR,G,O,SO,LM,'b3','Round sticker')}<div style="display: flex; flex-direction: column; gap: 20px"><div style="font-family: 'Caprasimo', serif; font-size: 44px; line-height: 1.04">Everything we know, free.</div><div style="font-size: 21px; line-height: 1.45">Or done for you, with a return you can count.</div></div></div>'''
page('Groundline-InUse.dc.html','Groundline in use',1440,1548,'Caprasimo',CR,G,inuse(home,cover,front,back,tile))

# ================= 4 MIX =================
def cutbg(style,c): return f'<svg viewBox="552 0 356 460" aria-hidden="true" style="position: absolute; {style}"><g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{M_CUT}"></path></g></svg>'
body=f'''<div style="height: 560px; background: {N}; position: relative; overflow: hidden; display: flex; align-items: center; justify-content: center">{cutbg('right: -70px; top: -330px; width: 900px; height: 1163px','#12342e')}<div style="position: relative">{L1(1010,MT,LS)}</div></div>
{variants([(BE,L1(370,'#ffffff',MT)),('#ffffff',L1(370,N,BE)),(FE,mark(150,MT,LS))])}
{typerow('Young Serif','Young Serif','Build your blue collar legacy',MT,N,72,'The angled cut in the GM mark is the brand shape: lime on dark green, berry on white, and oversized in backgrounds.')}
{swatches([('Night Forest',N,MT,3,'Our green, deeper'),('Pine',FE,MT,1.6,'Panels'),('Pale Mint',MT,N,2.4,'Type and light pages'),('Berry',BE,'#ffffff',1.8,'New: buttons, features'),('Lime',LS,N,.9,'A spark')])}'''
page('Mix-Board.dc.html','Fresh Cut logo in Night Garden colors, brand board',1440,1420,'Young+Serif',MT,N,body)
home=f'''<div style="height: 820px; background: {N}; color: {MT}; position: relative; overflow: hidden">
<img src="{{PAIR}}" alt="Josh and Ashley Christian standing together in the woods" style="position: absolute; right: 0; top: 0; width: 700px; height: 820px; object-fit: cover; object-position: 50% 22%"><div style="position: absolute; right: 0; top: 0; width: 720px; height: 820px; background: linear-gradient(90deg, {N} 2%, rgba(13,41,37,.35) 40%, rgba(13,41,37,.12) 100%), linear-gradient(180deg, rgba(13,41,37,.85) 0%, rgba(13,41,37,0) 22%)"></div>
{nav(L1(310,MT,LS),MT,btn("Let's Talk",BE,'#ffffff','10px'))}
<div style="position: relative; padding: 64px 0 0 64px; width: 740px; display: flex; flex-direction: column; gap: 30px"><h1 style="margin: 0; font-family: 'Young Serif', serif; font-weight: 400; font-size: 92px; line-height: 1; letter-spacing: -.01em">Build your<br>blue collar<br>legacy</h1><div style="font-size: 21px; line-height: 1.55; max-width: 540px">{LINE}</div><div style="display: flex; gap: 14px">{btn('Book a Strategy Call',MT,N,'10px')}{btn('See real results','transparent',MT,'10px',f'border: 1.5px solid {MT}')}</div></div></div>'''
cover=f'''<div style="background: {N}; color: {MT}; position: relative; overflow: hidden; height: 600px"><div style="position: absolute; inset: 0; background: {BE}; clip-path: polygon(0 82%, 100% 56%, 100% 100%, 0 100%)"></div><div style="position: absolute; left: 44px; top: 40px; font-family: 'Young Serif', serif; font-size: 100px; line-height: .98">The #2<br>Septic<br>Podcast</div><div style="position: absolute; left: 44px; right: 44px; bottom: 40px; display: flex; align-items: flex-end; justify-content: space-between; color: #ffffff"><div style="font-size: 23px; font-weight: 700">Hosted by Ashley Christian</div>{mark(96,'#ffffff',LS)}</div></div>'''
front=f'<div style="background: {N}; display: flex; align-items: center; justify-content: center">{L1(256,MT,LS)}</div>'
back=cardback('#ffffff',N,'Young Serif',f'border-bottom: 10px solid {BE}')
tile=f'''<div style="flex: 1; background: {BE}; color: #ffffff; padding: 44px; box-sizing: border-box; position: relative; overflow: hidden; display: flex; flex-direction: column; justify-content: space-between">{cutbg('right: -30px; top: -20px; width: 380px; height: 491px','#983a52')}<div style="position: relative; font-family: 'Young Serif', serif; font-size: 50px; line-height: 1.12">Everything we know, free. Or done for you, with a return you can count.</div><div style="position: relative; font-size: 19px; font-weight: 500">groundbreakermarketing.com</div></div>'''
page('Mix-InUse.dc.html','Fresh Cut logo in Night Garden colors, in use',1440,1548,'Young+Serif',MT,N,inuse(home,cover,front,back,tile))

def L5(w,c,cut):
    return f'''<svg viewBox="0 0 1330 250" style="width: {w}px; height: {round(w*250/1330)}px; display: block; flex: none" role="img" aria-label="Groundbreaker Marketing">
<g transform="translate(0 10) scale(.29)"><g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{M_BODY}"></path><path fill="{cut}" d="{M_CUT}"></path></g></g>
<text x="306" y="135" font-family="Gloock" font-size="116" fill="{c}" textLength="1018" lengthAdjust="spacingAndGlyphs">GROUNDBREAKER</text>
<text x="312" y="210" font-family="DM Sans" font-weight="500" font-size="46" letter-spacing="15" fill="{c}">MARKETING</text></svg>'''
def L5b(w,c,cut):
    return f'''<svg viewBox="0 0 1330 266" style="width: {w}px; height: {round(w*266/1330)}px; display: block; flex: none" role="img" aria-label="Groundbreaker Marketing">
<g transform="translate(0 10) scale(.29)"><g transform="translate(0 838) scale(1 -1)"><path fill="{c}" d="{M_BODY}"></path><path fill="{cut}" d="{M_CUT}"></path></g></g>
<text x="306" y="130" font-family="Gloock" font-size="144" fill="{c}" textLength="1012" lengthAdjust="spacingAndGlyphs">Groundbreaker</text>
<text x="310" y="232" font-family="Gloock" font-size="94" fill="{c}">marketing</text></svg>'''
body=f'''<div style="height: 560px; background: {N}; position: relative; overflow: hidden; display: flex; align-items: center; justify-content: center">{cutbg('right: -70px; top: -330px; width: 900px; height: 1163px','#12342e')}<div style="position: relative">{L5b(1010,MT,LS)}</div></div>
{variants([(BE,L5b(370,'#ffffff',MT)),('#ffffff',L5b(370,N,BE)),(FE,mark(150,MT,LS))])}
{typerow('Gloock','Gloock','Build your blue collar legacy',MT,N,76,'The angled cut in the GM mark is the brand shape: lime on dark green, berry on white, and oversized in backgrounds.')}
{swatches([('Night Forest',N,MT,3,'Our green, deeper'),('Pine',FE,MT,1.6,'Panels'),('Pale Mint',MT,N,2.4,'Type and light pages'),('Berry',BE,'#ffffff',1.8,'New: buttons, features'),('Lime',LS,N,.9,'A spark')])}'''
page('MixGloock-Board.dc.html','GM mark with Night Garden colors and fonts, brand board',1440,1420,'Gloock',MT,N,body)
home=f'''<div style="height: 820px; background: {N}; color: {MT}; position: relative; overflow: hidden">
<img src="{{PAIR}}" alt="Josh and Ashley Christian standing together in the woods" style="position: absolute; right: 0; top: 0; width: 700px; height: 820px; object-fit: cover; object-position: 50% 22%"><div style="position: absolute; right: 0; top: 0; width: 720px; height: 820px; background: linear-gradient(90deg, {N} 2%, rgba(13,41,37,.35) 40%, rgba(13,41,37,.12) 100%), linear-gradient(180deg, rgba(13,41,37,.85) 0%, rgba(13,41,37,0) 22%)"></div>
{nav(L5b(310,MT,LS),MT,btn("Let's Talk",BE,'#ffffff','10px'))}
<div style="position: relative; padding: 64px 0 0 64px; width: 740px; display: flex; flex-direction: column; gap: 30px"><h1 style="margin: 0; font-family: 'Gloock', serif; font-weight: 400; font-size: 104px; line-height: .98">Build your<br>blue collar<br>legacy</h1><div style="font-size: 21px; line-height: 1.55; max-width: 540px">{LINE}</div><div style="display: flex; gap: 14px">{btn('Book a Strategy Call',MT,N,'10px')}{btn('See real results','transparent',MT,'10px',f'border: 1.5px solid {MT}')}</div></div></div>'''
cover=f'''<div style="background: {N}; color: {MT}; position: relative; overflow: hidden; height: 600px"><div style="position: absolute; inset: 0; background: {BE}; clip-path: polygon(0 82%, 100% 56%, 100% 100%, 0 100%)"></div><div style="position: absolute; left: 44px; top: 40px; font-family: 'Gloock', serif; font-size: 108px; line-height: .96">The #2<br>Septic<br>Podcast</div><div style="position: absolute; left: 44px; right: 44px; bottom: 40px; display: flex; align-items: flex-end; justify-content: space-between; color: #ffffff"><div style="font-size: 23px; font-weight: 700">Hosted by Ashley Christian</div>{mark(96,'#ffffff',LS)}</div></div>'''
front=f'<div style="background: {N}; display: flex; align-items: center; justify-content: center">{L5b(256,MT,LS)}</div>'
back=cardback('#ffffff',N,'Gloock',f'border-bottom: 10px solid {BE}')
tile=f'''<div style="flex: 1; background: {BE}; color: #ffffff; padding: 44px; box-sizing: border-box; position: relative; overflow: hidden; display: flex; flex-direction: column; justify-content: space-between">{cutbg('right: -30px; top: -20px; width: 380px; height: 491px','#983a52')}<div style="position: relative; font-family: 'Gloock', serif; font-size: 58px; line-height: 1.06">Everything we know, free. Or done for you, with a return you can count.</div><div style="position: relative; font-size: 19px; font-weight: 500">groundbreakermarketing.com</div></div>'''
page('MixGloock-InUse.dc.html','GM mark with Night Garden colors and fonts, in use',1440,1548,'Gloock',MT,N,inuse(home,cover,front,back,tile))
