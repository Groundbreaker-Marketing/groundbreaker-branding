import subprocess, sys
# usage: facesheet.py video out.jpg crop(w:h:x:y) t1 t2 ... ; 6 per row, each labeled by time
v, out, crop = sys.argv[1], sys.argv[2], sys.argv[3]
ts = sys.argv[4:]
files = []
for i, t in enumerate(ts):
    f = out + '.%d.jpg' % i
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', t, '-i', v, '-frames:v', '1', '-vf',
                    'crop=%s,scale=320:-1,drawtext=text=%s:x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6' % (crop, t), f], check=True)
    files.append(f)
rows = [files[i:i + 6] for i in range(0, len(files), 6)]
rf = []
for j, r in enumerate(rows):
    while len(r) < 6:
        r.append(r[0])
    o = out + '.row%d.jpg' % j
    cmd = ['ffmpeg', '-y', '-v', 'error']
    for f in r:
        cmd += ['-i', f]
    cmd += ['-filter_complex', 'hstack=6', '-frames:v', '1', o]
    subprocess.run(cmd, check=True)
    rf.append(o)
cmd = ['ffmpeg', '-y', '-v', 'error']
for f in rf:
    cmd += ['-i', f]
cmd += ['-filter_complex', 'vstack=%d' % len(rf), '-frames:v', '1', out]
subprocess.run(cmd, check=True)
