import subprocess, sys
import numpy as np
b = '/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-14-podcast-episode/01_footage/zoom-people/'
t0, t1 = float(sys.argv[1]), float(sys.argv[2])
step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
tr = {'ash': '150718-ashley-christian.m4a', 'jon': '150718-jonjouvenaux.m4a', 'jas': '150718-all-about-septic.m4a'}
data = {}
for k, f in tr.items():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', b + f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    data[k] = np.frombuffer(raw, dtype=np.float32)
n = int((t1 - t0) / step)
for i in range(n):
    row = []
    for k in tr:
        s = data[k][int(i * step * 16000):int((i + 1) * step * 16000)]
        row.append('%s %6.1f' % (k, 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9) if len(s) else -99))
    print('%.2f  %s' % (t0 + i * step, '   '.join(row)))
