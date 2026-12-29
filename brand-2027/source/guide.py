import json,subprocess,os,re
src=open('mix5.py').read(); exec(src.split('# ================= 1 FRESH CUT')[0])
exec('def L5b('+src.split('def L5b(')[1].split('\nbody=')[0])
exec('def cutbg('+src.split('def cutbg(')[1].split('\n')[0])
N,PI,MT,BE,LS,W='#0d2925','#2c5a4d','#ddf4ec','#8c2f47','#cdec60','#ffffff'
PG=[]; TOTAL=13
G="font-family: 'Gloock', serif; font-weight: 400"
def H(t,s=52,c=''): return f'<h1 style="margin: 0; {G}; font-size: {s}px; line-height: 1.04; {c}">{t}</h1>'
def h2(t,s=24): return f'<h2 style="margin: 0; {G}; font-size: {s}px; line-height: 1.15">{t}</h2>'
def P(t,s=16.5,c=''): return f'<div style="font-size: {s}px; line-height: 1.5; {c}">{t}</div>'
def col(*x,gap=14,c=''): return f'<div style="display: flex; flex-direction: column; gap: {gap}px; min-width: 0; {c}">{"".join(x)}</div>'
def grid(n,*x,gap=24,c=''): return f'<div style="display: grid; grid-template-columns: {n if isinstance(n,str) else f"repeat({n}, minmax(0, 1fr))"}; gap: {gap}px; {c}">{"".join(x)}</div>'
def box(bg,inner,h,c=''): return f'<div style="background: {bg}; height: {h}px; display: flex; align-items: center; justify-content: center; position: relative; overflow: hidden; {c}">{inner}</div>'
def cap(t): return P(t,15)
def pg(slug,title,body,bg=W,fg=N,foot=True):
    n=len(PG)+1
    f=f'<div style="position: absolute; left: 56px; right: 56px; bottom: 26px; display: flex; justify-content: space-between; font-size: 13px"><span>Groundbreaker Marketing brand guide</span><span>{n}</span></div>' if foot else ''
    PG.append((slug,title,bg,fg,f'<div style="position: relative; width: 1056px; height: 816px; box-sizing: border-box; padding: 52px 56px 64px; overflow: hidden">{body}{f}</div>'))
S_="display: flex; flex-direction: column; gap: 30px"

pg('Cover','Cover',f'''{cutbg('right: -60px; top: -120px; width: 860px; height: 1111px','#12342e')}
<div style="position: relative; height: 100%; display: flex; flex-direction: column; justify-content: space-between">{L5b(430,MT,LS)}<div>{H('Brand guide',124)}{P('How Groundbreaker looks and sounds, everywhere we show up.',22,'margin-top: 22px')}</div>{P('Version 1 · December 29, 2026',16)}</div>''',N,MT,False)

pg('Who','Who we are',f'''<div style="{S_}">{H('We teach it, we do it, we count it')}
{grid('1.15fr 1fr',col(h2('Mission'),P('We help Septic companies get more calls, and we prove those results with real numbers.',20),h2('Vision'),P('To make real marketing education accessible to all Septic companies.',20),h2('Who we talk to'),P('Owners of septic and excavation companies. Busy, practical, and tired of paying for marketing they can&#39;t check.',18)),
col(h2('What people should think of'),*[f'<div style="background: {MT}; padding: 15px 20px; font-size: 19px; font-weight: 700">{t}</div>' for t in ('Trust','Teaching','Septic expertise','Industry connection')],gap=12),gap=56)}
<div style="background: {N}; color: {MT}; padding: 28px 32px">{P('The belief we push back on',16,'font-weight: 700; margin-bottom: 8px')}<div style="{G}; font-size: 31px; line-height: 1.15">Marketing is like gambling: you pay and hope it works out.</div></div></div>''')

