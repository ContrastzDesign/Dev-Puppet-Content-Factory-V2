# Episode 03 shots: the O ALGO boss (boss.py) and his keys in the fantasy sewer (sewer.py), and the monster line-up.
# Blender -b --disable-autoexec -P algo.py -- <model|walk|bossin|keys|dodge|lineup|keyart> <scale> <step> <outdir> [samples] [frames]
# The helpers, the effects kit and the hall lighting come from episode 02's blender/ folder.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "02-exploding-duck", "blender"))
from lib import *
import lib, vfx, random, hall, sewer
from boss import Boss, CROSS
from vfx import FX, HIDE, hemi, flat_dir
from hall import party, m_blob

MON = os.path.join(SKILL, "assets", "3d", "monsters")
SIDE = Matrix.Rotation(math.pi / 2, 4, 'X')      # turns a Z-axis primitive to face -Y


# ---------------------------------------------------------------- model parts
def gold(name='gold', hexc='#ffb81c', emit=0.10):
    m = mat(name, hexc, emit=emit, rough=0.24, spec=0.9, fog=False)
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Metallic'].default_value = 0.45
    return m


def torus(mb, m, mx, R, r, seg=36, tube=12):
    bm = mb.bm; i = mb.mi(m); vs = []
    for a in range(seg):
        an = a * math.tau / seg; row = []
        for b in range(tube):
            bn = b * math.tau / tube
            row.append(bm.verts.new(mx @ Vector(((R + r * math.cos(bn)) * math.cos(an), (R + r * math.cos(bn)) * math.sin(an), r * math.sin(bn)))))
        vs.append(row)
    for a in range(seg):
        for b in range(tube):
            f = bm.faces.new((vs[a][b], vs[(a + 1) % seg][b], vs[(a + 1) % seg][(b + 1) % tube], vs[a][(b + 1) % tube])); f.material_index = i


def smooth_by_angle(o, deg=40):
    for p in o.data.polygons: p.use_smooth = True
    try: o.data.set_sharp_from_angle(angle=math.radians(deg))
    except Exception: pass


def make_key(name, g=None):
    """A golden key, bow at the top, point at the bottom. 1.5 long, centred on z=0."""
    g = g or gold(name); b = MB()
    torus(b, g, TR((0, 0, 0.5)) @ SIDE, 0.23, 0.075, 28, 10)
    b.add('cone', g, TR((0, 0, -0.18)), seg=16, r1=0.06, r2=0.06, d=0.95)
    torus(b, g, TR((0, 0, 0.17)), 0.075, 0.04, 18, 8)
    b.add('cube', g, TR((0.15, 0, -0.56), (0, 0, 0), (0.24, 0.09, 0.09)))
    b.add('cube', g, TR((0.13, 0, -0.38), (0, 0, 0), (0.18, 0.09, 0.09)))
    b.add('cone', g, TR((0, 0, -0.72), (math.pi, 0, 0)), seg=16, r1=0.06, r2=0.0, d=0.14)
    o = b.obj(name); smooth_by_angle(o); return o


