# Exploding Duck — meadow level shots (procedural low-poly "web game" look).
# Blender -b --disable-autoexec -P meadow.py -- <shot> <scale> <step> <outdir> [samples]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib

NEST_Y = 70.0
def px(y): return 1.6 * math.sin(y * 0.09) + 0.8 * math.sin(y * 0.031 + 1.0)
NX = px(NEST_Y)
def bump(x, y): return 0.0
def hgt(x, y):
    d = abs(x - px(min(y, NEST_Y)))
    s = smooth(3.0, 12.0, d)
    n1 = noise.noise(Vector((x * 0.07, y * 0.07, 0.0)))
    n2 = noise.noise(Vector((x * 0.025, y * 0.025, 5.0)))
    m = clamp((d - 16) / 26); m2 = clamp((y - 98) / 34)
    return s * (1.1 * n1 + 0.55) + m * m * (11 + 7 * n2) + m2 * m2 * (15 + 9 * n2) + bump(x, y)
def P(y, dx=0.0):
    x = px(y) + dx; return Vector((x, y, hgt(x, y)))
def tangent(y):
    return Vector((px(y + 0.1) - px(y - 0.1), 0.2, 0)).normalized()
NEST = Vector((NX, NEST_Y, hgt(NX, NEST_Y)))


