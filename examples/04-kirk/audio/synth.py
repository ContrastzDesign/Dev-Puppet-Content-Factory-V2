# Original music and sound effects for episode 04, made from scratch with numpy (no samples, nothing downloaded).
# Run with any Python that has numpy, e.g. Blender's:
#   /Applications/Blender.app/Contents/Resources/5.3/python/bin/python3.13 synth.py <project>/assets
# Writes assets/music/chip-a.wav, chip-b.wav (two 8-bar loops, 150 BPM, each starts on a downbeat) and assets/sfx/syn-*.wav
import sys, os, wave
import numpy as np

SR = 48000
STEP = 0.1                      # one 16th note at 150 BPM
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def hz(n):
    if isinstance(n, (int, float)): return float(n)
    k = NAMES[n[0]]; i = 1
    if n[i] == '#': k += 1; i += 1
    return 440.0 * 2 ** ((k - 9 + 12 * (int(n[i:]) - 4)) / 12)


def tt(dur): return np.arange(int(dur * SR)) / SR


def pulse(f, dur, duty=0.5):
    """Band-limited pulse wave (additive), so high notes don't alias."""
    t = tt(dur); y = np.zeros_like(t); k = 1
    while k * f < 15000 and k < 80:
        y += (2 / (k * np.pi)) * np.sin(k * np.pi * duty) * np.cos(2 * np.pi * k * f * t); k += 1
    return y / 0.75


def tri(f, dur):
    t = tt(dur); y = np.zeros_like(t); k = 1; s = 1
    while k * f < 12000 and k < 40:
        y += s * np.sin(2 * np.pi * k * f * t) / (k * k); k += 2; s = -s
    return y * 0.82


def env(y, a=0.003, d=0.08, s=0.6, r=0.02):
    n = len(y); t = np.arange(n) / SR; dur = n / SR
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / d))
    e *= np.clip((dur - t) / r, 0, 1)
    return y * e


def lp(y, fc):
    a = 1 - np.exp(-2 * np.pi * fc / SR); o = np.empty_like(y); v = 0.0
    for i in range(len(y)): v += a * (y[i] - v); o[i] = v
    return o


def hp(y, fc): return y - lp(y, fc)


RNG = np.random.default_rng(404)


def kick(amp=1.0):
    t = tt(0.28); f = 46 + 130 * np.exp(-t / 0.035)
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09) * np.clip(t / 0.002, 0, 1)


def snare(amp=1.0):
    t = tt(0.2); n = hp(RNG.standard_normal(len(t)), 1500)
    return amp * (0.75 * n * np.exp(-t / 0.05) + 0.5 * np.sin(2 * np.pi * 196 * t) * np.exp(-t / 0.03))


def hat(amp=1.0, d=0.018):
    t = tt(0.09); return amp * hp(RNG.standard_normal(len(t)), 6000) * np.exp(-t / d)


class Mix:
    def __init__(self, dur): self.l = np.zeros(int(dur * SR) + SR); self.r = self.l.copy(); self.n = int(dur * SR)
    def add(self, y, at, g=1.0, pan=0.0):
        i = int(round(at * SR)); j = min(len(self.l), i + len(y))
        if j <= i: return
        self.l[i:j] += y[:j - i] * g * (1 - max(0, pan)); self.r[i:j] += y[:j - i] * g * (1 + min(0, pan))
    def out(self, peak_db=-3.0, loop=False, tail=0.0):
        n = self.n + int(tail * SR); l, r = self.l.copy(), self.r.copy()
        if loop:                                   # fold the ring-out back onto the start so the loop is seamless
            l[:SR] += l[self.n:self.n + SR]; r[:SR] += r[self.n:self.n + SR]
        l, r = np.tanh(l[:n] * 1.2), np.tanh(r[:n] * 1.2)
        k = 10 ** (peak_db / 20) / max(np.abs(l).max(), np.abs(r).max(), 1e-9)
        return np.stack([l * k, r * k], 1)


def save(path, st):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(st, -1, 1) * 32767).astype('<i2').tobytes())
    print('wrote', path, '%.2fs' % (len(st) / SR))


# ── the track ─────────────────────────────────────────────────────────────────────────────
CH = {'Am': ('A2', ['A4', 'C5', 'E5', 'A5']), 'F': ('F2', ['F4', 'A4', 'C5', 'F5']),
      'C': ('C3', ['C5', 'E5', 'G5', 'C6']), 'G': ('G2', ['G4', 'B4', 'D5', 'G5'])}
