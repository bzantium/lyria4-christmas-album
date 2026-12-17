"""Find the most seamless loop in a clip (video-texture style): compare every late frame with every early frame
on small grayscale thumbnails and pick the pair with the least difference, keeping the loop at least MIN seconds long."""
import subprocess, sys, json, numpy as np
def frames(path, w=96, h=54):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
def best(path, fps=24, min_len=4.0):
    F = frames(path); n = len(F); flat = F.reshape(n, -1)
    # also compare motion: frame differences, so the cut keeps the same direction of movement
    D = np.full((n, n), np.inf)
    for j in range(0, int(n * 0.45)):
        for i in range(j + int(min_len * fps), n - 1):
            pos = np.mean(np.abs(flat[i] - flat[j]))
            mot = np.mean(np.abs((flat[i + 1] - flat[i]) - (flat[j + 1] - flat[j])))
            D[i, j] = pos + 0.5 * mot
    i, j = np.unravel_index(np.argmin(D), D.shape)
    naive = np.mean(np.abs(flat[n - 1] - flat[0]))
    return {"start": j / fps, "end": i / fps, "score": float(D[i, j]), "naive_end_to_start": float(naive), "len": (i - j) / fps}
def seam(path):
    """S4 metric: mean abs difference (0-255) between the last and first frame of an already-looped clip."""
    F = frames(path); return float(np.mean(np.abs(F[-1] - F[0])))
if __name__ == "__main__":
    if sys.argv[1] == "--seam":
        for p in sys.argv[2:]: print(p, round(seam(p), 2))
    else:
        print(json.dumps(best(sys.argv[1])))
