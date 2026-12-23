# The O ALGO boss, modelled in code from the meme picture: bald pear-shaped head, huge frown, white T-shirt, black shorts.
# Front is -Y, feet on z=0, about 3.3 tall at scale 1. Everything is posed from code: Boss.pose(...).
from lib import *

SKIN = Vector(srgb('#c98f66')); PALE = Vector(srgb('#dcab82')); RED = Vector(srgb('#bb6248')); DARK = Vector(srgb('#6e3d28')); LIP = Vector(srgb('#c4766a')); BEARD = Vector(srgb('#a5765a'))
G = lambda d, s: math.exp(-(d / s) ** 2)


def curve(tab):
    """Catmull-Rom through (z, w) rows -> function w(z)."""
    tab = sorted(tab)
    def f(z):
        z = clamp(z, tab[0][0], tab[-1][0])
        k = max(i for i in range(len(tab) - 1) if tab[i][0] <= z)
        a, b = tab[k], tab[k + 1]; pa = tab[max(0, k - 1)]; nb = tab[min(len(tab) - 1, k + 2)]; h = b[0] - a[0]; t = (z - a[0]) / h
        ma = (b[1] - pa[1]) / (b[0] - pa[0]) * h; mb = (nb[1] - a[1]) / (nb[0] - a[0]) * h
        return (2 * t**3 - 3 * t**2 + 1) * a[1] + (t**3 - 2 * t**2 + t) * ma + (-2 * t**3 + 3 * t**2) * b[1] + (t**3 - t**2) * mb
    return f


W = curve([(1.30, .10), (1.27, .185), (1.20, .28), (1.08, .372), (.95, .435), (.80, .49), (.62, .545), (.45, .575), (.28, .56), (.12, .515), (0, .475), (-.15, .44), (-.3, .42)])
ZTOP = 1.325
zm = lambda x: 0.405 - 2.6 * x * x - 14 * x ** 4            # the mouth line: a deep frown
XM = 0.215                                                   # half width of the mouth