pg('Voice','How we sound',f'''<div style="{S_}">{H('Plain words, real numbers')}
{grid(2,col(h2('The brand line'),P('For the website and handouts. Use it word for word.',15),f'<div style="background: {MT}; padding: 22px 24px; font-size: 19px; line-height: 1.45; font-weight: 500">{LINE}</div>'),col(h2('The short hook'),P('For ads, social posts and the first line of a video.',15),f'<div style="background: {BE}; color: {W}; padding: 22px 24px; {G}; font-size: 28px; line-height: 1.18">Everything we know, free. Or done for you, with a return you can count.</div>'),gap=40)}
{grid(2,col(h2('Do'),P('Talk to the owner about what they get.<br>Say calls, jobs and dollars.<br>Give the number, the time period and what it was before.<br>Use US spelling: organized, license, color.<br>Teach something they can use today.')),col(h2('Don&#39;t'),P('Use em dashes. Use a period, comma or colon.<br>Lead with clicks and impressions.<br>Explain how we made the piece.<br>Repeat a signature line on a second page.<br>Make septic jokes that are crude or cheesy.')),gap=40)}</div>''')

logo=L5b(620,N,BE)
pg('Logo','The logo',f'''<div style="{S_}">{H('The logo')}
<div style="background: {MT}; height: 330px; display: flex; align-items: center; justify-content: center"><div style="border: 1.5px dashed {PI}; padding: 41px">{logo}</div></div>
{grid(3,col(h2('Two parts'),P('The GM mark and the name. Keep them together, in this size and spacing. The mark can stand alone. The name can&#39;t.')),col(h2('Clear space'),P('Leave open space on every side equal to a third of the mark&#39;s width. That is the dashed line above.')),col(h2('Smallest size'),P('Full logo: 140 px on screen, 1.25 in. in print. Smaller than that, use the GM mark alone, down to 16 px or 0.25 in.')),gap=36)}</div>''')

def v(bg,x,t,h=168): return col(box(bg,x,h,f'box-shadow: inset 0 0 0 1px rgba(13,41,37,.18)' if bg==W else ''),cap(t),gap=9)
pg('Versions','Logo versions',f'''<div style="{S_}; gap: 24px">{H('Pick the version by the background')}
{grid(3,v(N,L5b(256,MT,LS),'<b>on-dark.</b> Night Forest, Pine or a dark photo. Use this one first.'),v(W,L5b(256,N,BE),'<b>on-light.</b> White or Pale Mint.'),v(BE,L5b(256,W,MT),'<b>on-berry.</b> Berry only.'),v(W,L5b(256,N,N),'<b>one-color-dark.</b> One-color print, stamps, invoices.'),v(PI,L5b(256,W,W),'<b>one-color-white.</b> Engraving, vinyl, one-color shirts.'),col(grid(2,box(N,mark(84,MT,LS),168),box(BE,mark(84,W,LS),168),gap=8),cap('<b>Profile pictures.</b> Green is the main one. Berry is for the podcast.'),gap=9),gap=24)}
{P('<b>Which file?</b> SVG for websites. PDF for printers and sign shops. PNG for email, slides and social. The names in bold match the file names.',16)}</div>''')

def d(x,t,bg=MT): return col(box(bg,x,196),cap(t),gap=9)
old=f'<div style="display: flex; align-items: center; gap: 12px">{mark(58,N,BE)}<div style="font-weight: 700; font-size: 25px; line-height: 1.05">Groundbreaker<br>Marketing</div></div>'
leafs=''.join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0C10 -26 38 -34 66 -26C56 0 28 12 0 0Z" fill="{PI}"></path></g>' for x,y,r in((40,150,-60),(60,160,-10),(230,46,20),(250,60,70)))
pg('Donts','Logo mistakes',f'''<div style="{S_}">{H('Please don&#39;t')}
{grid(3,d(f'<div style="transform: scale(1.12,.62)">{L5b(250,N,BE)}</div>','Stretch or squash it.'),d(L5b(250,PI,'#e8935a'),'Make up new colors.'),d(old,'Use the old lettering.'),d(L5b(250,LS,LS),'Put lime or white on Pale Mint. It disappears.'),d(f'<svg viewBox="0 0 300 196" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%">{leafs}</svg><div style="position: relative">{L5b(230,N,BE)}</div>','Add leaves, ferns, shadows or outlines.'),d(f'<img src="{{HERO}}" alt="Busy job site photo" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover"><div style="position: relative">{L5b(250,W,LS)}</div>','Set it on a busy photo. Darken the photo first, or use a solid panel.'),gap=26)}</div>''')