# ---------------------------------------------------------------- 1. the model on a turntable (transparent, goes over the blue grid)
HIPS = dict(L=(.90, -.34, 1.02), R=(-.90, -.34, 1.02), pL=(1, .35, .1), pR=(-1, .35, .1))
def shot_model(sc):
    """0.00 wireframe, 0.45 grey clay, 0.90 finished ("O ALGO")."""
    cam = new_cam(50); look(cam, (0, -10.4, 1.75), (0, 0, 1.62))
    A = Boss()
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.85, 1, 1); bg.inputs[1].default_value = 0.75
    sun(3.2, (48, 0, -32)); point('rim', 500, (1, 0.85, 0.6), (2.5, 2.5, 4), 0.5)
    clay = mat('clay', '#b9bec8', rough=0.8, fog=False); wire = emis('#ffffff', 1.0); fill = emis('#0a4a96', 1.0, 0.55)
    orig = {o.name: [m for m in o.data.materials] for o in A.parts}
    wires = []
    for o in A.parts:
        if o is A.txt: continue
        me = o.data.copy(); me.materials.clear(); me.materials.append(wire); wo = link(bpy.data.objects.new(o.name + '_w', me))
        dm = wo.modifiers.new('d', 'DECIMATE'); dm.ratio = min(1, 900 / len(me.polygons)) if o is not A.head else .035
        md = wo.modifiers.new('w', 'WIREFRAME'); md.thickness = 0.010; md.use_even_offset = False; wires.append((o, wo))
    fx = FX(cam)
    fx.glow((0, 0.8, 1.5), lambda t: 0 if t < 0.9 else 4.6 * ease_out((t - 0.9) / 0.15), c=(1, 0.8, 0.3), glowfn=lambda t: 0.9 * math.exp(-(t - 0.9) * 3.2), star=True, spin=0.5, seed=4)
    fx.sparks(0.9, 26, (0, -0.2, 1.4), lambda r: Vector((r.gauss(0, 1), -0.2, r.gauss(0, 1))).normalized(), (4, 10), g=9, life=(0.3, 0.7), c=(1, 0.85, 0.35), glow=14, width=0.035, seed=8)
    state = [None]
    def setm(k):
        if state[0] == k: return
        state[0] = k
        for o in A.parts:
            for i, m in enumerate(orig[o.name]): o.data.materials[i] = m if k == 2 else (clay if k == 1 else fill)
    def up(i, t):
        k = 0 if t < 0.45 else (1 if t < 0.9 else 2); setm(k)
        t0 = (0, 0.45, 0.9)[k]; a = t - t0
        pop = 1 + 0.16 * math.exp(-a * 9) * math.cos(a * 26)
        yaw = -0.95 + 3.0 * t if t < 0.9 else lerp(-0.75, 0.22, ease_out(a / 0.55)) + 0.15 * a
        fist = 0.0 if k < 2 else ease_out(a / 0.25)
        if k < 2: arms = dict(L=(1.45, -.15, 1.75 + .06 * math.sin(t * 7)), R=(-1.45, -.15, 1.75 + .06 * math.sin(t * 7 + 1)))
        else: arms = {q: tuple(lerp(u, v, fist) for u, v in zip(p, HIPS[q])) for q, p in dict(L=(1.45, -.5, 1.75), R=(-1.45, -.5, 1.75), pL=(1, .3, -.2), pR=(-1, .3, -.2)).items()}
        A.pose((0, 0, 0), yaw, 0.98, sq=pop, head=(0.02 * math.sin(t * 6), 0, 0.10 * math.sin(t * 5)), jaw=0.0, **arms)
        for o, wo in wires: wo.matrix_world = o.matrix_world.copy() if k == 0 else HIDE
        A.txt.hide_render = k == 0
        fx.update(t)
    return 60, up


# ---------------------------------------------------------------- 2. the boss lands
def boss_lights():
    return (point('brim', 800, (0.35, 1.0, 0.62), (0, 3.2, 5.0), 0.5), point('bface', 1150, (1.0, 0.92, 0.8), (1.7, -3.2, 4.3), 0.9), point('bside', 260, (0.75, 0.3, 1.0), (-2.6, -0.4, 2.4), 0.6))


def impact(fx, t, O, stone, k=1.0, seed=1):
    """Key or boss hits stone: hit star, ring, dust, sparks, chips."""
    O = Vector(O)
    fx.glow(O + Vector((0, 0, 0.25 * k)), lambda x: 0 if x < t else 1.5 * k * math.exp(-(x - t) * 14), c=(1, 0.82, 0.4), glowfn=lambda x: 3.0 * math.exp(-(x - t) * 12), star=True, seed=seed)
    fx.ring(t, O + Vector((0, 0, 0.05)), 0.2 * k, 1.5 * k, 0.32, c=(1, 0.8, 0.45), glow=2.0)
    fx.puffs(t, int(7 + 5 * k), O + Vector((0, 0, 0.1)), lambda r: flat_dir(r, 0.2), (2.0 * k, 5.0 * k), drag=5, rise=0.5, size=(0.12 * k, 0.5 * k), life=(0.35, 0.65),
             c0=(0.62, 0.54, 0.46), c1=(0.26, 0.24, 0.26), glow=(0.5, 0), alpha=0.5, seed=seed + 1)
    fx.sparks(t, int(10 + 8 * k), O + Vector((0, 0, 0.1)), lambda r: hemi(r, 0.15), (4, 10), g=13, life=(0.2, 0.5), c=(1, 0.8, 0.35), glow=22, width=0.024, stretch=0.03, seed=seed + 2, floor=0.0)
    fx.debris(t, int(5 + 6 * k), O, stone, lambda r: hemi(r, 0.4), (2.5, 6.5), size=(0.04, 0.09 + 0.05 * k), floor=0.0, seed=seed + 3, life=0.9)


def stone_mat(): return bpy.data.materials['S_Slab']