def build_world():
    lib.FOG = ('#d9eeff', 24.0, 150.0, 0.92)
    sky('#3492ff', '#d9eeff', 1.0)
    sun(4.2, (52, 0, -38))
    g = [mat('grass%d' % i, h, rough=0.95, spec=0.05) for i, h in enumerate(['#6ad454', '#5fc94a', '#78dd61', '#55bd45'])]
    rock = mat('rockm', '#8e9c95', rough=0.95, spec=0.05); snow = mat('snow', '#f6faff', rough=0.8)
    xs = [-58 + 2 * i for i in range(59)]; ys = [-26 + 2 * j for j in range(94)]
    verts = [(x, y, hgt(x, y)) for y in ys for x in xs]
    faces = []; W = len(xs)
    for j in range(len(ys) - 1):
        for i in range(W - 1):
            a = j * W + i; faces.append((a, a + 1, a + W + 1, a + W))
    me = bpy.data.meshes.new('ground'); me.from_pydata(verts, [], faces)
    for m in g + [rock, snow]: me.materials.append(m)
    rnd = random.Random(3)
    for p in me.polygons:
        c = p.center
        if c.z > 13: p.material_index = 5
        elif c.z > 6.5: p.material_index = 4
        else:
            n = noise.noise(Vector((c.x * 0.11, c.y * 0.11, 9.0)))
            p.material_index = int(clamp((n + 0.6) / 1.2) * 3.99) if rnd.random() < 0.8 else rnd.randrange(4)
    link(bpy.data.objects.new('ground', me))

    # path
    pm = mat('path', '#ecd093', rough=0.95, spec=0.05)
    v = []; f = []
    n = int((NEST_Y - 1.5 + 24) / 0.5) + 1
    for k in range(n):
        y = -24 + 0.5 * k
        tg = tangent(y); nr = Vector((tg.y, -tg.x, 0)); w = 1.2 + 0.13 * math.sin(y * 1.7)
        c = Vector((px(y), y, 0))
        for sgn in (-1, 1):
            q = c + nr * w * sgn; v.append((q.x, q.y, hgt(q.x, q.y) + 0.04))
        if k: f.append((2 * k - 2, 2 * k - 1, 2 * k + 1, 2 * k))
    pme = bpy.data.meshes.new('path'); pme.from_pydata(v, [], f); pme.materials.append(pm)
    link(bpy.data.objects.new('path', pme))

    # props
    mb = MB()
    trunk = mat('trunk', '#8a5a3c'); pine = [mat('pine0', '#2f9a58'), mat('pine1', '#3bb066')]
    leaf = [mat('leaf0', '#8fe05a'), mat('leaf1', '#6fd04e'), mat('leaf2', '#ffb347')]
    stone = [mat('st0', '#a3acb2'), mat('st1', '#868f97')]
    bush = mat('bush', '#3fae52'); tuft = mat('tuft', '#49b548')
    fl = [mat('fl0', '#ffffff', emit=0.3), mat('fl1', '#ff7fb6', emit=0.3), mat('fl2', '#ffe14a', emit=0.3)]
    def ok(x, y, mind):
        d = abs(x - px(min(y, NEST_Y)))
        return d > mind and (Vector((x, y)) - Vector((NX, NEST_Y))).length > 5.0
    cnt = 0
    while cnt < 170:
        x = rnd.uniform(-44, 44); y = rnd.uniform(-22, 150)
        if not ok(x, y, 3.6): continue
        z = hgt(x, y)
        if z > 7: continue
        s = rnd.uniform(0.9, 1.9); r = rnd.uniform(0, 6.28); cnt += 1
        base = Matrix.Translation((x, y, z - 0.1)) @ Matrix.Rotation(r, 4, 'Z') @ Matrix.Diagonal((s, s, s, 1))
        if rnd.random() < 0.6:
            mb.add('cone', trunk, base @ TR((0, 0, 0.4)), seg=5, r1=0.2, r2=0.14, d=0.9)
            for k, (rr, dd, zz) in enumerate([(1.05, 1.3, 1.3), (0.82, 1.15, 2.0), (0.56, 1.0, 2.65)]):
                mb.add('cone', pine[k % 2], base @ TR((0, 0, zz)), seg=7, r1=rr, d=dd)
        else:
            lm = leaf[2] if rnd.random() < 0.12 else leaf[rnd.randrange(2)]
            mb.add('cone', trunk, base @ TR((0, 0, 0.65)), seg=5, r1=0.2, r2=0.13, d=1.4)
            mb.add('ico', lm, base @ TR((0, 0, 2.0), (0.2, 0.3, 0), (1.15, 1.1, 1.0)), sub=1)
            mb.add('ico', lm, base @ TR((0.6, 0.2, 1.55), (0.5, 0.1, 0), (0.65, 0.65, 0.6)), sub=1)
    for k in range(46):
        while True:
            x = rnd.uniform(-20, 20); y = rnd.uniform(-22, 110)
            if ok(x, y, 1.9): break
        s = rnd.uniform(0.25, 0.9)
        mb.add('ico', stone[k % 2], TR((x, y, hgt(x, y) + 0.1 * s), (rnd.random(), rnd.random(), rnd.random()), (s, s * rnd.uniform(0.7, 1.2), s * rnd.uniform(0.5, 0.8))), sub=1)
    for k in range(60):
        while True:
            x = rnd.uniform(-22, 22); y = rnd.uniform(-22, 110)
            if ok(x, y, 2.6): break
        s = rnd.uniform(0.4, 0.8)
        mb.add('ico', bush, TR((x, y, hgt(x, y) + 0.2 * s), (0, 0, rnd.random() * 6), (s * 1.2, s, s * 0.75)), sub=1)
    for k in range(260):
        while True:
            y = rnd.uniform(-22, 100); x = px(min(y, NEST_Y)) + rnd.choice((-1, 1)) * rnd.uniform(1.5, 9)
            if ok(x, y, 1.45): break
        z = hgt(x, y)
        if rnd.random() < 0.45:
            m = fl[rnd.randrange(3)]
            mb.add('cube', tuft, TR((x, y, z + 0.11), (0, 0, 0), (0.025, 0.025, 0.22)))
            mb.add('cone', m, TR((x, y, z + 0.25), (math.pi, 0, 0), (1, 1, 1)), seg=5, r1=0.1, d=0.1)
        else:
            for q in range(3):
                mb.add('cone', tuft, TR((x + 0.07 * math.cos(q * 2.1), y + 0.07 * math.sin(q * 2.1), z + 0.14), (0.25 * math.cos(q * 2.1), 0.25 * math.sin(q * 2.1), 0), (1, 1, 1)), seg=3, r1=0.055, d=0.32)
    mb.obj('props')

    # clouds
    cb = MB(); cm = mat('cloud', '#ffffff', emit=0.75, rough=1.0, fog=False)
    for k in range(13):
        cx = rnd.uniform(-90, 90); cy = rnd.uniform(60, 260); cz = rnd.uniform(26, 48)
        for q in range(rnd.randrange(3, 6)):
            s = rnd.uniform(4, 8)
            cb.add('ico', cm, TR((cx + rnd.uniform(-7, 7), cy + rnd.uniform(-3, 3), cz + rnd.uniform(-1, 1)), (0, 0, 0), (s, s * 0.8, s * 0.42)), sub=1)
    cb.obj('clouds', shadow=False)

    # nest + beacon + marker
    nb = MB(); twig = [mat('twig0', '#8b5e34'), mat('twig1', '#a9753f'), mat('twig2', '#6f4826')]; straw = mat('straw', '#f0d27a')
    nb.add('disc', straw, TR((0, 0, 0.1)), r=0.95, seg=14)
    nb.add('disc', pm, TR((0, 0.3, 0.045), (0, 0, 0), (1, 1, 1)), r=2.9, seg=18)
    for k in range(64):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0.85, 1.25); z = rnd.uniform(0.06, 0.5)
        nb.add('cube', twig[k % 3], TR((rr * math.cos(a), rr * math.sin(a), z), (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), a + math.pi / 2 + rnd.uniform(-0.5, 0.5)), (rnd.uniform(0.5, 0.95), 0.085, 0.085)))
    nest = nb.obj('nest'); nest.location = NEST
    bb = MB(); bm1 = emis('#ffe14a', 1.3, 0.2); bm2 = emis('#fff6b8', 1.6, 0.35)
    bb.add('tube', bm1, TR((0, 0, 30)), seg=20, r1=1.0, r2=1.0, d=60)
    bb.add('tube', bm2, TR((0, 0, 30)), seg=12, r1=0.35, r2=0.35, d=60)
    beacon = bb.obj('beacon', shadow=False); beacon.location = NEST
    db = MB(); dm = emis('#ffd21f', 1.3)
    db.add('cone', dm, TR((0, 0, 0.3)), seg=4, r1=0.36, d=0.6)
    db.add('cone', dm, TR((0, 0, -0.3), (math.pi, 0, 0)), seg=4, r1=0.36, d=0.6)
    marker = db.obj('marker', shadow=False)
    return {'nest': nest, 'beacon': beacon, 'marker': marker}