def sw(n,hx,rgb,cm,use,fg,b=''): return f'<div style="background: {hx}; color: {fg}; padding: 20px 18px; box-sizing: border-box; height: 430px; display: flex; flex-direction: column; justify-content: space-between; {b}"><div style="{G}; font-size: 27px; line-height: 1.05">{n}</div><div style="font-size: 15px; line-height: 1.55"><b>{hx.upper()}</b><br>RGB {rgb}<br>CMYK {cm}<br><br>{use}</div></div>'
pg('Colors','Colors',f'''<div style="{S_}">{H('Five colors')}
{grid('1.2fr 1.12fr 1.2fr 1.12fr 1fr',sw('Night Forest',N,'13, 41, 37','84, 51, 64, 65','Main background and all dark text',MT),sw('Pine',PI,'44, 90, 77','82, 39, 64, 29','Second green: panels, charts, icons',W),sw('Pale Mint',MT,'221, 244, 236','11, 2, 6, 0','Light backgrounds, and type on dark green',N),sw('Berry',BE,'140, 47, 71','22, 89, 47, 25','The accent: key button, features',W),sw('Lime',LS,'205, 236, 96','20, 0, 65, 0','The cut in the GM mark, small highlights',N),gap=0)}
{grid(2,P('White is always fine as a page or card color. Use Night Forest for dark text, never pure black.'),P('CMYK values are a starting point. Ask for a printed proof before a big order, above all for lime, which prints duller than it looks on screen.'),gap=40)}</div>''')

def pair(bg,fg,r,ok): return f'<div style="background: {bg}; color: {fg}; padding: 13px 16px; display: flex; justify-content: space-between; font-size: 16px; font-weight: 700; box-shadow: inset 0 0 0 1px rgba(13,41,37,.14)"><span>{ok}</span><span>{r}</span></div>'
pg('ColorUse','Using color',f'''<div style="{S_}; gap: 26px">{H('Green and mint do the work')}
<div style="display: flex; height: 120px; font-size: 16px; font-weight: 700"><div style="width: 45%; background: {N}; color: {MT}; padding: 16px; box-sizing: border-box">Night Forest and Pine, about 45%</div><div style="width: 42%; background: {MT}; padding: 16px; box-sizing: border-box">Pale Mint and white, about 42%</div><div style="width: 10%; background: {BE}; color: {W}; padding: 16px 10px; box-sizing: border-box">Berry, 10%</div><div style="width: 3%; background: {LS}"></div></div>
{P('The last sliver is lime, about 3%.',15,'margin-top: -14px')}
{grid(2,col(h2('Berry: one moment at a time'),P('Use berry for the one thing you want noticed: the &ldquo;Let&#39;s Talk&rdquo; button, the podcast cover, or one feature graphic. If two things on a screen are berry, turn one back to green.'),h2('Lime: a spark'),P('Lime lives in the GM mark. It can also mark the best bar in a chart. It is not a background or a button color.'),h2('Keep berry and Pine apart'),P('They are equally dark, so side by side they blur together, and they look alike to someone who is colorblind. Put mint, white or Night Forest between them.')),
col(h2('Pairs that read well'),pair(N,MT,'13.4 to 1','Mint on Night Forest'),pair(W,N,'15.4 to 1','Night Forest on white'),pair(MT,N,'13.4 to 1','Night Forest on mint'),pair(BE,W,'8.0 to 1','White on berry'),pair(MT,BE,'7.0 to 1','Berry on mint'),pair(PI,W,'7.8 to 1','White on Pine'),P('<b>Never for words:</b> berry on either green, lime on mint or white. Normal text needs at least 4.5 to 1.',15),gap=9),gap=44)}</div>''')