def shot_bossin(sc):
    """1.03 he slams down out of the dark ("boss"), 1.35-2.4 he roars at the duck."""
    LB = sewer.sewer(); cam = new_cam(22); d, eggs, key = party(); A = Boss(); rim, face, under = boss_lights()
    ti = 31 / 30; SC = 1.55; P = Vector((0, 0.7, 0)); fx = FX(cam); st = stone_mat()
    impact(fx, ti, P + Vector((0, -0.2, 0)), st, 2.6, 50)
    fx.ring(ti, P + Vector((0, 0, 0.07)), 0.8, 6.0, 0.5, c=(1, 0.7, 0.3), glow=2.4)
    fx.flash(ti, P + Vector((0, -1.6, 1.2)), 1500, c=(1, 0.75, 0.4), decay=8)
    dark, hot = vfx.make_cracks(seed=11, R=3.6, n=11, w0=0.09)
    rt = 1.42
    for k in range(4): fx.ring(rt + 0.17 * k, (0, -0.2, 3.75), 0.4, 4.4, 0.42, c=(1, 0.62, 0.2), glow=0.9, billboard=True, thin=True)
    shadow = MB(); shadow.add('disc', m_blob(), Matrix.Identity(4), r=1.0, seg=40); shadow = shadow.obj('blob', False, False)
    def up(i, t):
        tau = t - ti; LB.mood(0.75, t)
        roar = smooth(rt - 0.06, rt + 0.08, t)
        if tau < 0:
            z = 9.0 * (1 - clamp((t - 0.62) / (ti - 0.62)) ** 2); sq = 1.1
            kw = dict(head=(0.2, 0, 0), jaw=0.0, L=(1.35, -.2, 2.2), R=(-1.35, -.2, 2.2), fL=(.45, -.25, .30), fR=(-.45, -.15, .22), toe=(.3, .3))
        else:
            z = 0.0; crouch = math.exp(-tau * 7); sq = 1 - 0.22 * math.exp(-tau * 10) * math.cos(tau * 22); w = 0.04 * math.sin(t * 46) * roar
            a_ = lambda x0, x1: lerp(x0, x1, roar)
            kw = dict(head=(lerp(0.35 * crouch + .1, 0.06, roar), 0, 0.06 * roar * math.sin(t * 60)), jaw=roar * (0.88 + 0.12 * math.sin(t * 50)), lift=-.20 * crouch - .02, pitch=lerp(.16 * crouch, -.10, roar),
                      L=(a_(1.0, 1.32), a_(-.65, -.45) + w, a_(.75, 1.98)), R=(-a_(1.0, 1.32), a_(-.65, -.45) - w, a_(.75, 1.98)), fL=(.50, -.05, .11), fR=(-.50, -.05, .11), pL=(1, .5, a_(.3, -.8)), pR=(-1, .5, a_(.3, -.8)))
        A.pose(P + Vector((0, 0, z)), 0, SC, sq=sq, **kw)
        k = ease_out(clamp((t - rt + 0.1) / 0.45))
        cp = vlerp((1.0, -7.0, 1.15), (0.55, -5.7, 1.35), k); tg = vlerp((0, 0.6, 2.35), (0.0, 0.6, 2.7), k)
        sh = shake(t, 0.30 * math.exp(-tau * 9)) if tau >= 0 else shake(t, 0.012)
        sh = sh + shake(t, 0.035 * roar)
        look(cam, cp + sh, tg + sh * 0.5, math.radians(3 * k)); cam.data.lens = lerp(22, 24, k)
        hop = math.sin(clamp(tau / 0.34) * math.pi) if tau > 0 else 0
        place(d, (0.55 + 0.02 * roar * math.sin(t * 90), -3.3 - 0.25 * roar, 0.02 + 0.55 * hop), math.pi + 0.08, 0.02 * math.sin(t * 80) * roar, -0.12, (1, 1, 1 + 0.1 * hop))
        for q, e in enumerate(eggs): egg_pose(e, ((-0.25, 1.3)[q], -3.8 - 0.15 * q, 0.02 + 0.4 * hop), t, ph=q, hop=0.03, freq=6 + 8 * roar)
        key.location = (0.8, -4.9, 2.0); key.data.energy = 90
        s = smooth(0.55, ti, t); shadow.matrix_world = Matrix.Translation(P + Vector((0, 0, 0.03))) @ Matrix.Diagonal((lerp(0.6, 2.0, s), lerp(0.5, 1.6, s), 1, 1)); shadow.color = (0, 0, 0, s)
        fx.update(t)
        if tau < 0: dark.matrix_world = HIDE; hot.matrix_world = HIDE
        else:
            g = ease_out(tau / 0.07)
            dark.matrix_world = Matrix.Translation(P + Vector((0, 0, 0.018))) @ Matrix.Diagonal((g, g, 1, 1)); hot.matrix_world = Matrix.Translation(P + Vector((0, 0, 0.023))) @ Matrix.Diagonal((g, g, 1, 1))
            vfx.col(hot, (1, 0.6, 0.2), 1.0, 9 * math.exp(-tau * 2.6))
    return 75, up