def marker_pose(W, t, cam, tx=None, size=1.0, h=2.6, tsize=1.0):
    p = NEST + Vector((0, 0, h + 0.18 * size * math.sin(t * 5)))
    place(W['marker'], p, t * 3.0, 0, 0, size)
    if tx: bill(tx, p + Vector((0, 0, 0.95 * size * tsize + 0.2 * size)), cam, size * tsize)


# ------------------------------------------------------------------ shots
def shot_walk():
    W = build_world(); cam = new_cam(24); d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    sl = [(make_slime('s0', '#a45cff'), 2.7, 23.0, 0.0), (make_slime('s1', '#ff5c7a', 'spike'), -2.9, 28.0, 1.2),
          (make_slime('s2', '#4fd6ff'), 1.2, 36.0, 0.6)]
    bars = [make_bar() for _ in sl]
    tx = text('NEST', '#ffd21f', 1.0)
    def up(i, t):
        y = 8 + 3.0 * t
        p = P(y)
        duck_walk(d, p, yaw_to(tangent(y)), t)
        for k, e in enumerate(eggs): egg_pose(e, P(y - 0.9 - 0.6 * k), t, ph=k * 1.1)
        look(cam, (px(y - 4.5) * 0.7 + 0.3, y - 5.2, 2.6), (px(y + 2.8), y + 2.8, -0.31))
        for (o, dx, yy, ph), b in zip(sl, bars):
            q = P(yy, dx); z = slime_pose(o, q, yaw_to((p - q).normalized()), t, ph=ph)
            bar(b, q + Vector((0, 0, 1.3 + z)), 1.0, cam)
        marker_pose(W, t, cam, tx, size=2.2, h=5.0)
    return 43, up


