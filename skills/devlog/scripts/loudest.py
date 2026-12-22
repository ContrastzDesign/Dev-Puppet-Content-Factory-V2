#!/usr/bin/env python3
"""Where is the loudest moment of a sound? Use it to put a meme sound's hit on the right frame.

  loudest.py <audio or video file> [window_seconds]

Prints the level (dB) of every window (default 0.02 s), then the first moment the sound is
within 20 dB of its loudest (the onset) and the loudest window. Needs ffmpeg.

In the edit: data-start = hit time - (loudest - data-media-start).
"""
import array, math, subprocess, sys

SR = 48000


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    win = float(sys.argv[2]) if len(sys.argv) > 2 else 0.02
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = array.array("h")
    a.frombytes(raw[:len(raw) // 2 * 2])
    n = max(1, int(SR * win))
    rows = []
    for i in range(0, len(a) - n + 1, n):
        seg = a[i:i + n]
        r = math.sqrt(sum(x * x for x in seg) / n) / 32768.0
        rows.append((i / SR, 20 * math.log10(r) if r > 0 else -99.0))
    if not rows:
        sys.exit("No sound found in " + path)
    cells = ["%.2f:%5.1f" % row for row in rows]
    for i in range(0, len(cells), 10):
        print("  ".join(cells[i:i + 10]))
    top_t, top_db = max(rows, key=lambda row: row[1])
    onset = next(t for t, d in rows if d > top_db - 20)
    peak = max(abs(x) for x in a) / 32768.0
    print("\nlength  %.2f s" % (len(a) / SR))
    print("onset   %.2f s" % onset)
    print("loudest %.2f s (%.1f dB)" % (top_t, top_db))
    print("peak    %.1f dB" % (20 * math.log10(peak) if peak > 0 else -99.0))


if __name__ == "__main__":
    main()
