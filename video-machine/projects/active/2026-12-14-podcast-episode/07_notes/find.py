import json,sys,re
b='/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-14-podcast-episode/'
w=json.load(open(b+'02_audio/words/150718.json'))['words']
n=[re.sub(r'[^a-z0-9$]','',x['word'].lower()) for x in w]
lo=float(sys.argv[1]) if sys.argv[1][0].isdigit() else 0
for ph in sys.argv[2:]:
    p=[re.sub(r'[^a-z0-9$]','',t.lower()) for t in ph.split()]
    for i in range(len(n)-len(p)):
        if n[i:i+len(p)]==p:
            print(ph,'-> first',i,'last',i+len(p)-1,'@%.1f-%.1f'%(w[i]['start'],w[i+len(p)-1]['end']))
