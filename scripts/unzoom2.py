"""Undo a camera push-in with a measured (not assumed linear) zoom curve: for frames every 0.25 s find the scale that
maps the frame onto the last frame, then render each frame with its own interpolated scale about the center."""
import subprocess, sys, numpy as np
src, dst = sys.argv[1], sys.argv[2]
W, H, FPS = 192, 108, 24
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32); n = len(F)
yy, xx = np.mgrid[0:H, 0:W]; cx, cy = W / 2, H / 2
def zoom(img, s):
    sx = np.clip(((xx - cx) / s + cx).round().astype(int), 0, W - 1); sy = np.clip(((yy - cy) / s + cy).round().astype(int), 0, H - 1)
    return img[sy, sx]
last = F[-1]; m = (slice(12, -12), slice(20, -20))
ts, ss = [], []
for k in range(0, n, 6):
    errs = [(np.mean(np.abs(zoom(F[k], s)[m] - last[m])), s) for s in np.arange(1.0, 1.35, 0.005)]
    ts.append(k); ss.append(min(errs)[1])
ss = np.maximum.accumulate(np.array(ss)[::-1])[::-1]  # zoom needed shrinks over time
per = np.interp(np.arange(n), ts, ss)
print("scale curve:", " ".join(f"{s:.3f}" for s in ss))
# render: write per-frame PNGs scaled and cropped with ffmpeg via a sendcmd-free route: python + ffmpeg pipes
import shutil, os, tempfile
tmp = tempfile.mkdtemp(dir=os.path.dirname(dst) or ".")
subprocess.run(["ffmpeg", "-v", "error", "-i", src, f"{tmp}/f%04d.png"], check=True)
for i in range(n):
    s = per[i]; w = int(round(1280 * s / 2) * 2); h = int(round(720 * s / 2) * 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/f{i+1:04d}.png", "-vf", f"scale={w}:{h},crop=1280:720:{(w-1280)//2}:{(h-720)//2}", f"{tmp}/g{i+1:04d}.png"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{tmp}/g%04d.png", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", dst], check=True)
shutil.rmtree(tmp)