pg('Type','Type',f'''<div style="{S_}; gap: 26px">{H('Two fonts')}
{grid(2,f'<div style="background: {N}; color: {MT}; padding: 28px; box-sizing: border-box; height: 262px; display: flex; flex-direction: column; justify-content: space-between"><div style="{G}; font-size: 84px; line-height: 1">Gloock</div><div>{P("Headlines, big numbers, names. One weight only: never bold it or slant it. Upper and lowercase, not all capitals.",16.5)}</div></div>',f'<div style="background: {MT}; padding: 28px; box-sizing: border-box; height: 262px; display: flex; flex-direction: column; justify-content: space-between"><div style="font-size: 78px; line-height: 1; font-weight: 700; letter-spacing: -.03em">DM Sans</div><div>{P("Everything else: paragraphs, buttons, menus, captions. Regular for reading, Medium for menus, Bold for buttons and labels.",16.5)}</div></div>',gap=24)}
{grid('1.25fr 1fr',col(f'<div style="{G}; font-size: 58px; line-height: 1">Page headline</div>',f'<div style="{G}; font-size: 32px; line-height: 1.1">Section headline</div>',P('Body text is DM Sans Regular, 16 to 19 px on screen, with room between the lines so it is easy to read on a phone.',18),f'<div>{btn("Book a Strategy Call",N,W,"10px")}</div>',gap=15),col(h2('Good to know'),P('Set Gloock at 24 px or bigger. Its thin strokes fade when it is small.<br><br>Both fonts are free on Google Fonts, for web and print.<br><br>Where you can&#39;t add fonts, such as email or Word, use Georgia for headlines and Arial for the rest.')),gap=48)}</div>''')

pg('Shape','The cut',f'''<div style="{S_}; gap: 26px">{H('The cut is our shape')}
{grid('0.8fr 1.2fr',box(N,mark(230,PI,LS),300),box(N,cutbg('right: -20px; top: -86px; width: 420px; height: 543px',PI)+f'<div style="position: absolute; left: 28px; top: 28px; {G}; font-size: 40px; line-height: 1.05; color: {MT}">Bigger than<br>the page</div>',300),gap=24)}
{grid(3,col(h2('Where it comes from'),P('The angled piece of the GM mark, the part that is lime. It rises left to right.')),col(h2('How to use it'),P('Make it large and let it run off the edge. Keep it one shade away from the background so words stay easy to read.')),col(h2('Also works as'),P('A corner cut on a photo, or a slanted color block like the one on the podcast cover. One cut per piece.')),gap=36)}
<div style="background: {MT}; padding: 20px 24px">{P('<b>No leaves or ferns.</b> The cut does that job now. Skip drop shadows, gradients and clip art too.',17)}</div></div>''')

pg('Photos','Photos',f'''<div style="{S_}; gap: 24px">{H('Real people, real dirt')}
{grid('1fr 1.55fr',col('<img src="{PAIR}" alt="Josh and Ashley Christian in the woods" style="width: 100%; height: 372px; object-fit: cover; object-position: 50% 25%; display: block">',cap('<b>People.</b> Outside, natural light, darker tones. Eyes to the camera and an easy smile.'),gap=9),col('<img src="{HERO}" alt="Excavators digging for a septic install" style="width: 100%; height: 372px; object-fit: cover; object-position: 60% 50%; display: block">',cap('<b>Jobs.</b> Actual clients, crews, trucks and holes in the ground. Get the client&#39;s OK before using their job.'),gap=9),gap=24)}
{grid(2,col(h2('Do'),P('Use our own photos and our clients&#39; photos.<br>Lay Night Forest over a photo when words sit on it.<br>Leave open space on one side for the headline.')),col(h2('Don&#39;t'),P('Use stock photos of offices, handshakes or laptops.<br>Use AI-made people or job sites.<br>Tint faces green. Darken the edges instead.')),gap=40)}</div>''')