def shot_explode():
    W = build_world(); cam = new_cam(26); d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    C = P(22.0)
    cols = ['#a45cff', '#ff5c7a', '#4fd6ff', '#a45cff', '#ffa23d', '#4fd6ff', '#ff5c7a', '#ffa23d']
    kinds = ['slime', 'spike', 'slime', 'slime', 'slime', 'slime', 'spike', 'slime']
    N = 8
    sl = [make_slime('s%d' % k, cols[k], kinds[k]) for k in range(N)]; bars = [make_bar() for _ in range(N)]
    dmg = [text('-99', '#ffe14a', 0.5) for _ in range(N)]
    fm = emis('#ff7a1a', 2.2); f2 = emis('#ffd23a', 2.6); cm = emis('#fffbe0', 3.0); rm = emis('#ffffff', 2.0)
    b = MB(); b.add('ico', fm, Matrix.Identity(4), sub=3); fire = b.obj('fire', True, False)
    b = MB(); b.add('ico', f2, Matrix.Identity(4), sub=3); fire2 = b.obj('fire2', True, False)
    b = MB(); b.add('ico', cm, Matrix.Identity(4), sub=3); core = b.obj('core', True, False)
    b = MB(); b.add('tube', rm, Matrix.Identity(4), seg=40, r1=1.0, r2=0.78, d=0.04); ring = b.obj('ring', False, False)
    sm = [mat('smoke%d' % k, '#8d8792', alpha=0.9, fog=False, rough=1.0) for k in range(9)]
    smoke = []
    for k in range(9):
        b = MB(); b.add('ico', sm[k], Matrix.Identity(4), sub=2); smoke.append(b.obj('smoke', True, False))
    scm = emis('#1c1612', 1.0, 0.0); b = MB(); b.add('disc', scm, Matrix.Identity(4), r=1.0, seg=20); scorch = b.obj('scorch', False, False)
    dbm = [mat('deb0', '#6b4a2e'), mat('deb1', '#5fc94a'), mat('deb2', '#ecd093')]
    deb = []
    for k in range(16):
        b = MB(); b.add('cube', dbm[k % 3], Matrix.Identity(4)); deb.append(b.obj('deb', False, False))
    flash = point('flash', 0, (1, 0.6, 0.2), C + Vector((0, 0, 1.2)), 0.6)
    te = 10 / 30.0
    cbase = C + Vector((2.3, -5.2, 3.9)); ctgt = C + Vector((0, 0.5, 0.8))
    dyaw = yaw_to(Vector((2.3, -5.2, 0)).normalized())
    rnd = random.Random(4)
    rv = [(rnd.uniform(0, 6.28), rnd.uniform(3, 9), rnd.uniform(5, 11)) for _ in range(16)]
    def up(i, t):
        tau = t - te
        k0 = clamp(t / te)
        sh = shake(t, 0.03 * k0) if tau < 0 else shake(t, 0.33 * math.exp(-tau * 4.5))
        look(cam, vlerp(cbase, cbase + (ctgt - cbase) * 0.1, k0) + sh, ctgt + sh * 0.6)
        if tau < 0:
            s = 1 + 0.42 * k0 * k0 + 0.03 * math.sin(t * 90)
            place(d, C + Vector((0.03 * math.sin(t * 120), 0, 0)), dyaw, 0.05 * math.sin(t * 80), 0, (s, s, s * (1 - 0.06 * k0)))
        else:
            w = math.exp(-tau * 6) * math.cos(tau * 26)
            place(d, C + Vector((0, 0, 0.9 * math.sin(clamp(tau / 0.42) * math.pi))), dyaw, 0, 0, (1 - 0.22 * w, 1 - 0.22 * w, 1 + 0.4 * w))
        for k in range(N):
            a = k * math.tau / N + 0.35; dr = Vector((math.cos(a), math.sin(a), 0))
            if tau < 0:
                q = C + dr * lerp(3.5, 1.75, k0); q.z = hgt(q.x, q.y)
                z = slime_pose(sl[k], q, yaw_to(-dr), t, freq=4.2, hop=0.3, ph=k * 0.9)
                bar(bars[k], q + Vector((0, 0, 1.3 + z)), 1.0, cam)
                bill(dmg[k], q, cam, 0.0)
            else:
                dist = 1.75 + 11 * (1 - math.exp(-tau * 3.2))
                q = C + dr * dist + Vector((0, 0, 0.4 + 8.5 * tau - 9.0 * tau * tau))
                s = max(0.05, 1 - 0.55 * tau)
                place(sl[k], q, yaw_to(-dr) + tau * (9 + k), tau * 7 * (1 if k % 2 else -1), tau * 11, s)
                bar(bars[k], q + Vector((0, 0, 1.2)), max(0.0, 1 - tau * 9), cam, show=tau < 0.14)
                q0 = C + dr * 1.9
                bill(dmg[k], q0 + Vector((0, 0, 1.2 + 2.3 * ease_out(tau / 0.55))), cam, back_out(tau / 0.12) * (1.0 + 0.15 * (k % 3)), 1 - smooth(0.45, 0.75, tau))
        for k, e in enumerate(eggs):
            base = C + Vector((-0.75 + 0.75 * k, 3.1 + 0.25 * (k % 2), 0))
            if tau < 0:
                base.z = hgt(base.x, base.y); egg_pose(e, base, t, ph=k * 1.1, hop=0.05, freq=7)
            else:
                push = 1.5 * ease_out(tau / 0.45); q = base + Vector((0.2 * (k - 1) * push, push, 0)); q.z = hgt(q.x, q.y) + 0.5 * math.sin(clamp(tau / 0.45) * math.pi)
                place(e, q, tau * 6 * (k - 1.2), 0.5 * math.sin(tau * 14) * math.exp(-tau * 3), -0.9 * math.exp(-tau * 4), 1.0)
        # fx
        if tau < 0:
            for o in [fire, fire2, core, ring, scorch] + smoke + deb: place(o, (0, 0, -80), sc=0.01)
            flash.data.energy = 0
        else:
            R = 0.6 + 4.2 * (1 - math.exp(-tau * 10))
            place(fire, C + Vector((0, 0, 0.9)), tau * 2, 0, 0, R); set_alpha(fm, 1 - smooth(0.13, 0.4, tau))
            place(fire2, C + Vector((0, 0, 0.9)), tau * 3, 0, 0, R * 0.78); set_alpha(f2, 1 - smooth(0.1, 0.34, tau))
            place(core, C + Vector((0, 0, 0.9)), 0, 0, 0, R * 0.55); set_alpha(cm, 1 - smooth(0.05, 0.25, tau))
            RR = 0.8 + 13 * (1 - math.exp(-tau * 5.5))
            place(ring, C + Vector((0, 0, 0.12)), 0, 0, 0, (RR, RR, 1)); set_alpha(rm, 0.9 * (1 - smooth(0.1, 0.55, tau)))
            place(scorch, C + Vector((0, 0, 0.06)), 0, 0, 0, (1.5, 1.5, 1)); set_alpha(scm, 0.55 * smooth(0.0, 0.08, tau))
            for k, o in enumerate(smoke):
                a = k * 0.7; rr = 0.9 + 1.6 * (1 - math.exp(-tau * 4))
                s = (0.28 + 1.0 * tau) * (0.8 + 0.1 * (k % 4))
                place(o, C + Vector((rr * math.cos(a) * (0.5 + 0.1 * k), rr * math.sin(a) * (0.5 + 0.1 * k), 0.8 + (2.0 + 0.5 * (k % 3)) * tau)), a, 0, 0, s)
                set_alpha(sm[k], 0.5 * smooth(0.12, 0.25, tau) * (1 - smooth(0.35, 0.8, tau)))
            for k, o in enumerate(deb):
                a, vr, vz = rv[k]
                q = C + Vector((math.cos(a) * vr * tau, math.sin(a) * vr * tau, 0.3 + vz * tau - 9.8 * tau * tau))
                place(o, q, tau * 9, tau * 13, tau * 7, 0.16 + 0.05 * (k % 3))
            flash.data.energy = 9000 * math.exp(-tau * 9)
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 37, up


