import json,sys
b='/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-14-podcast-episode/'
w=json.load(open(b+'02_audio/words/150718.json'))['words']
for a in sys.argv[1:]:
    i=int(a)
    print(a,'@%.1f'%w[i]['start'],' '.join(x['word'] for x in w[max(0,i-6):i]),'[[',' '.join(x['word'] for x in w[i:i+8]))