def seg_d(px, pz, a, b):
    t = clamp(((px - a[0]) * (b[0] - a[0]) + (pz - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))
    return math.hypot(px - a[0] - t * (b[0] - a[0]), pz - a[1] - t * (b[1] - a[1]))


def feat(x, z):
    ax = abs(x)
    f = .045 * G(ax - .13, .15) * G(z - .895, .045) - .02 * G(x, .05) * G(z - .90, .03)
    f -= .06 * G(ax - .165, .085) * G(z - .80, .055)
    f += .075 * G(x, .042) * G(z - .74, .10) + .15 * G(x, .062) * G(z - .605, .052) + .085 * G(ax - .088, .04) * G(z - .585, .038)
    f += .045 * G(x, .2) * G(z - .43, .10) + .06 * G(ax - .34, .13) * G(z - .50, .14)
    f -= .026 * math.exp(-(seg_d(ax, z, (.135, .60), (.275, .34)) / .02) ** 2)
    f += .075 * G(x, .17) * G(z - .215, .065) - .035 * G(x, .17) * G(z - .30, .025)
    f += .018 * G(ax - .165, .07) * G(z - .715, .025) - .012 * G(ax - .165, .08) * G(z - .685, .012)
    c = .095 + .55 * x * x; f += (-.05 * G(z - c, .02) + .045 * G(z - c + .075, .05)) * (1 - smooth(.36, .5, ax))
    f -= .007 * (G(z - 1.0 - .2 * x * x, .009) + G(z - 1.05 - .2 * x * x, .009)) * (1 - smooth(.12, .25, ax))
    return f


def skin_col(x, z, front):
    ax = abs(x); c = SKIN.lerp(PALE, smooth(.75, 1.15, z) * .8)
    if front:
        c = c.lerp(RED, .55 * G(ax - .35, .13) * G(z - .55, .13) + .5 * G(x, .10) * G(z - .60, .05))
        c = c.lerp(BEARD, .55 * G(x, .33) * G(z - .30, .13))
        c = c.lerp(DARK, .55 * math.exp(-(seg_d(ax, z, (.135, .60), (.275, .34)) / .017) ** 2) + .5 * G(ax - .165, .085) * G(z - .79, .05) + .4 * G(ax - .165, .08) * G(z - .687, .012))
        c = c.lerp(DARK, .75 * G(z - .095 - .55 * x * x, .018) * (1 - smooth(.36, .5, ax)) + .3 * G(x, .15) * G(z - .30, .02))
        c = c.lerp(DARK, .28 * (G(z - 1.0 - .2 * x * x, .008) + G(z - 1.05 - .2 * x * x, .008)) * (1 - smooth(.12, .25, ax)))
        c = c.lerp(DARK, .75 * G(ax - .05, .022) * G(z - .562, .014))
    else: c = c.lerp(RED, .12)
    return c


def surf(x, z):
    """Front surface y of the closed head."""
    w = W(z); q = math.sqrt(max(.0, 1 - (x / w) ** 2)); return -(.93 * w * q + feat(x, z) * q) - .05 * G(z - .42, .25)


def jaw(x, z, c=1.0):
    """How far a face point moves when the mouth is fully open: (dy, dz)."""
    ax = abs(x); w = lerp(.022, .17, smooth(.17, .42, ax)); m = zm(min(ax, XM))
    k = smooth(m + w, m - w, z) if False else 1 - smooth(m - w, m + w, z)
    k *= smooth(-.14, .10, z) * max(0.0, c) ** .5
    return -.07 * k, -.27 * k


class Mesh:
    """Vertices in two states (mouth closed, mouth open), one colour per vertex, one material per face."""
    def __init__(s): s.a = []; s.b = []; s.c = []; s.f = []; s.m = []
    def grid(s, rows, cols, fn, mi, wrap=False, flip=False):
        n = len(s.a)
        for i in range(rows):
            for j in range(cols):
                p, q, c = fn(i, j); s.a.append(p); s.b.append(q); s.c.append(c)
        for i in range(rows - 1):
            for j in range(cols if wrap else cols - 1):
                k = (j + 1) % cols; f = (n + i * cols + j, n + i * cols + k, n + (i + 1) * cols + k, n + (i + 1) * cols + j)
                s.f.append(f[::-1] if flip else f); s.m.append(mi)
    def ball(s, c, r, col, mi, d=(0, 0, 0), u=20, v=12, zero=False):
        c = Vector(c); d = Vector(d)
        def fn(i, j):
            t = math.pi * i / (v - 1); a = math.tau * j / u; o = Vector((r[0] * math.sin(t) * math.cos(a), r[1] * math.sin(t) * math.sin(a), r[2] * math.cos(t)))
            return (c + o * (.02 if zero else 1), c + d + o, col)
        s.grid(v, u, fn, mi, True, True)
    def obj(s, name, mats):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in s.a], [], s.f)
        for m in mats: me.materials.append(m)
        for p, m in zip(me.polygons, s.m): p.material_index = m; p.use_smooth = True
        at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        for i, c in enumerate(s.c): at.data[i].color = (*c, 1)
        o = link(bpy.data.objects.new(name, me))
        o.shape_key_add(name='Basis'); k = o.shape_key_add(name='open')
        for i, p in enumerate(s.b): k.data[i].co = p
        return o