PROG = ['Am', 'F', 'C', 'G', 'Am', 'F', 'C', 'G']
# melodies in 8th notes, 8 per bar; '-' holds the previous note, '.' is a rest
LEAD_A = ("E5 - A5 - C6 B5 A5 . | F5 - A5 - C6 - A5 G5 | G5 - C6 - E6 D6 C6 . | D6 - B5 - G5 A5 B5 . | "
          "E5 - A5 - C6 B5 A5 . | F5 - A5 C6 F6 - E6 C6 | E6 - D6 C6 G5 - C6 . | B5 - D6 - G5 . . .")
LEAD_B = ("A5 A5 C6 E6 . E6 D6 C6 | A5 . C6 . F6 E6 C6 . | G5 G5 C6 E6 . G6 E6 C6 | D6 . B5 D6 G6 . D6 B5 | "
          "A5 A5 C6 E6 . A6 G6 E6 | F6 . E6 C6 A5 . C6 . | E6 E6 G6 E6 . C6 D6 E6 | D6 . G6 . G6 G6 G6 .")


def lead(m, text, g, duty, echo=True):
    toks = [x for x in text.replace('|', ' ').split()]
    i = 0
    while i < len(toks):
        if toks[i] in '.-': i += 1; continue
        j = i + 1
        while j < len(toks) and toks[j] == '-': j += 1
        dur = (j - i) * 2 * STEP - 0.03
        y = lp(env(pulse(hz(toks[i]), dur, duty), d=0.12, s=0.55), 5200)
        m.add(y, i * 2 * STEP, g)
        if echo: m.add(y, i * 2 * STEP + 0.15, g * 0.22, pan=0.5); m.add(y, i * 2 * STEP + 0.3, g * 0.1, pan=-0.5)
        i = j


def section(drop):
    m = Mix(8 * 16 * STEP)
    for b, name in enumerate(PROG):
        root, tones = CH[name]; t0 = b * 16 * STEP; r = hz(root)
        for s in range(16):
            at = t0 + s * STEP
            # bass: 8ths with an octave hop; on the drop, 16ths bouncing between octaves
            if drop: m.add(lp(env(tri(r * (2 if s % 2 else 1), STEP * 0.92), d=0.05, s=0.7), 1800), at, 0.42)
            elif s % 2 == 0: m.add(lp(env(tri(r * (2 if s in (4, 10, 14) else 1), STEP * 1.8), d=0.09, s=0.6), 1500), at, 0.42)
            # arpeggio up the chord in 16ths
            a = lp(env(pulse(hz(tones[s % 4]) * (2 if drop and s % 8 >= 4 else 1), STEP * 0.8, 0.125), d=0.04, s=0.3), 6000)
            m.add(a, at, 0.085 if drop else 0.06, pan=0.6 if s % 2 else -0.6)
            # drums
            if drop:
                if s % 4 == 0: m.add(kick(), at, 0.62)
                if s in (4, 12): m.add(snare(), at, 0.36)
                if s % 4 == 2: m.add(hat(1, 0.035), at, 0.16)
                else: m.add(hat(), at, 0.06)
                if b % 4 == 3 and s >= 12: m.add(snare(0.8), at, 0.22 + 0.04 * (s - 12))      # fill into the next phrase
            else:
                if s in (0, 6, 8) or (b % 2 and s == 14): m.add(kick(), at, 0.55)
                if s in (4, 12): m.add(snare(), at, 0.30)
                if s % 2 == 0: m.add(hat(), at, 0.10 if s % 4 else 0.06)
    lead(m, LEAD_B if drop else LEAD_A, 0.20 if drop else 0.19, 0.25)
    if drop:   # a quiet harmony an octave below thickens the hook
        lead(m, LEAD_B.replace('6', '5x').replace('5 ', '4 ').replace('5x', '5'), 0.07, 0.5, echo=False)
    return m.out(loop=True)


# ── sound effects ─────────────────────────────────────────────────────────────────────────
def fx_error():
    """Plain two-note 'nope' blip for a made-up error dialog."""
    m = Mix(0.3)
    for i, (n, d) in enumerate((('G4', 0.085), ('C4', 0.15))):
        m.add(lp(env(pulse(hz(n), d, 0.5), d=0.05, s=0.75, r=0.03), 2600), i * 0.095, 0.6)
    return m.out(tail=0.02)


