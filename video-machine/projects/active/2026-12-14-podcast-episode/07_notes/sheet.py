import subprocess, sys
# usage: sheet.py video out.jpg t1 t2 ... (4 per row, 640 wide)
v, out = sys.argv[1], sys.argv[2]
ts = [float(t) for t in sys.argv[3:]]
files = []
for i, t in enumerate(ts):
    f = out + '.%d.jpg' % i
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', v, '-frames:v', '1', '-vf', 'scale=640:360', f], check=True)
    files.append(f)
rows = [files[i:i + 4] for i in range(0, len(files), 4)]
rf = []
for j, r in enumerate(rows):
    while len(r) < 4:
        r.append(r[0])
    o = out + '.row%d.jpg' % j
    cmd = ['ffmpeg', '-y', '-v', 'error']
    for f in r:
        cmd += ['-i', f]
    cmd += ['-filter_complex', 'hstack=4', '-frames:v', '1', o]
    subprocess.run(cmd, check=True)
    rf.append(o)
cmd = ['ffmpeg', '-y', '-v', 'error']
for f in rf:
    cmd += ['-i', f]
cmd += ['-filter_complex', 'vstack=%d' % len(rf), '-frames:v', '1', out]
subprocess.run(cmd, check=True)