# ---------------------------------------------------------------- 3. keys: he summons them and throws them
def fly(o, a, b, u, spin, sc):
    """A key travelling point first from a to b, spinning round its own axis."""
    v = (Vector(b) - Vector(a)).normalized(); q = (-v).to_track_quat('Z', 'Y').to_matrix().to_4x4()
    o.matrix_world = Matrix.Translation(Vector(a).lerp(Vector(b), u)) @ q @ Matrix.Rotation(spin, 4, 'Z') @ Matrix.Diagonal((sc, sc, sc, 1))


def trail(fx, posf, t0, t1, size=0.5):
    fx.glow(lambda t: posf(t), lambda t: size if t0 <= t <= t1 else 0, c=(1, 0.72, 0.2), glowfn=lambda t: 1.1)
    for k in range(1, 6): fx.glow(lambda t, k=k: posf(t - 0.012 * k), lambda t, k=k: size * (0.75 - 0.1 * k) if t0 + 0.012 * k <= t <= t1 else 0, c=(1, 0.6, 0.12), glowfn=lambda t, k=k: 0.8 - 0.12 * k)


def shot_keys(sc):
    """0.15-0.95 keys appear one by one round him, 1.40+ he throws them at the duck, which hops clear."""
    LB = sewer.sewer(); cam = new_cam(22); d, eggs, key = party(); A = Boss(); rim, face, under = boss_lights()
    SC = 1.55; P = Vector((0, 0.9, 0.0)); fx = FX(cam); st = stone_mat(); g = gold('key_gold', '#ffc02a', 0.35)
    N = 7; keys = [make_key('key%d' % k, g) for k in range(N)]
    cen = Vector((0, 0.5, 3.25))
    def slot(k, t):
        an = math.pi * (0.02 + 0.96 * k / (N - 1)); r = 2.4
        return cen + Vector((r * math.cos(an), 0, r * 0.95 * math.sin(an) - 0.35 + 0.06 * math.sin(t * 7 + k)))
    order = [1, 5, 3, 0, 6, 2, 4]; T0 = {k: 1.36 + 0.12 * n for n, k in enumerate(order)}; DUR = 0.20
    land = {1: (1.55, -2.7), 5: (-0.75, -2.9), 3: (0.55, -2.3), 0: (1.75, -3.5), 6: (-1.2, -2.2), 2: (0.95, -1.7), 4: (-0.25, -2.5)}
    born = {k: 0.12 + 0.115 * n for n, k in enumerate(range(N))}
    for k in range(N):
        fx.glow(lambda t, k=k: slot(k, t), lambda t, k=k: 0 if t < born[k] or t > T0[k] else 1.2 * math.exp(-(t - born[k]) * 9) + 0.55, c=(1, 0.75, 0.25), glowfn=lambda t, k=k: 0.45 + 2.2 * math.exp(-(t - born[k]) * 9))
        e = Vector((*land[k], 0.45)); t0 = T0[k]
        trail(fx, lambda t, k=k, e=e, t0=t0: slot(k, t0).lerp(e, clamp((t - t0) / DUR)), t0, t0 + DUR, 0.45)
        impact(fx, t0 + DUR, (e.x, e.y, 0), st, 0.9, 100 + 10 * k)
    hits = sorted(T0[k] + DUR for k in range(N))
    # the duck hops to a safe spot before each hit
    path = [(1.40, 0.35), (1.55, 0.40), (1.67, 0.15), (1.79, 0.65), (1.92, 0.35)]
    def duckx(t):
        x = 0.42
        for (tk, v) in path: x = lerp(x, v, smooth(tk - 0.06, tk + 0.08, t))
        return x
    def up(i, t):
        LB.mood(0.75, t); ws = smooth(0.0, 0.25, t); th = clamp((t - 1.30) / 0.1)
        rise = smooth(0.05, 0.6, t)
        swing = max(0.0, max((math.exp(-((t - T0[k] - 0.03) / 0.07) ** 2) for k in range(N)))) if t > 1.2 else 0
        side = 1 if any(abs(t - T0[k]) < 0.085 and slot(k, t).x > 0 for k in range(N)) else -1
        hand = lambda sx, sw: (sx * lerp(lerp(1.05, 1.28, rise), .70, sw), lerp(lerp(-.2, -.40, rise), -1.18, sw), lerp(lerp(.80, 2.10, rise), 1.45, sw))
        A.pose(P, 0.14 * side * swing, SC, head=(-0.10 * rise + 0.25 * swing, 0, 0.05 * math.sin(t * 9)), jaw=0.95 * smooth(0.95, 1.2, t) * (0.8 + 0.2 * math.sin(t * 22)), pitch=.16 * swing - .05 * rise, lift=.03 * math.sin(t * 6) - .04,
               L=hand(1, swing if side > 0 else 0), R=hand(-1, swing if side < 0 else 0), pL=(1, .5, -.8), pR=(-1, .5, -.8), fL=(.46, -.05, .11), fR=(-.46, -.05, .11))
        for k in range(N):
            o = keys[k]; t0 = T0[k]; e = Vector((*land[k], 0.45))
            if t < born[k]: o.matrix_world = HIDE
            elif t < t0:
                aim = smooth(t0 - 0.30, t0 - 0.02, t); p = slot(k, t); s = 0.78 * back_out((t - born[k]) / 0.16)
                v = (e - p).normalized(); qa = (-v).to_track_quat('Z', 'Y'); q0 = Euler((0, 0, (t - born[k]) * 7)).to_quaternion()
                o.matrix_world = Matrix.Translation(p - v * 0.35 * aim) @ q0.slerp(qa, aim).to_matrix().to_4x4() @ Matrix.Diagonal((s, s, s, 1))
            elif t < t0 + DUR: fly(o, slot(k, t0), e, (t - t0) / DUR, t * 40, 0.82)
            else:
                w = t - t0 - DUR; v = (e - slot(k, t0)).normalized(); q = (-v).to_track_quat('Z', 'Y')
                o.matrix_world = Matrix.Translation(e) @ Matrix.Rotation(0.22 * math.exp(-w * 9) * math.sin(w * 60), 4, 'X') @ q.to_matrix().to_4x4() @ Matrix.Rotation(k * 1.3, 4, 'Z') @ Matrix.Diagonal((0.82, 0.82, 0.82, 1))
        x = duckx(t); vx = (duckx(t + 0.02) - duckx(t - 0.02)) / 0.04; dz = min(0.5, abs(vx) * 0.13)
        j = 0.10 * abs(math.sin(t * 13)) if t > 1.35 else 0.0
        place(d, (x, -4.0, 0.02 + dz + j), math.pi + 0.05, clamp(vx * 0.12, -0.4, 0.4), -0.08, (1, 1, 1 + 0.25 * j))
        for q, e in enumerate(eggs): egg_pose(e, (x + (-0.62, 0.62)[q], -4.45 - 0.1 * q, 0.02), t, ph=q, hop=0.05 + (0.12 if t > 1.35 else 0), freq=8)
        key.location = (0.7, -5.4, 2.0); key.data.energy = 85
        last = max([h for h in hits if h <= t], default=None); sh = shake(t, 0.07 * math.exp(-(t - last) * 14)) if last else shake(t, 0.01)
        k_ = t / 2.6; cp = vlerp((0.75, -7.2, 1.75), (0.55, -6.6, 1.6), k_)
        look(cam, cp + sh, Vector((0.1, 0.6, 2.05)) + sh * 0.5, math.radians(-1.5)); fx.update(t)
    return 78, up