def shot_path():
    W = build_world(); cam = new_cam(30); d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    tx = text('NEST  40m', '#ffd21f', 1.0)
    sl = [(make_slime('s0', '#a45cff'), 2.2, 44.0, 0.0), (make_slime('s1', '#ff5c7a', 'spike'), -2.4, 50.0, 1.2),
          (make_slime('s2', '#4fd6ff'), 1.9, 57.0, 0.6), (make_slime('s3', '#ffa23d'), -1.6, 62.0, 2.0)]
    bars = [make_bar() for _ in sl]
    def up(i, t):
        y = 30 + 3.0 * t
        p = P(y)
        duck_walk(d, p, yaw_to(tangent(y)), t)
        for k, e in enumerate(eggs): egg_pose(e, P(y - 0.9 - 0.6 * k), t, ph=k * 1.1)
        k = ease_out(t / 1.0)
        cp = Vector((px(y - 5) * 0.6 + 0.3 - 0.4 * k, y - 5.2 - 3.8 * k, 2.6 + 6.0 * k))
        pit = math.radians(lerp(20, 29, k)); xo = lerp(px(y + 2.8), lerp(px(y + 8), NX, 0.35), k)
        look(cam, cp, (xo, cp.y + 10 * math.cos(pit), cp.z - 10 * math.sin(pit)))
        for (o, dx, yy, ph), b in zip(sl, bars):
            q = P(yy, dx); z = slime_pose(o, q, yaw_to((p - q).normalized()), t, ph=ph)
            bar(b, q + Vector((0, 0, 1.3 + z)), 1.0, cam, w=1.1, h=0.16)
        marker_pose(W, t, cam, tx, size=lerp(2.0, 2.8, k), h=5.0, tsize=1.1)
    return 35, up


