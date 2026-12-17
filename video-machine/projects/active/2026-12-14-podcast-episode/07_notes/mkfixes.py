import json,re
b='/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-14-podcast-episode/'
w=json.load(open(b+'02_audio/words/150718.json'))['words']
def core(t): return re.sub(r'[^A-Za-z0-9$&\'-]','',t)
def split(t):
    m=re.match(r'^(\W*)(.*?)(\W*)$',t.strip()); return m.groups()
SIMPLE={'i':'I',"i'm":"I'm","i've":"I've","i'd":"I'd","i'll":"I'll","dp":"DEP","dep":"DEP","dep's":"DEP's","ai":"AI","florida":"Florida","tampa":"Tampa","georgia":"Georgia","arizona":"Arizona","ohio":"Ohio","facebook":"Facebook","frankenstein":"Frankenstein","okeechobee":"Okeechobee","lehigh":"Lehigh","sally":"Sally","jason":"Jason","ashley":"Ashley","jon":"Jon","avon":"Avon","park":None,"dmaps":"BMAPs","cbods":"CBODs","tsss":"TSSs","tss":"TSS","adhd":"ADHD","llc":"LLC","nimby":"NIMBY","bbb":"BBB","frack":"frac","frat":"frac","track":None,"daft":"DAF","jason's":"Jason's","hardy":"Hardee","lucie":"Lucie","highlands":"Highlands","grayson":"Gascon","ryan":"Ryan","muckraker":"MuckRaker","zeolite":"zeolite","sean":"Sean","st":"St.","pizza":"pizza"}
fx={}
n=len(w)
for i,x in enumerate(w):
    pre,c,post=split(x['word']); l=c.lower()
    if l in SIMPLE and SIMPLE[l] and SIMPLE[l]!=c:
        if l=='frat' and not (i+1<n and 'tank' in w[i+1]['word'].lower()): continue
        if l=='frack' and False: continue
        fx[i]=pre+SIMPLE[l]+post
# phrases
txt=[core(x['word']).lower() for x in w]
def phrase(seq,rep):
    k=len(seq)
    for i in range(n-k+1):
        if txt[i:i+k]==seq:
            for j,r in enumerate(rep):
                pre,c,post=split(w[i+j]['word']); fx[i+j]=pre+r+post if r else ''
            print('phrase',seq,i)
phrase(['deep','watering'],['dewatering',''])
phrase(['deep','watering','unit'],['dewatering','','unit'])
phrase(['handy','watering'],['dewatering',''])
phrase(['obi','chobi'],['Okeechobee',''])
phrase(['p','&jd','watering'],['P&J','','Watering'])
phrase(['track','tank'],['frac','tank'])
for i in range(n-3):
    if txt[i]=='46': print('46 at',i,[w[j]['word'] for j in range(i,i+6)])
    if txt[i] in('end','dee','d') and txt[i+1] in('around','to') : print('end around',i,[w[j]['word'] for j in range(i-2,i+5)])
json.dump({str(k):v for k,v in sorted(fx.items())},open(b+'07_notes/fixes-auto.json','w'),indent=0)
print(len(fx))
