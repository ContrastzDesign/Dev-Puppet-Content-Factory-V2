# Roman Duck talking shots for episode 03 (transparent PNGs; composited on the blue grid afterwards).
# The duck's look is locked: only whole-body bob / tilt / squash is animated. Helpers come from episode 02.
# Blender -b --disable-autoexec -P duck.py -- <b|k> <scale> <step> <outdir> [samples] [frames]
import sys, os, importlib.util
E2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '02-exploding-duck', 'blender')
sys.path.insert(0, E2)
from lib import *
_s = importlib.util.spec_from_file_location('duck02', os.path.join(E2, 'duck.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
pulses, step_val = _m.pulses, _m.step_val
R = math.radians


def shot_b(d, cam):
    # starts at T=2.25. Pops up, blank stare; "I don't even know what O Algo is" from t=0.70
    cues = [0.70, 0.82, 1.06, 1.46, (1.66, 1.2), (1.82, 1.6), 2.30]
    def up(i, t):
        rise = -1.75 * (1 - back_out((t - 0.02) / 0.17, 1.5))
        # the stare: dead still but for a slow lean in; then a head shake on "don't even know"
        lean = 1 + 0.10 * smooth(0.2, 0.68, t) - 0.10 * smooth(0.68, 0.8, t)
        yaw = step_val(t, [(0, 0.0), (0.70, 0.30), (0.88, -0.30), (1.06, 0.22), (1.26, 0.0), (1.66, 0.1), (2.30, 0.0)], 0.14)
        roll = step_val(t, [(0, 0.0), (0.70, R(-5)), (1.06, R(5)), (1.46, R(-3)), (1.82, R(12)), (2.30, R(9))], 0.14)
        p = pulses(t, cues, 0.07) + 0.10 * (math.exp(-(t - 0.19) * 12) * math.cos((t - 0.19) * 28) if t > 0.19 else 0)
        pitch = 0.09 * pulses(t, cues, 1.0, 7.0, 16.0); sq = 1 + p
        place(d, (0, 0, rise + (0.03 * math.sin(t * 5.5) if t > 0.7 else 0)), yaw, roll, pitch, (lean / math.sqrt(sq), lean / math.sqrt(sq), lean * sq))
    return 90, up


def shot_k(d, cam):
    # starts at T=25.70. "You can wishlist this game on Nilo!" t=0.18-1.80; the key hits the card at t=2.05
    cues = [0.18, (0.34, 1.4), 0.82, 1.02, 1.22, (1.38, 1.7)]; hit = 2.05
    def up(i, t):
        rise = -1.6 * (1 - back_out((t + 0.03) / 0.17, 1.4)); a = t - hit
        yaw = step_val(t, [(0, 0.35), (0.34, -0.15), (0.82, 0.12), (1.38, 0.0), (hit + 0.30, 0.28), (hit + 0.62, 0.0)], 0.15)
        roll = step_val(t, [(0, R(-8)), (0.34, R(6)), (0.82, R(-5)), (1.38, R(4)), (hit, R(-6)), (hit + 0.30, R(3))], 0.13)
        p = pulses(t, cues, 0.08); jump = 0.0; sl = 0.0
        if a >= 0:
            jump = 0.42 * max(0, math.sin(clamp(a / 0.26) * math.pi)); sl = 0.12 * math.exp(-a * 8) * math.cos(a * 26)
            if a > 0.26: sl -= 0.2 * math.exp(-(a - 0.26) * 11) * math.cos((a - 0.26) * 28)
        sq = 1 + p + sl
        place(d, (0, 0, rise + jump + 0.03 * math.sin(t * 5.5)), yaw, roll, 0.08 * pulses(t, cues, 1.0, 7.0, 16.0), (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
    return 96, up


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.open_mainfile(filepath=DUCK)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 32, transparent=True)
    d = bpy.data.objects['Duck']; cam = bpy.data.objects['Cam']
    cam.data.lens = 60
    look(cam, (0, -4.5, 0.42), (0, 0, 0.42))
    n, up = {'b': shot_b, 'k': shot_k}[name](d, cam)
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    render(sc, n, up, out, step, only)
    print("DONE", name, n)