web=f'''<div style="height: 292px; background: {N}; color: {MT}; position: relative; overflow: hidden"><img src="{{PAIR}}" alt="Josh and Ashley Christian on the homepage" style="position: absolute; right: 0; top: 0; width: 400px; height: 292px; object-fit: cover; object-position: 50% 22%"><div style="position: absolute; right: 0; top: 0; width: 402px; height: 292px; background: linear-gradient(90deg, {N} 1%, rgba(13,41,37,.1) 60%)"></div><div style="position: relative; padding: 24px 28px; display: flex; justify-content: space-between; align-items: center">{L5b(180,MT,LS)}<span style="background: {BE}; color: {W}; border-radius: 8px; padding: 10px 18px; font-size: 14px; font-weight: 700">Let&#39;s Talk</span></div><div style="position: relative; padding: 0 28px; width: 480px">{H('Build your blue collar legacy',54)}<div style="margin-top: 20px"><span style="display: inline-block; background: {MT}; color: {N}; border-radius: 8px; padding: 12px 20px; font-size: 15px; font-weight: 700">Book a Strategy Call</span></div></div></div>'''
def cov(s): return f'''<div style="width: {s}px; height: {s}px; background: {N}; color: {MT}; position: relative; overflow: hidden; flex: none"><div style="position: absolute; inset: 0; background: {BE}; clip-path: polygon(0 82%, 100% 56%, 100% 100%, 0 100%)"></div><div style="position: absolute; left: 7%; top: 6%; {G}; font-size: {round(s*.18)}px; line-height: .96">The #2<br>Septic<br>Podcast</div><div style="position: absolute; right: 7%; bottom: 7%">{mark(round(s*.16),W,LS)}</div></div>'''
post=f'<div style="height: 214px; background: {MT}; padding: 24px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><div style="font-size: 14px; font-weight: 700">Whippoorwill Septic, East Texas</div><div><div style="{G}; font-size: 74px; line-height: .9">177</div><div style="font-size: 15px; line-height: 1.35; font-weight: 500; margin-top: 8px">calls from Google in 90 days, up from 91 a year earlier</div></div>{mark(34,N,BE)}</div>'
q=f'<div style="height: 214px; background: {BE}; color: {W}; padding: 24px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><div style="{G}; font-size: 33px; line-height: 1.08">Everything we know, free.</div>{mark(34,W,LS)}</div>'
pg('Screen','On screen',f'''<div style="{S_}; gap: 20px">{H('On screen')}
{col(web,cap('<b>Website.</b> Night Forest up top, mint and white below. Berry on &ldquo;Let&#39;s Talk&rdquo; only; the main button in the page is mint.'),gap=9)}
{grid('214px 1fr 1fr',cov(214),post,q,gap=24)}{P('<b>Podcast and social.</b> Proof posts go on mint: one big number, the client&#39;s name, the time period and the &ldquo;before.&rdquo; Save berry for the podcast and the hook.',15,'margin-top: -10px')}</div>''')