def vcol(name, rough, spec=.35, sss=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.08, .03, .015)
    if emit: nt.links.new(a.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m


def make_head():
    M = Mesh(); R_, S_ = 190, 230
    zs = []; prof = [(ZTOP, 0.0), (1.322, .03), (1.314, .065)] + [(lerp(1.30, -.3, i / 400), 0) for i in range(401)]
    prof = [(z, w if i < 3 else W(z)) for i, (z, w) in enumerate(prof)]; L = [0]
    for p, q in zip(prof, prof[1:]): L.append(L[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    for i in range(R_):
        t = L[-1] * i / (R_ - 1); k = min(len(L) - 2, max(j for j in range(len(L)) if L[j] <= t)); u = (t - L[k]) / (L[k + 1] - L[k]); zs.append((lerp(prof[k][0], prof[k + 1][0], u), lerp(prof[k][1], prof[k + 1][1], u)))
    def skin(i, j):
        z, w = zs[i]; th = math.tau * j / S_ - math.pi; a = th - .55 * math.sin(th); c = math.cos(a); x = w * math.sin(a)
        f = feat(x, z) * max(0, c) if c > 0 else .03 * G(z - .15, .05) * -c - .02 * G(z - .24, .02) * -c      # neck roll at the back
        p = Vector((x + f * math.sin(a), -.93 * w * c - f * c - .05 * G(z - .42, .25) * max(0, c), z))
        dy, dz = jaw(x, z, c)
        return p, p + Vector((0, dy, dz)), skin_col(x, z, c > 0)
    M.grid(R_, S_, skin, 0, True, True)
    # mouth: dark inside, tongue, teeth, then the two lips over the edges
    LO = Vector((0, *jaw(0, .3)))
    def inside(i, j):
        x = lerp(-XM, XM, j / 30) * .97; v = i / 12; m = zm(x); d = LO * (1 - (x / XM) ** 2) ** .35
        p = Vector((x, surf(x, m) - .004, m + .004 - .008 * v)); return p, p + d * v + Vector((0, -.012, 0)), Vector(srgb('#3b0a0c')).lerp(Vector(srgb('#120203')), math.sin(v * math.pi))
    M.grid(13, 31, inside, 1)
    y0 = surf(0, .4); M.ball((0, y0 + .06, .37), (.11, .05, .045), Vector(srgb('#c2504e')), 1, LO * .86 + Vector((0, -.065, .02)), zero=True)
    for sgn, n in ((1, 6), (-1, 6)):
        for k in range(n):
            x = (k - (n - 1) / 2) * .052; m = zm(x); y = surf(x, m)
            M.ball((x, y + .05, m), (.027, .02, .04 if sgn > 0 else .032), Vector(srgb('#f1e7d2')), 1, (Vector((0, -.068, -.035)) if sgn > 0 else LO * (1 - (x / XM) ** 2) ** .35 + Vector((0, -.066, .045))), 12, 8, True)
    def lip(sg, R0, off):
        def fn(i, j):
            x = lerp(-XM - .02, XM + .02, i / 48); q = max(0, 1 - (x / (XM + .02)) ** 2); r = R0 * q ** .55 + .004; m = zm(x) + off * q ** .6
            a = math.tau * j / 14; p = Vector((x, surf(clamp(x, -XM, XM), m) + .006 - r * .95 * math.cos(a), m + r * math.sin(a)))
            d = LO * (max(0, 1 - (x / XM) ** 2) ** .35) if sg < 0 else Vector((0, -.01, .018)) * q
            return p, p + d, LIP.lerp(SKIN, .25 + .5 * (1 - q) ** 2 + (.2 if sg > 0 else 0)).lerp(DARK, .35 * G(math.sin(a) * sg + 1, .5))
        M.grid(49, 14, fn, 0, True, True)
    lip(1, .033, .026); lip(-1, .050, -.040)
    # eyes: ball with iris and pupil, heavy lids that slope in
    for sx in (-1, 1):
        ex, ez, er = sx * .165, .795, .083; ec = Vector((ex, surf(ex, ez) + .048, ez)); look_ = Vector((-sx * .06, -1, -.04)).normalized(); qr = Vector((0, 0, 1)).rotation_difference(look_)
        def ball(i, j):
            t = math.pi * i / 47; a = math.tau * j / 28; p = ec + qr @ (Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))) * er)
            return p, p, Vector(srgb('#060303' if t < .22 else '#5a2f16' if t < .43 else '#1c0c06' if t < .49 else '#efe6dc'))
        M.grid(48, 28, ball, 2, True, True)
        for up in (1, -1):
            def lid(i, j):
                psi = lerp(-1.45, 1.45, j / 24); base = (.22 - .30 * psi * -sx) if up > 0 else -.42
                ph = lerp(base * (math.cos(psi) ** .5), up * 1.9, i / 12); r = er * (1.13 if i else 1.06)
                p = ec + Vector((r * math.sin(psi), -r * math.cos(psi) * math.cos(ph), r * math.cos(psi) * math.sin(ph)))
                c = SKIN.lerp(DARK, .35 if i > 1 else .95); return p, p, c
            M.grid(13, 25, lid, 0, False, up < 0)
        # ears
        e = Vector((sx * .515, .03, .73)); M.ball(e, (.045, .085, .135), SKIN.lerp(RED, .5), 0); M.ball(e + Vector((sx * .03, -.018, .01)), (.025, .05, .09), SKIN.lerp(DARK, .6), 0)
    return M.obj('boss_head', [vcol('boss_skin', .48, .4, .12), vcol('boss_mouth', .7, .15), vcol('boss_eye', .08, .8, 0, .12)])


BW = curve([(.80, .60), (.88, .74), (1.0, .80), (1.2, .83), (1.4, .82), (1.6, .83), (1.75, .81), (1.88, .70), (1.98, .57), (2.06, .49)])
BD = curve([(.80, .48), (.88, .62), (1.0, .70), (1.2, .715), (1.4, .665), (1.6, .58), (1.75, .51), (1.88, .48), (1.98, .46), (2.06, .455)])


