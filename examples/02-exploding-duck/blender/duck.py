# Roman Duck talking-head shots (transparent PNGs; composited on the blue grid afterwards).
# The duck's look is locked: only whole-body bob / tilt / squash is animated.
# Blender -b --disable-autoexec -P duck.py -- <a|j> <scale> <step> <outdir> [samples] [frames]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *


def pulses(t, cues, amp=1.0, decay=9.0, freq=24.0):
    v = 0.0
    for c in cues:
        w = 1.0
        if isinstance(c, tuple): c, w = c
        u = t - c
        if u >= 0: v += w * amp * math.exp(-u * decay) * math.cos(u * freq)
    return v


def step_val(t, keys, dur=0.14):
    """keys: [(time, value)], eased steps with a little overshoot."""
    v = keys[0][1]
    for (tk, val) in keys[1:]:
        if t >= tk:
            v = v + (val - v) * back_out((t - tk) / dur)
    return v


def shot_a(d, cam):
    # shot starts at T=2.10. "Well..." 2.2 | "they might be kinda right." 3.10-4.45
    cues = [0.12, 1.02, 1.24, 1.54, (1.74, 1.3), (2.16, 1.5)]
    def up(i, t):
        rise = -1.75 * (1 - back_out((t - 0.05) / 0.2, 1.4)) if t >= 0.05 else -1.75
        yaw = step_val(t, [(0, 0.55), (0.9, -0.08), (1.74, 0.16), (2.16, 0.0)], 0.16)
        roll = step_val(t, [(0, math.radians(-7)), (0.9, math.radians(3)), (1.24, math.radians(-4)), (1.74, math.radians(8)), (2.16, math.radians(-3))], 0.13)
        p = pulses(t, cues, 0.075)
        pitch = 0.1 * pulses(t, cues, 1.0, 7.0, 16.0) + (0.06 if t < 0.9 else 0.0)
        sq = 1 + p
        place(d, (0, 0, rise + 0.03 * math.sin(t * 5.5)), yaw, roll, pitch, (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
    return 78, up


def shot_j(d, cam):
    # shot starts at T=21.65. "Is this too hard for a tutorial level?" 21.81-23.7; end card slams in at 23.75 (t=2.10)
    cues = [0.17, 0.36, 0.6, (0.86, 1.5), 1.05, (1.38, 1.3), (1.86, 1.4)]
    def up(i, t):
        blast = math.exp(-t * 9)
        lean = 1 + 0.12 * smooth(0.5, 0.95, t) - 0.06 * smooth(1.1, 1.5, t)
        roll = step_val(t, [(0, 0.0), (0.36, math.radians(-4)), (0.86, math.radians(4)), (1.38, math.radians(11)), (2.1, math.radians(-2)), (2.75, math.radians(6))], 0.13)
        yaw = step_val(t, [(0, 0.0), (0.6, 0.1), (1.38, -0.12), (2.1, 0.0), (2.75, 0.2), (3.3, 0.0)], 0.16)
        p = pulses(t, cues, 0.07)
        slam = t - 2.10
        drop = 0.0; sl = 0.0; pitch = 0.08 * pulses(t, cues, 1.0, 7.0, 16.0)
        if slam >= 0:
            drop = -0.2 * back_out(slam / 0.14)
            sl = -0.22 * math.exp(-slam * 8) * math.cos(slam * 26)
            pitch += -0.16 * smooth(0.05, 0.3, slam) * (1 - smooth(0.6, 0.85, slam))
        sq = (1 + p + sl) * (1 + 0.1 * blast * math.sin(t * 60))
        s = lean * (0.9 if slam >= 0 else 1.0) if slam < 0 else lean * lerp(1.0, 0.92, back_out(slam / 0.14))
        place(d, (0.02 * blast * math.sin(t * 80), 0, drop + 0.03 * math.sin(t * 5.5)), yaw, roll, pitch, (s / math.sqrt(sq), s / math.sqrt(sq), s * sq))
    return 120, up


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.open_mainfile(filepath=DUCK)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 32, transparent=True)
    d = bpy.data.objects['Duck']; cam = bpy.data.objects['Cam']
    cam.data.lens = 60
    look(cam, (0, -4.5, 0.42), (0, 0, 0.42))
    n, up = {'a': shot_a, 'j': shot_j}[name](d, cam)
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    render(sc, n, up, out, step, only)
    print("DONE", name, n)