tee=f'<svg viewBox="0 0 300 280" aria-hidden="true" style="position: absolute; left: 50%; top: 12px; width: 268px; height: 250px; margin-left: -134px"><path d="M104 14C120 36 180 36 196 14L246 34L290 96L248 124L232 104L232 270L68 270L68 104L52 124L10 96L54 34Z" fill="{N}"></path></svg>'
card=f'<div style="width: 236px; height: 135px; background: {N}; display: flex; align-items: center; justify-content: center">{L5b(186,MT,LS)}</div>'
card2=f'<div style="width: 236px; height: 135px; background: {W}; border-bottom: 7px solid {BE}; box-sizing: border-box; padding: 16px; display: flex; flex-direction: column; justify-content: space-between"><div style="{G}; font-size: 24px">Ashley Christian</div><div style="font-size: 12px; line-height: 1.45">Septic and excavation marketing<br>groundbreakermarketing.com</div></div>'
ban=f'<div style="width: 170px; height: 270px; background: {N}; color: {MT}; position: relative; overflow: hidden; box-sizing: border-box; padding: 18px 16px"><div style="position: absolute; inset: 0; background: {BE}; clip-path: polygon(0 84%, 100% 70%, 100% 100%, 0 100%)"></div>{L5b(136,MT,LS)}<div style="{G}; font-size: 30px; line-height: 1.02; margin-top: 26px">Build your blue collar legacy</div></div>'
pg('Print','In print and checklist',f'''<div style="{S_}; gap: 24px">{H('In print, and before you send')}
{grid('1.05fr 1fr 0.9fr',col(box(MT,f'<div style="display: flex; flex-direction: column; gap: 14px">{card}{card2}</div>',312),cap('<b>Business cards.</b> Logo side dark, name side white.'),gap=9),col(box(MT,tee+f'<div style="position: relative; margin-top: -40px">{mark(88,MT,LS)}</div>',312),cap('<b>Shirts and hats.</b> GM mark alone. Embroidery loses the thin letters.'),gap=9),col(box(MT,ban,312),cap('<b>Booth banners.</b> Logo at eye level, one line big enough to read from the aisle.'),gap=9),gap=24)}
<div style="background: {N}; color: {MT}; padding: 26px 30px">{h2('Six quick checks')}{grid(2,P('1. Is it the logo version for this background?<br>2. Is there only one berry thing?<br>3. Are headlines in Gloock and the rest in DM Sans?',16.5),P('4. Does every number have a time period and a &ldquo;before&rdquo;?<br>5. No em dashes, no leaves, no stock photos?<br>6. Would a septic owner get it in five seconds?',16.5),gap=36,c='margin-top: 14px')}</div></div>''')
assert len(PG)==TOTAL,len(PG)

F='Gloock'
for i,(s,t,bg,fg,b) in enumerate(PG,1): page(f'Guide{i:02d}-{s}.dc.html','Brand guide: '+t,1056,816,F,bg,fg,b)
R='file:///Users/ashley_1/apps/groundbreaker-website/public/'
b=''.join(f'<section style="width:1056px;height:816px;overflow:hidden;background:{bg};color:{fg};break-after:page">{x}</section>' for _,_,bg,fg,x in PG)
b=b.replace('{HERO}',R+'media/septic-install-excavators-home-hero-poster.webp').replace('{PAIR}',R+'brand/josh-and-ashley-christian-groundbreaker-marketing.jpg')
open('guide.html','w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Groundbreaker Marketing Brand Guide</title><link rel="stylesheet" href="{(GF%F).replace("display=swap","display=block")}"><style>@page{{size:11in 8.5in;margin:0}}*{{-webkit-print-color-adjust:exact}}a{{color:inherit;text-decoration:none}}body{{margin:0;font-family:"DM Sans",sans-serif}}section:last-child{{break-after:auto!important}}</style>{b}</html>')
d=json.load(open('canvas/project/canvas.json')); d['pages']=[{'id':'options','name':'Options'},{'id':'guide','name':'Brand guide'}]
for k in d['boards'].values(): k['page']='options'
for k in d['notes'].values(): k['page']='options'
d['boards']={k:x for k,x in d['boards'].items() if not k.startswith('Guide')}; d['order']=[o for o in d['order'] if not o.startswith('Guide')]
for i,(s,t,*_) in enumerate(PG): 
    k=f'Guide{i+1:02d}-{s}.dc.html'; d['boards'][k]={'x':(i%3)*1136,'y':(i//3)*936,'w':1056,'h':816,'title':f'{i+1}. {t}','page':'guide'}; d['order'].append(k)
d['launch']={'view':'canvas','page':'guide'}
json.dump(d,open('canvas/project/canvas.json','w'),indent=1)
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",'--headless=new','--disable-gpu','--allow-file-access-from-files',f'--user-data-dir={S}/cp','--virtual-time-budget=8000','--no-pdf-header-footer',f'--print-to-pdf={S}/guide.pdf',f'file://{S}/guide.html'],stderr=subprocess.DEVNULL)
