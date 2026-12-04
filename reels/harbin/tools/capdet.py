import subprocess, sys, numpy as np
# China News captions: red marker bar at x 90-108, y 776-952; report caption-free intervals (>= 1.2 s) at 5 fps
f = sys.argv[1]; W, H = 1920, 1080
p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-vf', 'fps=5', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fr = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
res = []
for im in fr:
    reg = im[770:960, 86:112].astype(int)
    red = ((reg[..., 0] > 150) & (reg[..., 1] < 90) & (reg[..., 2] < 110)).sum()
    res.append(red > 150)
free = []; cur = None
for i, c in enumerate(res):
    tt = i / 5
    if not c:
        if cur is None: cur = tt
    elif cur is not None:
        if tt - cur >= 1.2: free.append((cur, tt))
        cur = None
if cur is not None and len(res) / 5 - cur >= 1.2: free.append((cur, len(res) / 5))
print(f, ' '.join(f'{a:.1f}-{b:.1f}' for a, b in free))