def shot_nest():
    W = build_world(); cam = new_cam(32)
    ghosts = [make_egg('ghost%d' % i, ghost=True) for i in range(3)]
    spm = emis('#fff3a0', 2.0); sparks = []
    for k in range(12):
        b = MB(); b.add('cone', spm, TR((0, 0, 0.06)), seg=4, r1=0.06, d=0.12); b.add('cone', spm, TR((0, 0, -0.06), (math.pi, 0, 0)), seg=4, r1=0.06, d=0.12)
        sparks.append(b.obj('spark', False, False))
    glow = point('nestglow', 200, (1, 0.85, 0.35), NEST + Vector((0, 0, 1.2)), 0.5)
    W['beacon'].scale = (0.22, 0.22, 1)
    def up(i, t):
        k = ease_out(t / 1.1)
        a = math.radians(lerp(-118, -88, k)); r = lerp(7.2, 5.0, k)
        look(cam, NEST + Vector((r * math.cos(a), r * math.sin(a), lerp(3.3, 2.4, k))), NEST + Vector((0, 0, 1.2)))
        for j, g in enumerate(ghosts):
            an = j * math.tau / 3 + 0.5
            s = 1.25 + 0.06 * math.sin(t * 6 + j)
            place(g, NEST + Vector((0.48 * math.cos(an), 0.48 * math.sin(an), 0.12)), an, 0.12 * math.sin(an), 0, s)
        for j, o in enumerate(sparks):
            u = (t * 0.9 + j * 0.137) % 1.0; an = j * 2.4
            place(o, NEST + Vector((0.9 * math.cos(an), 0.9 * math.sin(an), 0.3 + 2.6 * u)), t * 4 + j, 0, 0, 1.3 * math.sin(u * math.pi))
        marker_pose(W, t, cam, None, size=0.85, h=2.15)
    return 35, up