def body_y(x, z):
    n = 2.25; return -BD(z) * max(0.0, 1 - abs(x / BW(z)) ** n) ** (1 / n) - .02 * G(abs(x) - .34, .2) * G(z - 1.62, .12) * 3


def cloth(name, hexc, rough=.9):
    m = mat(name, hexc, rough=rough, emit=.03, fog=False); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.5; n.inputs['Detail'].default_value = 1.2; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.5, 1.5, .8)
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs['Vector'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .09; nt.links.new(n.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    return m


def ring(b, m, z, w, d, r, seg=48, tube=8, n=2.25):
    bm = b.bm; i = b.mi(m); vs = []
    for k in range(seg):
        a = math.tau * k / seg; c, s_ = math.cos(a), math.sin(a); c2 = math.copysign(abs(c) ** (2 / n), c); s2 = math.copysign(abs(s_) ** (2 / n), s_)
        vs.append([bm.verts.new((c2 * (w + r * math.cos(math.tau * t / tube)), s2 * (d + r * math.cos(math.tau * t / tube)), z + r * math.sin(math.tau * t / tube))) for t in range(tube)])
    for k in range(seg):
        for t in range(tube): f = bm.faces.new((vs[k][t], vs[(k + 1) % seg][t], vs[(k + 1) % seg][(t + 1) % tube], vs[k][(t + 1) % tube])); f.material_index = i


def finish(b, name, deg=50):
    o = b.obj(name)
    for p in o.data.polygons: p.use_smooth = True
    try: o.data.set_sharp_from_angle(angle=math.radians(deg))
    except Exception: pass
    return o


def frame(p, d, ref=(0, .7, .7)):
    """Matrix at p with local +Z along d and local -Y turned to the palm side."""
    z = Vector(d).normalized(); y = Vector(ref); y = y - z * y.dot(z); y = y.normalized() if y.length > 1e-4 else Vector((0, 1, 0)); x = y.cross(z)
    m = Matrix((x, y, z)).transposed().to_4x4(); m.translation = p; return m


def ik(a, t, l1, l2, pole):
    a, t = Vector(a), Vector(t); v = t - a; d = clamp(v.length, abs(l1 - l2) + .02, l1 + l2 - .004); u = v.normalized(); t = a + u * d
    c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); h = l1 * math.sqrt(max(0, 1 - c * c)); p = Vector(pole); p = (p - u * p.dot(u)).normalized()
    return a + u * (l1 * c) + p * h, t


class Boss:
    NECK = Vector((0, -.03, 1.97)); SH = Vector((.68, .02, 1.66)); HIP = Vector((.34, 0, .92)); A1, A2, L1, L2 = .64, .66, .42, .42
    def __init__(s):
        s.white = cloth('boss_shirt', '#f2f2f5'); blk = cloth('boss_shorts', '#17171d'); ink = mat('boss_ink', '#111114', rough=.8, fog=False)
        skin = mat('boss_skin2', '#c98f66', rough=.5, spec=.35, fog=False); shoe = mat('boss_shoe', '#e9e9ee', rough=.5, fog=False); sole = mat('boss_sole', '#c22b2b', rough=.6, fog=False)
        gold = mat('boss_gold', '#ffb81c', rough=.25, spec=.9, emit=.12, fog=False)
        s.head = make_head()
        # shirt
        b = MB(); bm = b.bm; i = b.mi(s.white); rows = []; n = 2.25
        for r in range(60):
            z = lerp(.80, 2.06, r / 59); row = []
            for k in range(96):
                a = math.tau * k / 96; c, q = math.cos(a), math.sin(a); x = BW(z) * math.copysign(abs(c) ** (2 / n), c); y = BD(z) * math.copysign(abs(q) ** (2 / n), q)
                if q < 0: y -= .06 * G(abs(x) - .34, .2) * G(z - 1.62, .12)
                w = 1 + .012 * math.sin(a * 9 + 2 * math.sin(z * 5)) * (1 - smooth(.85, 1.25, z)); row.append(bm.verts.new((x * w, y * w, z - (.09 * smooth(1.8, 2.05, z) * (1 - q) / 2))))
            rows.append(row)
        for r in range(59):
            for k in range(96): f = bm.faces.new((rows[r][k], rows[r][(k + 1) % 96], rows[r + 1][(k + 1) % 96], rows[r + 1][k])); f.material_index = i
        ring(b, s.white, .81, .60, .48, .035); n0 = len(bm.verts); ring(b, s.white, 2.05, .49, .455, .035)
        for v in list(bm.verts)[n0:]: v.co.z -= .09 * (1 - v.co.y / .455) / 2
        b.add('uv', blk, TR((0, 0, .84), (0, 0, 0), (.66, .53, .24)), u=36, v=18)
        # gold chain with a key on it
        for k in range(47):
            u = k / 23 - 1; x = .43 * u; z = 1.58 + .36 * abs(u) ** 1.7; b.add('uv', gold, TR((x, body_y(x, min(z, 2.0)) - .035 - .03 * smooth(1.9, 2.02, z), z), (0, 0, 0), (.024, .024, .024)), u=8, v=6)
        y = body_y(0, 1.5) - .05
        for k in range(16): a = math.tau * k / 16; b.add('uv', gold, TR((.075 * math.cos(a), y, 1.525 + .075 * math.sin(a)), (0, 0, 0), (.028, .026, .028)), u=8, v=6)
        b.add('cube', gold, TR((0, y - .012, 1.36), (.06, 0, 0), (.04, .04, .22))); b.add('cube', gold, TR((.045, y - .015, 1.275), (0, 0, 0), (.08, .036, .032))); b.add('cube', gold, TR((.04, y - .013, 1.33), (0, 0, 0), (.06, .036, .032)))
        s.body = finish(b, 'boss_body')
        s.txt = s.letters('O ALGO', ink, 1.03, .30)
        # arms: upper arm with sleeve, forearm with fist
        s.ua, s.fa, s.th, s.sh, s.ft = {}, {}, {}, {}, {}
        for sx in (-1, 1):
            b = MB(); b.add('uv', s.white, TR((0, 0, 0), (0, 0, 0), (.265, .265, .27)), u=24, v=16); b.add('cone', s.white, TR((0, 0, .20)), seg=32, r1=.265, r2=.275, d=.42); b.add('uv', skin, TR((0, 0, .45), (0, 0, 0), (.215, .215, .26)), u=24, v=16)
            b.add('cone', skin, TR((0, 0, .50)), seg=28, r1=.21, r2=.175, d=.24); b.add('uv', skin, TR((0, 0, .60), (0, 0, 0), (.178, .178, .178)), u=20, v=14)
            ring(b, s.white, .41, .262, .262, .024, 36, 8, 2)
            s.ua[sx] = finish(b, 'boss_ua')
            b = MB(); b.add('uv', skin, TR((0, 0, .16), (0, 0, 0), (.20, .19, .27)), u=24, v=16); b.add('cone', skin, TR((0, 0, .28)), seg=28, r1=.19, r2=.115, d=.40); H = .60
            b.add('uv', skin, TR((0, 0, H), (0, 0, 0), (.17, .12, .17)), u=20, v=14)
            for k in range(4):
                x = (k - 1.5) * .083; b.add('uv', skin, TR((x, -.06, H + .13), (.5, 0, 0), (.05, .058, .10)), u=12, v=8); b.add('uv', skin, TR((x, -.145, H + .105), (1.5, 0, 0), (.047, .052, .085)), u=12, v=8)
            b.add('uv', skin, TR((-sx * .12, -.12, H - .01), (.5, -sx * .7, 0), (.052, .055, .12)), u=12, v=8)
            s.fa[sx] = finish(b, 'boss_fa')
            b = MB(); b.add('uv', blk, TR((0, 0, .04), (0, 0, 0), (.33, .33, .26)), u=24, v=16); b.add('cone', blk, TR((0, 0, .22)), seg=32, r1=.325, r2=.30, d=.40); b.add('uv', skin, TR((0, 0, .42), (0, 0, 0), (.19, .19, .20)), u=20, v=14)
            s.th[sx] = finish(b, 'boss_th')
            b = MB(); b.add('uv', skin, TR((0, .03, .14), (0, 0, 0), (.175, .19, .24)), u=24, v=16); b.add('cone', skin, TR((0, 0, .26)), seg=24, r1=.17, r2=.12, d=.34); b.add('cone', s.white, TR((0, 0, .36)), seg=24, r1=.135, r2=.135, d=.12); s.sh[sx] = finish(b, 'boss_sh')
            b = MB(); b.add('uv', shoe, TR((0, -.11, 0), (0, 0, 0), (.17, .30, .12)), u=24, v=16); b.add('uv', shoe, TR((0, .02, .06), (0, 0, 0), (.15, .17, .12)), u=20, v=14); b.add('uv', sole, TR((0, -.11, -.055), (0, 0, 0), (.185, .32, .05)), u=24, v=12); s.ft[sx] = finish(b, 'boss_ft')
        s.parts = [s.head, s.body, s.txt] + [d[k] for d in (s.ua, s.fa, s.th, s.sh, s.ft) for k in (-1, 1)]

    def letters(s, body, m, zc, size):
        cu = bpy.data.curves.new('st', 'FONT'); cu.body = body; cu.font = bpy.data.fonts.load(FONTFILE); cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.resolution_u = 4
        o = link(bpy.data.objects.new('st', cu)); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
        bm = bmesh.new(); bm.from_mesh(me)
        for _ in range(4):
            es = [e for e in bm.edges if e.calc_length() > .05]
            if not es: break
            bmesh.ops.subdivide_edges(bm, edges=es, cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces[:])
        for v in bm.verts: x, z = v.co.x, v.co.y + zc; v.co = Vector((x, body_y(x, z) - .016, z))
        bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(m); return link(bpy.data.objects.new('boss_txt', me))

    def pose(s, pos, yaw=0., sc=1., roll=0., pitch=0., sq=1., head=(0, 0, 0), jaw=0., L=(1.02, -.12, .75), R=(-1.02, -.12, .75), fL=(.36, 0, .11), fR=(-.36, 0, .11), pL=(.7, .7, -.5), pR=(-.7, .7, -.5), toe=(0, 0), lift=0.):
        """L/R: fist positions, fL/fR: ankle positions, pL/pR: where the elbows point; all in the boss's own units. lift moves the body on its legs."""
        q = 1 / math.sqrt(sq); M = Matrix.Translation(pos) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Diagonal((sc * q, sc * q, sc * sq, 1))
        B = Matrix.Translation((0, 0, .80 + lift)) @ Matrix.Rotation(roll, 4, 'Y') @ Matrix.Rotation(pitch, 4, 'X') @ Matrix.Translation((0, 0, -.80))
        s.body.matrix_world = s.txt.matrix_world = M @ B
        s.head.matrix_world = M @ B @ Matrix.Translation(s.NECK) @ Euler(head, 'XYZ').to_matrix().to_4x4(); s.head.data.shape_keys.key_blocks['open'].value = clamp(jaw)
        for sx, h, p, f, tp in ((1, L, pL, fL, toe[0]), (-1, R, pR, fR, toe[1])):
            a = B @ Vector((sx * s.SH.x, s.SH.y, s.SH.z)); e, w = ik(a, h, s.A1, s.A2, p); s.ua[sx].matrix_world = M @ frame(a, e - a); s.fa[sx].matrix_world = M @ frame(e, w - e)
            a = B @ Vector((sx * s.HIP.x, s.HIP.y, s.HIP.z)); e, w = ik(a, f, s.L1, s.L2, (sx * .15, -1, 0)); s.th[sx].matrix_world = M @ frame(a, e - a, (0, 1, .01)); s.sh[sx].matrix_world = M @ frame(e, w - e, (0, 1, .01))
            s.ft[sx].matrix_world = M @ Matrix.Translation(w) @ Matrix.Rotation(sx * .18, 4, 'Z') @ Matrix.Rotation(tp, 4, 'X')
        s.M = M


CROSS = dict(L=(.02, -.90, 1.43), R=(-.02, -.98, 1.25), pL=(.8, -1, -.6), pR=(-.8, -1, -.8))      # the arms-folded pose of the meme


if __name__ == '__main__':
    out = sys.argv[sys.argv.index('--') + 1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; setup(sc, .5, 24); sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); n.inputs[0].default_value = (.35, .42, .5, 1); n.inputs[1].default_value = .6
    sun(2.6, (48, 0, -32)); point('rim', 300, (1, .85, .6), (2.5, 2.5, 4), .5); A = Boss(); cam = new_cam(50)
    V = [(dict(**CROSS), -.35, (0, -10.4, 1.7), (0, 0, 1.65)), (dict(jaw=1., L=(1.25, -.35, 2.3), R=(-1.25, -.35, 2.3), head=(-.2, 0, 0)), 0, (0, -10.4, 1.7), (0, 0, 1.65)), (dict(), -.4, (0, -3.9, 2.6), (0, 0, 2.5)), (dict(jaw=1.), 0, (0, -3.9, 2.5), (0, 0, 2.45))]
    os.makedirs(out, exist_ok=True)
    for i, (kw, yaw, c, t) in enumerate(V):
        A.pose((0, 0, 0), yaw, 1., **kw); look(cam, c, t); sc.render.filepath = os.path.join(out, 'b%d.png' % i); bpy.ops.render.render(write_still=True)