def shot_dodge(sc):
    """The duck runs at the camera; keys slam in behind it. The last one, thrown at 1.35, fills the lens at 1.80."""
    LB = sewer.sewer(); cam = new_cam(21); d, eggs, key = party(); A = Boss(); rim, face, under = boss_lights()
    SC = 1.55; P = Vector((0, 0.9, 0.0)); fx = FX(cam); st = stone_mat(); g = gold('key_gold', '#ffc02a', 0.35)
    dy = lambda t: -3.6 - 3.0 * t; by = lambda t: 0.6 - 2.5 * t
    TH = [(-0.28, -0.5), (-0.06, 0.62), (0.14, -0.35), (0.34, 0.75), (0.54, -0.75), (0.74, 0.35), (0.94, -0.3), (1.12, 0.6)]; DUR = 0.24
    keys = []
    for n, (t0, x) in enumerate(TH):
        th = t0 + DUR; e = Vector((x, dy(th) + 0.95, 0.42)); a = Vector(((1.3 if x > 0 else -1.3), by(t0) - 1.7, 2.9)); o = make_key('dk%d' % n, g); keys.append((o, a, e, t0))
        trail(fx, lambda t, a=a, e=e, t0=t0: a.lerp(e, clamp((t - t0) / DUR)), t0, th, 0.4); impact(fx, th, (e.x, e.y, 0), st, 0.8, 200 + 10 * n)
    big = make_key('big', g); B0 = Vector((-1.2, by(1.33) - 1.8, 3.0)); tb = 1.33
    hits = [t0 + DUR for t0, _ in TH]
    def up(i, t):
        LB.mood(0.7, t); y = dy(t); x = 0.32 * math.sin(t * 8.5)
        sw = max(math.exp(-((t - t0 - 0.02) / 0.07) ** 2) for t0, _ in TH + [(tb, 0)]); side = -1 if t > 1.2 else (1 if int(t / 0.2) % 2 else -1)
        ph = t * 15; ft_ = lambda sx, p: (sx * .34, -.05 - .42 * math.cos(p), .11 + .34 * max(0.0, math.sin(p)))
        hand = lambda sx, p, sw: (sx * lerp(1.0, .70, sw), lerp(-.45 + .35 * math.cos(p), -1.18, sw), lerp(1.35 + .25 * math.cos(p + 2.2), 1.7, sw))
        A.pose(Vector((0.10 * math.sin(ph / 2), by(t), 0)), 0.06 * math.sin(ph), SC, roll=.05 * math.sin(ph), head=(0.05 + 0.15 * sw, 0, 0.08 * math.sin(ph + 1)), jaw=0.75 + 0.25 * math.sin(t * 24), pitch=.14, lift=.05 + .05 * math.sin(2 * ph),
               L=hand(1, ph + math.pi, sw if side > 0 else 0), R=hand(-1, ph, sw if side < 0 else 0), fL=ft_(1, ph), fR=ft_(-1, ph + math.pi), toe=(.4 * math.sin(ph), .4 * math.sin(ph + math.pi)), pL=(1, .6, -.5), pR=(-1, .6, -.5))
        rim.location = (0, by(t) + 2.4, 5.0); face.location = (1.7, by(t) - 4.0, 4.0); under.location = (-2.4, by(t) - 1.2, 2.4)
        duck_walk(d, (x, y, 0.02), 0.25 * math.cos(t * 8.5), t, freq=4.2, amp=1.5)
        for q, e in enumerate(eggs): egg_pose(e, (x * 0.8 + (-0.55, 0.58)[q], y + 0.55 + 0.12 * q, 0.02), t, ph=q * 1.3, hop=0.26, freq=4.5)
        for o, a, e, t0 in keys:
            if t < t0: o.matrix_world = HIDE
            elif t < t0 + DUR: fly(o, a, e, (t - t0) / DUR, t * 40, 0.8)
            else:
                w = t - t0 - DUR; q = (-(e - a).normalized()).to_track_quat('Z', 'Y')
                o.matrix_world = Matrix.Translation(e) @ Matrix.Rotation(0.22 * math.exp(-w * 9) * math.sin(w * 60), 4, 'X') @ q.to_matrix().to_4x4() @ Matrix.Rotation(e.x * 9, 4, 'Z') @ Matrix.Diagonal((0.8, 0.8, 0.8, 1))
        cp = Vector((0.25, y - 2.35, 0.55)); last = max([h for h in hits if h <= t], default=None)
        sh = shake(t, 0.06 * math.exp(-(t - last) * 13)) if last is not None else Vector((0, 0, 0))
        look(cam, cp + sh, Vector((0.0, y + 1.5, 1.05)) + sh * 0.5, math.radians(3))
        key.location = (0.6, y - 1.5, 1.9); key.data.energy = 100
        if t < tb: big.matrix_world = HIDE
        else:
            u = clamp((t - tb) / 0.47) ** 1.9; tgt = cp + Vector((-0.03, 0.55, 0.06)); p = B0.lerp(tgt, u)
            v = (cp - p).normalized(); q = (-v).to_track_quat('Z', 'Y').to_matrix().to_4x4()
            big.matrix_world = Matrix.Translation(p) @ q @ Matrix.Rotation(1.15 * (1 - u) + 0.5, 4, 'X') @ Matrix.Rotation(t * 9, 4, 'Y') @ Matrix.Diagonal((1.1, 1.1, 1.1, 1))
        fx.update(t)
    return 57, up