def shot_eggs():
    W = build_world(); cam = new_cam(34); d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    hb = make_egg_half('half_b', False); ht = make_egg_half('half_t', True)
    yb = MB(); yw = mat('yolkw', '#fffdf2', rough=0.2, spec=0.8, emit=0.3); yy = mat('yolky', '#ffb81c', rough=0.2, spec=0.9, emit=0.35)
    yb.add('disc', yw, TR((0, 0, 0.05), (0, 0, 0), (1.25, 0.95, 1)), r=0.4, seg=11)
    yb.add('disc', yw, TR((0.33, 0.2, 0.05)), r=0.17, seg=8)
    yb.add('disc', yw, TR((-0.36, -0.14, 0.05)), r=0.14, seg=8)
    yb.add('ico', yy, TR((0.05, 0.02, 0.07), (0, 0, 0), (0.16, 0.16, 0.07)), sub=2)
    yolk = yb.obj('yolk', True, False)
    pjm = emis('#c04dff', 2.5); b = MB(); b.add('ico', pjm, Matrix.Identity(4), sub=2); proj = b.obj('proj', True, False)
    pl = point('projlight', 0, (0.8, 0.3, 1.0), (0, 0, 0), 0.2)
    minus = text('-1 EGG', '#ff3b3b', 0.3)
    bang = text('!', '#ffffff', 0.5)
    thit = 19 / 30.0
    ystop = 40 + 2.6 * thit
    hitp = P(ystop - 1.3 - 1.6)
    def up(i, t):
        tau = t - thit
        y = 40 + 2.6 * min(t, thit) + (0.1 * ease_out(tau / 0.3) if tau > 0 else 0)
        p = P(y); tg = tangent(y)
        if tau < 0: duck_walk(d, p, yaw_to(tg), t)
        else:
            turn = ease_out(tau / 0.22) * math.radians(165)
            place(d, p + Vector((0, 0, 0.45 * math.sin(clamp(tau / 0.32) * math.pi))), yaw_to(tg) + turn, 0, 0, 1.0)
        for k, e in enumerate(eggs):
            q = P(y - 1.3 - 0.8 * k)
            if k == 2 and tau >= 0: place(e, (0, 0, -60), sc=0.01); continue
            if tau < 0: egg_pose(e, q, t, ph=k * 1.1)
            else:
                j = 0.55 * math.sin(clamp((tau - 0.04 * k) / 0.36) * math.pi)
                egg_pose(e, q + Vector((0, 0, j)), t, ph=k * 1.1, hop=0.035, freq=11)
        G = P(y - 2.1)
        base = G + Vector((2.55, -2.7, 1.3)); tgt = G + Vector((-0.15, 0.6, 0.38))
        if tau > 0:
            k = ease_out(tau / 0.3)
            base = base.lerp(hitp + Vector((3.1, -2.9, 1.45)), k); tgt = tgt.lerp(hitp + Vector((0.3, 0.62, 0.42)), k)
            sh = shake(t, 0.07 * math.exp(-tau * 6)); base += sh; tgt += sh
        look(cam, base, tgt)
        if tau < 0:
            u = clamp((t - (thit - 0.3)) / 0.3)
            src = hitp + Vector((-4.6, 3.4, 2.2)); dst = hitp + Vector((0, 0, 0.25))
            q = src.lerp(dst, u) + Vector((0, 0, 0.9 * math.sin(u * math.pi)))
            place(proj, q, t * 20, t * 14, 0, 0.24 if t > thit - 0.3 else 0.001)
            pl.location = q; pl.data.energy = 120 if t > thit - 0.3 else 0
            for o in (hb, ht, yolk): place(o, (0, 0, -60), sc=0.01)
            bill(minus, hitp, cam, 0.0); bill(bang, hitp, cam, 0.0)
        else:
            place(proj, (0, 0, -60), sc=0.001); pl.data.energy = 220 * math.exp(-tau * 14); pl.location = hitp + Vector((0, 0, 0.4))
            place(hb, hitp + Vector((0.05, 0.05, 0.0)), 0.6, 0.55 * ease_out(tau / 0.15), 0.25, 1.0)
            q = hitp + Vector((-0.55 * ease_out(tau / 0.4), 0.5 * ease_out(tau / 0.4), max(0.0, 0.2 + 2.2 * tau - 7.5 * tau * tau)))
            place(ht, q, tau * 3, min(tau * 9, 2.4), min(tau * 6, 1.9), 1.0)
            place(yolk, hitp + Vector((0.1, -0.12, hgt(hitp.x, hitp.y) - hitp.z)), 0.4, 0, 0, back_out(tau / 0.16) * 1.05)
            bill(minus, hitp + Vector((0.1, 0, 0.7 + 0.45 * ease_out(tau / 0.5))), cam, back_out(tau / 0.12), 1.0)
            e1 = P(y - 1.3)
            bill(bang, e1 + Vector((0, 0, 1.25)), cam, back_out((tau - 0.05) / 0.1) if tau > 0.05 else 0.0, 1 - smooth(0.5, 0.7, tau))
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 51, up


