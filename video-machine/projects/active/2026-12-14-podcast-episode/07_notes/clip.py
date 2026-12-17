import json,sys
b='/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-14-podcast-episode/'
w=json.load(open(b+'02_audio/words/150718.json'))['words']
for a in sys.argv[1:]:
    s,e=map(int,a.split('-'))
    print('%s  %.1fs  | %s ... %s | next: %s'%(a,w[e]['end']-w[s]['start'],' '.join(x['word'] for x in w[s:s+9]),' '.join(x['word'] for x in w[e-6:e+1]),' '.join(x['word'] for x in w[e+1:e+4])))
