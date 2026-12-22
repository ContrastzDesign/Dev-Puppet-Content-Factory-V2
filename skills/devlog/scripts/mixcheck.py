#!/usr/bin/env python3
"""Is the voice still on top of the music and effects? A check for when nobody can listen.

  mixcheck.py <hyperframes_project_dir> <render.mp4>

Rebuilds the voice track from the project's voice clips (every <audio> in index.html whose id
starts with "vo-"), subtracts it from the render, and prints, for every 0.1 s: the level of the
whole mix, of the voice, and of everything else (an estimate). A window is flagged when the voice
is speaking and the rest comes within 3 dB of it.

Flags in the gaps between words, and on a hit the viewer is meant to hear, are fine. A run of
flags under a spoken line is not: lower that sound. Needs ffmpeg. It measures; it does not listen.
"""
import math, re, struct, subprocess, sys

SR = 8000


def pcm(args):
    raw = subprocess.run(["ffmpeg", "-v", "error"] + args + ["-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    return struct.unpack("<%dh" % (len(raw) // 2), raw[:len(raw) // 2 * 2])


def db(seg):
    r = math.sqrt(sum(x * x for x in seg) / max(1, len(seg))) / 32768
    return 20 * math.log10(r) if r > 1e-7 else -120.0


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    proj, render = sys.argv[1], sys.argv[2]
    html = open(proj + "/index.html", encoding="utf-8").read()
    clips = []
    for m in re.finditer(r'<audio id="vo-[^"]+"[^>]*>', html):
        tag = m.group(0)

        def get(key, default=None):
            found = re.search(key + r'="([^"]+)"', tag)
            return found.group(1) if found else default
        clips.append((get("src"), float(get("data-start")), float(get("data-duration")),
                      float(get("data-media-start", "0")), float(get("data-volume", "1"))))
    if not clips:
        sys.exit('No voice clips found: give each voice <audio> an id that starts with "vo-".')

    mix = pcm(["-i", render])
    n = len(mix)
    voice = [0.0] * n
    for src, start, dur, media_start, vol in clips:
        s = pcm(["-ss", str(media_start), "-t", str(dur), "-i", proj + "/" + src])
        o = int(start * SR)
        for i, x in enumerate(s):
            if o + i < n:
                voice[o + i] += x * vol

    w = SR // 10
    flagged = []
    print("    t    mix  voice   rest")
    for k in range(0, n - w + 1, w):
        t, m, v = k / SR, db(mix[k:k + w]), db(voice[k:k + w])
        rest = 10 * math.log10(max(10 ** (m / 10) - 10 ** (v / 10), 1e-12))
        mark = ""
        if v > -34 and rest > v - 3:
            mark = "  <-- within 3 dB of the voice"
            flagged.append(round(t, 1))
        print("%5.1f %6.1f %6.1f %6.1f%s" % (t, m, v, rest, mark))
    print("flagged windows: %d %s" % (len(flagged), flagged))


if __name__ == "__main__":
    main()