def fx_rewind(dur=1.05):
    """Tape spinning backwards: rising, fluttering, chattering."""
    t = tt(dur); k = t / dur
    f = 380 * (7.5 ** k) * (1 + 0.07 * np.sin(2 * np.pi * 23 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * (16 + 22 * k) * t)))
    n = hp(RNG.standard_normal(len(t)), 2500) * (0.25 + 0.5 * k)
    y = (0.5 * y + 0.35 * n) * np.clip(t / 0.03, 0, 1) * np.clip((dur - t) / 0.015, 0, 1)
    m = Mix(dur); m.add(lp(y, 7000), 0, 0.8)
    m.add(env(pulse(140, 0.06, 0.5), d=0.02, s=0.2), dur - 0.01, 0.9)          # the clunk as it stops
    return m.out(tail=0.08)


def bell(f, dur, g=1.0):
    t = tt(dur)
    return g * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2.01 * f * t) * np.exp(-t / 0.08)
                + 0.2 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t / 0.04)) * np.exp(-t / (dur * 0.33)) * np.clip(t / 0.002, 0, 1)


def fx_found():
    """'Ta-daa': a short stab, a long bright chord and a run of bells. A plain major arpeggio, not any game's jingle."""
    m = Mix(1.5)
    for n in ('G4', 'B4', 'D5'): m.add(lp(env(pulse(hz(n), 0.11, 0.3), d=0.05, s=0.7), 4200), 0.0, 0.2)
    for n in ('C4', 'C5', 'E5', 'G5', 'C6'): m.add(lp(env(pulse(hz(n), 0.95, 0.3), d=0.35, s=0.35, r=0.3), 4200), 0.15, 0.17)
    for i, n in enumerate(('C6', 'E6', 'G6', 'C7', 'E7', 'G7')):
        m.add(bell(hz(n), 0.7), 0.15 + i * 0.065, 0.16, pan=0.7 if i % 2 else -0.7)
    m.add(kick(), 0.15, 0.5)
    return m.out(tail=0.1)


def fx_portal():
    """The portal tears open: a rising hum, a swoosh and a shimmer that blooms."""
    dur = 0.75; t = tt(dur); k = t / dur
    f = 90 * (9 ** k) * (1 + 0.04 * np.sin(2 * np.pi * 31 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    hum = (np.sin(ph) + 0.4 * np.sin(2.02 * ph) + 0.25 * np.sin(3.01 * ph)) * k ** 0.6
    sw = hp(RNG.standard_normal(len(t)), 900) * k ** 2
    y = (0.6 * hum + 0.4 * lp(sw, 5000)) * np.clip((dur - t) / 0.04, 0, 1)
    m = Mix(dur + 0.7); m.add(y, 0, 0.7)
    for i, n in enumerate(('E6', 'B6', 'E7', 'G#7')): m.add(bell(hz(n), 0.6), dur - 0.06 + i * 0.03, 0.14, pan=0.8 if i % 2 else -0.8)
    return m.out(tail=0.6)


def fx_zip():
    """Something small is sucked through: a fast upward chirp with two echoes."""
    dur = 0.2; t = tt(dur); f = 420 * (8 ** (t / dur))
    y = lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t / 0.12) * np.clip(t / 0.003, 0, 1) * np.clip((dur - t) / 0.01, 0, 1), 6500)
    m = Mix(0.6); m.add(y, 0, 0.6); m.add(y, 0.09, 0.2, pan=0.6); m.add(y, 0.18, 0.08, pan=-0.6)
    return m.out(tail=0.0)


def fx_stamp():
    """A rubber stamp: a dull thump with a papery slap."""
    t = tt(0.3)
    y = np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.07) + 0.6 * lp(RNG.standard_normal(len(t)), 2200) * np.exp(-t / 0.018)
    m = Mix(0.3); m.add(y * np.clip(t / 0.001, 0, 1), 0, 0.8)
    return m.out(tail=0.0)


if __name__ == '__main__':
    A = sys.argv[1]
    save(os.path.join(A, 'music', 'chip-a.wav'), section(False))
    save(os.path.join(A, 'music', 'chip-b.wav'), section(True))
    for name, fn in (('error', fx_error), ('rewind', fx_rewind), ('found', fx_found), ('portal', fx_portal), ('zip', fx_zip), ('stamp', fx_stamp)):
        save(os.path.join(A, 'sfx', 'syn-%s.wav' % name), fn())