# ---------------------------------------------------------------- 4. the monster line-up, blacked out
def load_monster(name, act, slot=None):
    before = set(bpy.data.objects); acts = set(bpy.data.actions)
    bpy.ops.import_scene.gltf(filepath=os.path.join(MON, name + '.glb'))
    new = [o for o in bpy.data.objects if o not in before]
    for o in [o for o in new if o.type == 'MESH' and o.name.startswith('Icosphere')]: new.remove(o); bpy.data.objects.remove(o, do_unlink=True)
    arm = next(o for o in new if o.type == 'ARMATURE')
    root = link(bpy.data.objects.new(name + '_root', None))
    for o in new:
        if o.parent is None: o.parent = root
    ad = arm.animation_data or arm.animation_data_create()
    for tr in ad.nla_tracks: tr.mute = True
    a = next(x for x in bpy.data.actions if x not in acts and act in x.name); ad.action = a
    try: ad.action_slot = ad.action_suitable_slots[0]
    except Exception as e: print('slot', name, e)
    bpy.context.view_layer.update()
    return root, [o for o in new if o.type == 'MESH']


def shot_lineup(sc):
    """Five black 3D monsters in a row, a question mark on each. The camera dollies along and reveals them one by one:
    each one's backlight snaps on as the camera reaches it (T_ARR), then its question mark pops."""
    lib.FOG = None
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND').inputs[1].default_value = 0.0
    cam = new_cam(30); GAP = 6.2; black = mat('black', '#050506', rough=.42, spec=.5, fog=False)
    fl = quad('floor', mat('lfloor', '#3a3c48', rough=1, spec=0, fog=False)); fl.matrix_world = TR((GAP * 2, 0, 0), (0, 0, 0), (120, 60, 1))
    COL = ['#ff2a2a', '#a030ff', '#ffb01f', '#22d6ff', '#ff3a12']; mons = []
    def add(root, ms, k, yaw, size, y=0.0, z=0.0):
        for o in ms:
            if not o.data.materials: o.data.materials.append(black)
            for i in range(len(o.data.materials)): o.data.materials[i] = black
        mons.append(dict(r=root, ms=ms, k=k, yaw=yaw, size=size, z=z, y=y))
    r, ms = load_monster('wolf', 'Idle_2'); add(r, ms, 0, .75, (3.5, 4.0))
    r, ms = load_monster('spider', 'Spider_Idle'); add(r, ms, 1, -.25, (4.4, 4.0))
    r, ms = load_monster('wasp', 'Wasp_Flying'); add(r, ms, 2, .55, (4.3, 4.2), z=.9)
    rz, arm = hall.load_wizard(); add(rz, [o for o in bpy.data.objects if o.type == 'MESH' and o.parent and (o.parent == arm or o.parent == rz)], 3, -.1, (4.3, 4.9))
    r, ms = load_monster('dragon', 'Dragon_Flying'); add(r, ms, 4, -.40, (5.6, 5.2), z=.5)
    def anim(t): f = (10 + t * 24) % 40; sc.frame_set(int(f), subframe=f - int(f))
    anim(0.8)
    for q in mons:      # scale each to its box and centre it over its mark
        place(q['r'], (0, 0, 0), q['yaw'], 0, 0, 1); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pts = []
        for o in q['ms']:
            e = o.evaluated_get(dg); me = e.to_mesh(); pts += [e.matrix_world @ v.co for v in list(me.vertices)[::7]]; e.to_mesh_clear()
        lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]; s_ = min(q['size'][0] / (hi[0] - lo[0]), q['size'][1] / (hi[2] - lo[2])); q['s'] = s_
        q['p'] = Vector((q['k'] * GAP - s_ * (lo[0] + hi[0]) / 2, q['y'] - s_ * (lo[1] + hi[1]) / 2, q['z'] - s_ * lo[2])); q['h'] = q['z'] + s_ * (hi[2] - lo[2]); q['front'] = q['y'] - s_ * (hi[1] - lo[1]) / 2
        c = COL[q['k']]; x = q['k'] * GAP
        # radial backlight behind it, two rim lights that trace its edges
        m = bpy.data.materials.new('back'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
        out = N('ShaderNodeOutputMaterial'); em = N('ShaderNodeEmission'); tc = N('ShaderNodeTexCoord'); gr = N('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; cr = N('ShaderNodeValToRGB'); L(tc.outputs['Object'], gr.inputs[0]); L(gr.outputs['Fac'], cr.inputs[0]); L(cr.outputs[0], em.inputs[0]); tr = N('ShaderNodeBsdfTransparent'); ad = N('ShaderNodeAddShader'); L(em.outputs[0], ad.inputs[0]); L(tr.outputs[0], ad.inputs[1]); L(ad.outputs[0], out.inputs[0]); m.surface_render_method = 'BLENDED'
        e = cr.color_ramp.elements; cc = Vector(srgb(c)); e[0].position = 0; e[0].color = (0, 0, 0, 1); e[1].position = .85; e[1].color = (*(cc * .9 + Vector((.12, .12, .12))), 1); n = e.new(.40); n.color = (*(cc * .28), 1)
        bk = quad('back', m); bk.matrix_world = TR((x, 5.0, 2.6), (math.pi / 2, 0, 0))
        for v in bk.data.vertices: v.co = Vector((v.co.x * 2.4, v.co.y * 2.4, 0))
        bk.scale = (5.4, 7.2, 1); bk.visible_shadow = False; q['em'] = em.inputs[1]
        q['rim'] = [point('rim', 0, Vector(srgb(c)) * .6 + Vector((.4, .4, .4)), (x + sx * 3.0, 1.9, 4.0), .3) for sx in (-1, 1)] + [point('top', 0, (1, 1, 1), (x, 1.2, 7.0), .3)]
        q['qm'] = text('?', '#ffd21f', 1.75, .045)
    # camera: quick slides with a short, never quite still, dwell at each monster
    def camx(t):
        x = 0.0
        for k in range(1, 5): x += GAP * smooth(T_ARR[k] - .20, T_ARR[k] + .10, t)
        return x - .55 + 1.0 * clamp(t / 2.65)
    def up(i, t):
        anim(t)
        for q in mons:
            a = t - T_ARR[q['k']]; on = 0 if a < 0 else 1 + 1.4 * math.exp(-a * 11); jump = .10 * math.exp(-a * 8) * math.sin(a * 30) if a > 0 else 0
            place(q['r'], q['p'], q['yaw'], 0, 0, q['s'] * (1 + .35 * jump)); q['em'].default_value = .95 * on
            for l in q['rim']: l.data.energy = 420 * on
            b = a - .07; z = min(2.5, q['h'] * .52); bill(q['qm'], (q['k'] * GAP, min(q['front'], -.5) - 1.5, z + .05 * math.sin(t * 7 + q['k'])), cam, back_out(b / .13) if b > 0 else 0.0, 1.0 if b > 0 else 0.0)
        last = max([x for x in T_ARR if x <= t], default=None); sh = shake(t, .05 * math.exp(-(t - last) * 12)) if last is not None else Vector((0, 0, 0))
        x = camx(t); vx = (camx(t + .02) - camx(t - .02)) / .04
        look(cam, Vector((x, -9.0, 1.35)) + sh, Vector((x + .012 * vx, 0, 2.35)) + sh * .5, math.radians(-.10 * vx)); bpy.context.view_layer.update()
    return 80, up


T_ARR = [0.05, 0.53, 1.00, 1.47, 1.94]


# ---------------------------------------------------------------- 4b. "adventure back to your nest": the duck and its eggs wander into the sewer
def shot_walk(sc):
    LB = sewer.sewer(); cam = new_cam(20); d, eggs, key = party()
    def up(i, t):
        LB.mood(0.0, t); y = -12.4 + 3.4 * t
        duck_walk(d, (0.05 * math.sin(t * 5), y, 0.02), math.pi, t, freq=3.4)
        for k, e in enumerate(eggs): egg_pose(e, ((-0.42, 0.45)[k], y - 0.85 - 0.35 * k, 0.02), t, ph=k * 1.3, hop=.2, freq=4)
        key.location = (0.7, y - 2.2, 2.6); key.data.energy = 150
        look(cam, (lerp(.95, .45, t / 1.2), y - 3.5 + .3 * t, lerp(.75, 1.75, ease_out(t / 1.1))), (0, y + 2.6, lerp(1.9, 1.5, ease_out(t / 1.1))), math.radians(lerp(-3, 0, t)))
    return 36, up


# ---------------------------------------------------------------- 5. a still key for the end card (transparent)
def shot_keyart(sc):
    cam = new_cam(60); look(cam, (0, -5.2, 0), (0, 0, 0)); k = make_key('art', gold('art', '#ffc02a', 0.22))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND').inputs[1].default_value = 0.8
    sun(3.0, (50, 0, -30))
    def up(i, t): place(k, (0, 0, 0.05), 0.35, 0, 0, 1.25)
    return 1, up


HALL_SHOTS = {'walk': shot_walk, 'bossin': shot_bossin, 'keys': shot_keys, 'dodge': shot_dodge}
FREE = {'model': shot_model, 'lineup': shot_lineup, 'keyart': shot_keyart}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 16, transparent=name in ('model', 'keyart'))
    if name in FREE: sc.view_settings.view_transform = 'Standard'
    else: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
    n, up = {**HALL_SHOTS, **FREE}[name](sc)
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    if name in HALL_SHOTS: render_mb(sc, n, up, out, step, only, steps=int(os.environ.get('RD_MB', '4')))
    else: render(sc, n, up, out, step, only)
    print("DONE", name, n)
