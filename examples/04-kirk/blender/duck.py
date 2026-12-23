# Roman Duck talking shots for episode 04 (transparent PNGs; composited on the blue grid afterwards).
# The duck's look is locked: only whole-body bob / tilt / squash is animated. Helpers come from episode 02.
# Blender -b --disable-autoexec -P duck.py -- <a|c|d|e> <scale> <step> <outdir> [samples] [frames]
import sys, os, importlib.util
E2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '02-exploding-duck', 'blender')
sys.path.insert(0, E2)
from lib import *
_s = importlib.util.spec_from_file_location('duck02', os.path.join(E2, 'duck.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
pulses, step_val = _m.pulses, _m.step_val
R = math.radians


def shot_a(d, cam):
    # starts at T=2.25. Pops up, blank stare. "Are you okay...?" t=0.55-1.40. "This has gotten way too far!" t=1.55-3.18
    cues = [0.55, 0.75, (0.87, 1.5), 1.55, 1.82, (2.22, 1.3), (2.46, 1.3), (2.78, 1.9)]
    def up(i, t):
        rise = -1.75 * (1 - back_out((t - 0.02) / 0.17, 1.5))
        # the stare: dead still but for a slow lean in; a worried head tilt on "okay"; then looking round at the comments
        lean = 1 + 0.10 * smooth(0.2, 0.55, t) - 0.05 * smooth(1.42, 1.56, t)
        yaw = step_val(t, [(0, 0.0), (0.87, 0.20), (1.52, -0.42), (1.82, 0.42), (2.22, -0.34), (2.46, 0.30), (2.78, 0.0)], 0.14)
        roll = step_val(t, [(0, 0.0), (0.87, R(12)), (1.52, R(-4)), (1.82, R(5)), (2.22, R(-6)), (2.46, R(5)), (2.78, R(0))], 0.14)
        p = pulses(t, cues, 0.07) + 0.10 * (math.exp(-(t - 0.19) * 12) * math.cos((t - 0.19) * 28) if t > 0.19 else 0)
        far = t - 2.78
        shiver = 0.035 * math.exp(-far * 7) * math.sin(far * 75) if far > 0 else 0.0
        pitch = 0.09 * pulses(t, cues, 1.0, 7.0, 16.0); sq = 1 + p
        place(d, (shiver, 0, rise + (0.03 * math.sin(t * 5.5) if t > 0.55 else 0)), yaw, roll, pitch, (lean / math.sqrt(sq), lean / math.sqrt(sq), lean * sq))
    return 98, up


def shot_c(d, cam):
    # starts at T=15.70 on a hard cut from the black card. Head shake on "I don't even know" t=0.03-0.62
    cues = [0.03, (0.15, 1.3), 0.35, (0.51, 1.5)]
    def up(i, t):
        yaw = step_val(t, [(0, 0.0), (0.13, 0.36), (0.31, -0.36), (0.49, 0.28), (0.66, 0.0)], 0.13)
        roll = step_val(t, [(0, R(4)), (0.15, R(-6)), (0.35, R(6)), (0.51, R(-10))], 0.12)
        sq = 1 + pulses(t, cues, 0.08)
        place(d, (0, 0, 0.03 * math.sin(t * 5.5)), yaw, roll, 0.08 * pulses(t, cues, 1.0, 7.0, 16.0), (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
    return 26, up


def shot_d(d, cam):
    # starts at T=18.00 after the silence. Slumped sigh on "But to", then stands tall on "honor" (t=0.50)
    cues = [0.02, 0.34, (0.50, 1.8), 0.74]
    def up(i, t):
        tall = back_out((t - 0.47) / 0.16, 1.7) if t > 0.47 else 0.0
        h = lerp(0.88, 1.07, tall)                      # squashed while slumped, stretched when proud
        pitch = lerp(SLUMP, -SLUMP * 0.35, tall) + 0.07 * pulses(t, cues, 1.0, 7.0, 16.0)
        roll = step_val(t, [(0, R(-7)), (0.34, R(-9)), (0.50, R(0)), (0.74, R(3))], 0.12)
        yaw = step_val(t, [(0, -0.25), (0.50, 0.0)], 0.14)
        sq = h * (1 + pulses(t, cues, 0.07))
        place(d, (0, 0, -0.04 * (1 - tall) + 0.02 * math.sin(t * 5.5)), yaw, roll, pitch, (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
    return 28, up


def shot_e(d, cam):
    # starts at T=25.70. "Wishlist my game in Nilo!" t=0.10-1.24 (sped 1.15x); the painting hits the card at t=1.35
    cues = [(0.10, 1.4), 0.40, 0.54, (0.75, 1.7)]; hit = 1.35
    def up(i, t):
        rise = -1.6 * (1 - back_out((t + 0.03) / 0.17, 1.4)); a = t - hit
        yaw = step_val(t, [(0, 0.35), (0.40, -0.15), (0.75, 0.0), (hit + 0.30, 0.28), (hit + 0.62, 0.0)], 0.15)
        roll = step_val(t, [(0, R(-8)), (0.40, R(6)), (0.75, R(-4)), (hit, R(-6)), (hit + 0.30, R(3))], 0.13)
        p = pulses(t, cues, 0.08); jump = 0.0; sl = 0.0
        if a >= 0:
            jump = 0.42 * max(0, math.sin(clamp(a / 0.26) * math.pi)); sl = 0.12 * math.exp(-a * 8) * math.cos(a * 26)
            if a > 0.26: sl -= 0.2 * math.exp(-(a - 0.26) * 11) * math.cos((a - 0.26) * 28)
        sq = 1 + p + sl
        place(d, (0, 0, rise + jump + 0.03 * math.sin(t * 5.5)), yaw, roll, 0.08 * pulses(t, cues, 1.0, 7.0, 16.0), (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
    return 72, up


SLUMP = float(os.environ.get('RD_SLUMP', '0.22'))

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.open_mainfile(filepath=DUCK)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 32, transparent=True)
    d = bpy.data.objects['Duck']; cam = bpy.data.objects['Cam']
    cam.data.lens = 60
    look(cam, (0, -4.5, 0.42), (0, 0, 0.42))
    n, up = {'a': shot_a, 'c': shot_c, 'd': shot_d, 'e': shot_e}[name](d, cam)
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    render(sc, n, up, out, step, only)
    print("DONE", name, n)