def shot_horde():
    W = build_world(); cam = new_cam(21); d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    rnd = random.Random(11)
    cols = ['#a45cff', '#ff5c7a', '#4fd6ff', '#ffa23d', '#ff4fd0']
    mobs = []
    for k in range(20):
        kind = 'spike' if k % 4 == 1 else 'slime'
        mobs.append(dict(o=make_slime('m%d' % k, cols[k % 5], kind), dx=rnd.uniform(-5.2, 5.2), back=3.2 + k * 0.62 + rnd.uniform(-0.3, 0.3),
                         sc=rnd.uniform(0.85, 1.55), ph=rnd.uniform(0, 3), f=rnd.uniform(3.0, 4.2), bar=make_bar()))
    king = make_slime('king', '#7a3cff', 'king'); kbar = make_bar()
    bats = [(make_bat('bat%d' % k), rnd.uniform(-3.5, 3.5), 4.5 + 2.2 * k, 2.3 + 0.5 * (k % 3), make_bar()) for k in range(5)]
    dm = mat('dust', '#f3e3bd', alpha=0.8, rough=1.0); dust = []
    for k in range(10):
        b = MB(); b.add('ico', dm, Matrix.Identity(4), sub=1); dust.append(b.obj('dust', False, False))
    def up(i, t):
        y = 44 + 5.0 * t
        p = P(y); fw = tangent(y)
        duck_walk(d, p, yaw_to(fw), t, freq=5.0, amp=1.25, pitch=0.16)
        for k, e in enumerate(eggs):
            egg_pose(e, P(y - 0.35 - 0.5 * k, (-0.85, 0.9, -1.55)[k]), t, ph=k * 1.3, hop=0.3, freq=5.5)
        sh = shake(t, 0.035)
        look(cam, Vector((px(y + 4.6) + 0.75, y + 4.6, 0.85)) + sh, Vector((px(y) + 0.1, y - 3.0, 0.95)) + sh)
        close = 1.3 * t
        for m in mobs:
            q = P(y - m['back'] + close, m['dx'])
            z = slime_pose(m['o'], q, yaw_to(fw), t, freq=m['f'], hop=0.55, ph=m['ph'], sc=m['sc'])
            bar(m['bar'], q + Vector((0, 0, 1.15 * m['sc'] + z + 0.2)), 1.0, cam, w=0.85 * m['sc'], h=0.12 * m['sc'])
        q = P(y - 15.5 + close, 0.4)
        z = slime_pose(king, q, yaw_to(fw), t, freq=2.2, hop=0.9, ph=0.3, sc=4.4)
        bar(kbar, q + Vector((0, 0, 5.6 + z)), 1.0, cam, w=3.6, h=0.42)
        for b, dx, back, hz, bb in bats:
            q = P(y - back + close * 1.2, dx) + Vector((0, 0, hz))
            bat_pose(b, q, yaw_to(fw), t, ph=dx * 3, sc=1.25)
            bar(bb, q + Vector((0, 0, 0.75)), 1.0, cam, w=0.8, h=0.11)
        for k, o in enumerate(dust):
            u = (t * 2.6 + k * 0.1) % 1.0
            q = P(y - 0.5 - 2.4 * u, 0.5 * math.sin(k * 2.3))
            place(o, q + Vector((0, 0, 0.15 + 0.5 * u)), k, 0, 0, 0.14 + 0.36 * u)
        set_alpha(dm, 0.75)
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 35, up


SHOTS = {'walk': shot_walk, 'explode': shot_explode, 'path': shot_path, 'nest': shot_nest, 'eggs': shot_eggs, 'horde': shot_horde}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 16)
    sc.view_settings.view_transform = 'Standard'
    try: sc.view_settings.look = 'Medium High Contrast'
    except Exception as e: print("look:", e)
    n, up = SHOTS[name]()
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    render(sc, n, up, out, step, only)
    print("DONE", name, n)
