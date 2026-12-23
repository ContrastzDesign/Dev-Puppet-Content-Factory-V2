# The boss arena of episode 03: a fantasy sewer. A stone causeway between two channels of glowing slime, brick vault,
# a giant barred outfall at the far end, side pipes, glowing mushrooms, crystals, vines and heaps of gold keys.
# Built in code: S = sewer(); every frame S.mood(k, t) (k 0 calm teal, 1 boss fight). Floor at z=0, |x| < 2.6, y from -24 to 4.6.
from lib import *
import lib

R, WX, ZS, Y0, Y1, PX, PY = 4.6, 4.6, 2.6, -24.0, 9.0, 2.6, 4.6      # vault radius, wall x, spring line, tunnel ends, causeway half width and end
FG = ('#0a3b3f', 9.0, 34.0, .82)


def node(nt, t, **kw):
    n = nt.nodes.new(t)
    for k, v in kw.items(): n.inputs[k.replace('_', ' ')].default_value = v
    return n


def fogwrap(m, bsdf):
    nt = m.node_tree; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    cd = nt.nodes.new('ShaderNodeCameraData'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value, mr.inputs['To Max'].default_value = FG[1:]
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*srgb(FG[0]), 1); mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(cd.outputs['View Distance'], mr.inputs['Value']); nt.links.new(mr.outputs[0], mx.inputs[0]); nt.links.new(bsdf.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])


def stone(name, c1, c2, mortar, bw, bh, moss=.5, rough=.75, off=.5):
    """Brick or slab stone in metres (UB's UVs x 4), with moss creeping over it."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L = nt.links.new; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    uv = nt.nodes.new('ShaderNodeUVMap'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (4, 4, 4); L(uv.outputs[0], mp.inputs[0])
    br = nt.nodes.new('ShaderNodeTexBrick'); br.offset = off; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = bw; br.inputs['Row Height'].default_value = bh; br.inputs['Mortar Size'].default_value = .022; br.inputs['Mortar Smooth'].default_value = .3
    for i, c in (('Color1', c1), ('Color2', c2), ('Mortar', mortar)): br.inputs[i].default_value = (*srgb(c), 1)
    L(mp.outputs[0], br.inputs['Vector'])
    ge = nt.nodes.new('ShaderNodeNewGeometry'); n1 = node(nt, 'ShaderNodeTexNoise', Scale=.55, Detail=5.0); n2 = node(nt, 'ShaderNodeTexNoise', Scale=5.0, Detail=3.0); L(ge.outputs['Position'], n1.inputs['Vector']); L(ge.outputs['Position'], n2.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .62 - .22 * moss; rp.color_ramp.elements[1].position = .72 - .16 * moss; L(n1.outputs[0], rp.inputs[0])
    vr = nt.nodes.new('ShaderNodeMix'); vr.data_type = 'RGBA'; vr.blend_type = 'MULTIPLY'; vr.inputs[0].default_value = .6; L(br.outputs['Color'], vr.inputs[6]); L(n2.outputs[0], vr.inputs[7])
    mm = nt.nodes.new('ShaderNodeMix'); mm.data_type = 'RGBA'; mm.inputs[7].default_value = (*srgb('#3f7a2c'), 1); fa = nt.nodes.new('ShaderNodeMath'); fa.operation = 'MULTIPLY'; L(rp.outputs[0], fa.inputs[0]); fa.inputs[1].default_value = .8 * min(1, moss * 1.6); L(fa.outputs[0], mm.inputs[0]); L(vr.outputs[2], mm.inputs[6]); L(mm.outputs[2], b.inputs['Base Color'])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L(br.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = -1.0; sc = nt.nodes.new('ShaderNodeMath'); sc.operation = 'MULTIPLY'; L(n2.outputs[0], sc.inputs[0]); sc.inputs[1].default_value = .7; L(sc.outputs[0], ad.inputs[2])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .7; bp.inputs['Distance'].default_value = .05; L(ad.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .45; fogwrap(m, b); return m


def slime(name, dark, hot, strength, scale=(1, 1, 1), flow=(0, 1, 0), fog=True):
    """Glowing liquid: marbled veins that move with time. Returns (material, set_time)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L = nt.links.new; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale; L(tc.outputs['Object'], mp.inputs[0])
    n = node(nt, 'ShaderNodeTexNoise', Scale=1.3, Detail=3.0, Distortion=1.4); L(mp.outputs[0], n.inputs['Vector']); r = nt.nodes.new('ShaderNodeValToRGB'); L(n.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].position = .38; e[0].color = (*srgb(dark), 1); e[1].position = .70; e[1].color = (*srgb(hot), 1); x = e.new(.55); x.color = (*(Vector(srgb(dark)) * .4 + Vector(srgb(hot)) * .3), 1)
    L(r.outputs[0], b.inputs['Base Color']); L(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = strength; b.inputs['Roughness'].default_value = .08; b.inputs['Specular IOR Level'].default_value = .7
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .12; L(n.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    if fog: fogwrap(m, b)
    def st(t): mp.inputs['Location'].default_value = tuple(f * t for f in flow)
    return m, st


def ring3(mb, m, mx, Rr, r, seg=40, tube=10):
    bm = mb.bm; i = mb.mi(m); vs = [[bm.verts.new(mx @ Vector(((Rr + r * math.cos(b)) * math.cos(a), (Rr + r * math.cos(b)) * math.sin(a), r * math.sin(b)))) for b in (math.tau * q / tube for q in range(tube))] for a in (math.tau * p / seg for p in range(seg))]
    for a in range(seg):
        for b in range(tube): f = bm.faces.new((vs[a][b], vs[(a + 1) % seg][b], vs[(a + 1) % seg][(b + 1) % tube], vs[a][(b + 1) % tube])); f.material_index = i; f.smooth = True


class sewer:
    def __init__(s, seed=3):
        rnd = random.Random(seed); s.lights = []; s.times = []; s.flies = []
        w = bpy.data.worlds.new('sewer'); bpy.context.scene.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*srgb('#2b6a78'), 1); bg.inputs[1].default_value = .22; s.bg = bg
        brick = stone('S_Brick', '#5b6b6e', '#3f5157', '#141d20', .62, .27, .5); slab = stone('S_Slab', '#7d8a86', '#66746f', '#1c2624', 1.3, .87, .35, .55); trim = stone('S_Trim', '#8b9a94', '#76857f', '#222b2a', 9, .62, .45); s.slab = slab
        iron = mat('S_Iron', '#3b4146', rough=.45, spec=.7, fog=False); rust = mat('S_Rust', '#7a4a2c', rough=.7, fog=False); gold = mat('S_Gold', '#ffb81c', rough=.28, spec=.9, emit=.18, fog=False)
        water, st = slime('S_Water', '#046b3c', '#7dff8a', 1.5, (.55, .28, 1), (0, .55, .25)); s.times.append(st); fall, st = slime('S_Fall', '#0f7a4c', '#c8ffd0', 1.7, (2.6, 2.6, .35), (0, 0, 2.6)); s.times.append(st)
        # ---- shell: walls, vault, floor
        u = UB(); T = u.T
        u.wall(brick, (-WX, Y0), (-WX, Y1), -1, ZS); u.wall(brick, (WX, Y1), (WX, Y0), -1, ZS); N = 28
        for k in range(N):
            a, b = math.pi * k / N, math.pi * (k + 1) / N; p = (R * math.cos(a), ZS + R * math.sin(a)); q = (R * math.cos(b), ZS + R * math.sin(b)); v0, v1 = (ZS + R * a) * T, (ZS + R * b) * T
            u.poly(brick, [(p[0], Y1, p[1]), (p[0], Y0, p[1]), (q[0], Y0, q[1]), (q[0], Y1, q[1])], [(Y1 * T, v0), (Y0 * T, v0), (Y0 * T, v1), (Y1 * T, v1)])
        u.flat(slab, [(-PX, Y0), (PX, Y0), (PX, PY), (-PX, PY)], 0); u.wall(brick, (PX, Y0), (PX, PY), -1, 0); u.wall(brick, (-PX, PY), (-PX, Y0), -1, 0); u.wall(brick, (PX, PY), (-PX, PY), -1, 0)
        # kerb stones along the causeway, some missing
        y = Y0
        while y < PY - .5:
            for sx in (-1, 1):
                if rnd.random() < .86: u.box(trim, trim, (sx * (PX - .17), y + .55), (0, 1), .52, .19, 0, .16 + rnd.random() * .05)
            y += 1.12
        # end wall with the round outfall cut out
        C = (0, 3.7); RO = 2.35; M_ = 48
        for k in range(M_):
            a, b = math.tau * k / M_, math.tau * (k + 1) / M_
            def edge(an):
                d = Vector((math.cos(an), math.sin(an))); return Vector(C) + d * 9
            p0, p1 = Vector(C) + Vector((math.cos(a), math.sin(a))) * RO, Vector(C) + Vector((math.cos(b), math.sin(b))) * RO; q0, q1 = edge(a), edge(b)
            u.poly(brick, [(q[0], Y1, q[1]) for q in (p0, q0, q1, p1)], [(q[0] * T, q[1] * T) for q in (p0, q0, q1, p1)])
            u.poly(brick, [(p0[0], Y1, p0[1]), (p1[0], Y1, p1[1]), (p1[0], Y1 + 6, p1[1]), (p0[0], Y1 + 6, p0[1])], [(0, a * RO * T), (0, b * RO * T), (6 * T, b * RO * T), (6 * T, a * RO * T)])
        # rib arches
        for yr in (-20, -14.5, -9, -3.5, 2.0, 7.2):
            for sx in (-1, 1): u.box(trim, trim, (sx * (WX - .28), yr), (0, 1), .48, .30, -1, ZS + .05); u.box(trim, trim, (sx * (WX - .34), yr), (0, 1), .58, .40, ZS - .22, ZS + .05, True, True)
            for k in range(N):
                a, b = math.pi * k / N, math.pi * (k + 1) / N; r = R - .52; g = lambda an, rr, yy: (rr * math.cos(an), yy, ZS + rr * math.sin(an))
                u.poly(trim, [g(a, r, yr + .42), g(a, r, yr - .42), g(b, r, yr - .42), g(b, r, yr + .42)], [(.84 * T, a * r * T), (0, a * r * T), (0, b * r * T), (.84 * T, b * r * T)])
                for sg in (-1, 1): u.poly(trim, [g(a, r, yr + sg * .42), g(a, R, yr + sg * .42), g(b, R, yr + sg * .42), g(b, r, yr + sg * .42)], [(0, a * r * T), (.5 * T, a * r * T), (.5 * T, b * r * T), (0, b * r * T)])
        u.obj('S_Shell')
        b = MB(); b.add('cube', water, TR((0, (Y0 + Y1) / 2, -.80), (0, 0, 0), (2 * WX, Y1 - Y0, 1.1))); b.obj('S_WaterO')
        # ---- outfall: rim, bars, glow, the big slimefall
        b = MB(); mx = TR((0, Y1 - .1, C[1]), (math.pi / 2, 0, 0)); ring3(b, trim_ := mat('S_Rim', '#6d7b77', rough=.7), mx, RO + .16, .30, 56, 12); ring3(b, iron, mx, RO - .1, .10, 56, 8)
        for x in (-1.5, -.9, -.3, .3, .9, 1.5):
            h = math.sqrt(RO * RO - x * x); zc = C[1]
            if abs(x) < .5: b.add('cone', iron, TR((x, Y1, zc + h * .66)), seg=10, r1=.075, r2=.075, d=h * .7)      # two bars are broken off
            else: b.add('cone', iron, TR((x, Y1, zc)), seg=10, r1=.075, r2=.075, d=2 * h)
        b.add('cone', iron, TR((0, Y1, zc + 1.0), (0, math.pi / 2, 0)), seg=10, r1=.07, r2=.07, d=4.2); b.obj('S_Outfall')
        g = quad('S_Glow', emis('#6dffb0', 1.5, name='S_glow')); g.matrix_world = TR((0, Y1 + 5.8, C[1]), (math.pi / 2, 0, 0), (6, 6, 1))
        def sheet(name, m, path, half, n=8):
            bm = bmesh.new(); vs = [[bm.verts.new((p[0] + d[0] * lerp(-1, 1, j / n) * h, p[1] + d[1] * lerp(-1, 1, j / n) * h, p[2] - .10 * (abs(lerp(-1, 1, j / n)) ** 2))) for j in range(n + 1)] for p, d, h in path]
            for i in range(len(vs) - 1):
                for j in range(n): f = bm.faces.new((vs[i][j], vs[i][j + 1], vs[i + 1][j + 1], vs[i + 1][j])); f.smooth = True
            me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); o = link(bpy.data.objects.new(name, me)); o.visible_shadow = False; return o
        zb = C[1] - RO + .28
        sheet('S_Fall0', fall, [((0, Y1 + 2, zb), (1, 0), 1.0), ((0, Y1, zb), (1, 0), 1.05)] + [((0, Y1 - .25 - .75 * math.sin(q * math.pi / 2), zb - (zb + .5) * q ** 2.0), (1, 0), 1.05 + .25 * q) for q in (k / 10 for k in range(1, 11))], 1)
        foam = emis('#d9ffe2', 1.4, .75, 'S_foam'); s.foam = []
        def froth(c, r, n):
            for k in range(n):
                bb = MB(); bb.add('ico', foam, Matrix.Identity(4), sub=2); o = bb.obj('S_froth', True, False); s.foam.append((o, Vector(c) + Vector((rnd.uniform(-r, r), rnd.uniform(-.25, .25), 0)), rnd.uniform(.10, .26), rnd.uniform(0, 6)))
        froth((0, Y1 - 1.0, -.40), 1.35, 16)
        # ---- side pipes, alternating
        b = MB()
        for sx, yp in ((-1, -16.5), (1, -11.7), (-1, -6.2), (1, -1.0), (-1, 4.6), (1, 5.0)):
            zp = 2.0; mx = TR((sx * (WX - .35), yp, zp), (0, sx * math.pi / 2, 0)); b.add('tube', rust, mx, seg=28, r1=.52, r2=.52, d=.9); ring3(b, rust, TR((sx * (WX - .80), yp, zp), (0, math.pi / 2, 0)), .54, .09, 32, 8); ring3(b, rust, TR((sx * (WX - .12), yp, zp), (0, math.pi / 2, 0)), .60, .12, 32, 8)
            b.add('disc', mat('S_dark', '#04100d', rough=1, fog=False), TR((sx * (WX - .5), yp, zp), (0, math.pi / 2, 0)), r=.5, seg=24)
            sheet('S_FallS', fall, [((sx * (WX - .5), yp, zp - .32), (0, 1), .34), ((sx * (WX - .84), yp, zp - .34), (0, 1), .36)] + [((sx * (WX - .88 - .32 * math.sin(q * math.pi / 2)), yp, zp - .34 - (zp + .06) * q ** 1.9), (0, 1), .36 + .10 * q) for q in (k / 8 for k in range(1, 9))], 1)
            froth((sx * (WX - 1.2), yp, -.40), .35, 6)
        b.obj('S_Pipes')
        # ---- glowing mushrooms, crystals
        caps = [mat('S_CapP', '#8f1fe0', emit=.75, rough=.4, fog=False), mat('S_CapC', '#0fa6d8', emit=.7, rough=.4, fog=False), mat('S_CapM', '#e01f78', emit=.7, rough=.4, fog=False)]; stem = mat('S_Stem', '#cdbf9f', emit=.12, rough=.7, fog=False); dot = emis('#ffffff', 1.6, name='S_dot')
        b = MB()
        def shroom(p, h, r, m, lean=(0, 0)):
            q = Matrix.Translation(p) @ Euler((lean[0], lean[1], 0)).to_matrix().to_4x4(); b.add('cone', stem, q @ TR((0, 0, h / 2)), seg=12, r1=r * .26, r2=r * .17, d=h); bm = b.bm; i = b.mi(m); rows = []
            for a in range(8):
                ph = a / 7 * math.pi / 2; rows.append([bm.verts.new(q @ Vector((r * math.cos(ph) * math.cos(math.tau * c / 20), r * math.cos(ph) * math.sin(math.tau * c / 20), h - r * .12 + r * .78 * math.sin(ph)))) for c in range(20)])
            for a in range(7):
                for c in range(20): f = bm.faces.new((rows[a][c], rows[a][(c + 1) % 20], rows[a + 1][(c + 1) % 20], rows[a + 1][c])); f.material_index = i
            b.add('disc', stem, q @ TR((0, 0, h - r * .12)), r=r, seg=20)
            for k in range(5): an = k * 2.4 + h * 9; ph = .45 + .17 * k; b.add('uv', dot, q @ TR((r * math.cos(ph) * math.cos(an), r * math.cos(ph) * math.sin(an), h - r * .12 + r * .78 * math.sin(ph)), (0, 0, 0), (r * .13, r * .13, r * .09)), u=8, v=6)
        def cluster(x, y, z, k, big, sx):
            for q in range(5): shroom((x + sx * rnd.uniform(-.1, .28), y + rnd.uniform(-.5, .5), z), big * rnd.uniform(.3, 1), big * rnd.uniform(.16, .40), caps[k if q < 4 else (k + 1) % 3], (rnd.uniform(-.2, .2), -sx * rnd.uniform(0, .3)))
            s.lights.append((point('S_mush', 1, tuple(srgb(('#c04bff', '#35e0ff', '#ff4fa8')[k])), (x - sx * .2, y - .2, z + big * .9), .4), 60 * big, 'mush'))
        for x, y, k, bg_ in ((-2.25, -5.9, 0, .8), (2.3, -4.6, 1, .75), (-2.35, -1.6, 1, 1.0), (2.35, .9, 0, 1.35), (-2.3, 3.2, 2, 1.6), (2.3, 3.9, 1, 1.0), (-2.3, -10.5, 2, .9), (2.3, -12.6, 0, 1.0), (2.3, -8.3, 2, .7), (-2.3, -15, 1, 1.0)): cluster(x, y, .1, k, bg_, 1 if x > 0 else -1)
        o = b.obj('S_Mush'); 
        for p in o.data.polygons: p.use_smooth = True
        cry = [mat('S_CryC', '#12a9d6', emit=.8, rough=.12, spec=.9, fog=False), mat('S_CryV', '#5a24e0', emit=.8, rough=.12, spec=.9, fog=False)]; b = MB()
        for cx, cy, sx, k in ((-4.3, 1.6, -1, 0), (4.3, -5.6, 1, 1), (4.35, 6.4, 1, 0), (-4.35, 6.6, -1, 1), (-4.35, -9.8, -1, 1)):
            for q in range(6): h = rnd.uniform(.6, 1.9); r = h * .14; mx = Matrix.Translation((cx + rnd.uniform(-.2, .2), cy + rnd.uniform(-.6, .6), -.5)) @ Euler((rnd.uniform(-.45, .45), -sx * rnd.uniform(0, .5), rnd.random())).to_matrix().to_4x4(); b.add('cone', cry[k], mx @ TR((0, 0, h * .4)), seg=6, r1=r, r2=r, d=h * .8); b.add('cone', cry[k], mx @ TR((0, 0, h * .9)), seg=6, r1=r, r2=0, d=h * .2)
        b.obj('S_Cry')
        # ---- vines from the ribs, heaps of keys by the kerb
        vine = mat('S_Vine', '#2f6b2a', rough=.8); leaf = mat('S_Leaf', '#58a83a', rough=.7, emit=.05); b = MB(); i_ = b.mi(leaf)
        for yr in (-14.5, -9, -3.5, 2.0, 7.2):
            for q in range(9):
                an = rnd.uniform(.35, math.pi - .35); p = Vector(((R - .55) * math.cos(an), yr + rnd.uniform(-.4, .4), ZS + (R - .55) * math.sin(an))); ln = rnd.uniform(.5, 1.9); b.add('cone', vine, TR((p.x, p.y, p.z - ln / 2)), seg=5, r1=.018, r2=.018, d=ln)
                for z in range(int(ln / .13)):
                    c = p - Vector((0, 0, z * .13)); a = rnd.uniform(0, 6.28); d = Vector((math.cos(a), math.sin(a), -.7)) * rnd.uniform(.09, .17); e = Vector((-math.sin(a), math.cos(a), 0)) * .05; f = b.bm.faces.new([b.bm.verts.new(v) for v in (c, c + d * .5 + e, c + d, c + d * .5 - e)]); f.material_index = i_
        b.obj('S_Vines')
        b = MB()
        for cx, cy, n, r in ((-2.0, 2.6, 34, .55), (2.05, 2.5, 26, .5), (2.1, -2.9, 9, .3), (-2.05, -3.9, 10, .3)):
            for q in range(n):
                a = rnd.uniform(0, 6.28); d = r * math.sqrt(rnd.random()); z = max(.03, (.42 * r / .5) * (1 - d / r) * rnd.uniform(.5, 1)); mx = Matrix.Translation((cx + d * math.cos(a), cy + d * math.sin(a), z)) @ Euler((rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), rnd.uniform(0, 6.28))).to_matrix().to_4x4()
                ring3(b, gold, mx @ TR((0, .13, 0)), .055, .018, 14, 6); b.add('cube', gold, mx @ TR((0, -.02, 0), (0, 0, 0), (.028, .22, .028))); b.add('cube', gold, mx @ TR((.035, -.10, 0), (0, 0, 0), (.06, .03, .025)))
        b.obj('S_Keys')
        # ---- light shafts from the street grates, fireflies
        shaft = emis('#a9fff0', .4, .022, 'S_shaft')
        for x, y in ((-.9, -6.5), (1.1, 1.6), (-.3, -12)): b = MB(); b.add('tube', shaft, TR((x, y, 3.4), (.10, .12, 0)), seg=24, r1=1.0, r2=.42, d=7.4); b.obj('S_Shaft', True, False)
        fl = emis('#d6ff8a', 5.0, name='S_fly')
        for k in range(46): b = MB(); b.add('ico', fl, Matrix.Identity(4), sub=1); o = b.obj('S_fly', True, False); s.flies.append((o, Vector((rnd.uniform(-3.8, 3.8), rnd.uniform(-9, 8), rnd.uniform(.3, 5.2))), rnd.uniform(.010, .020), rnd.uniform(0, 6)))
        # ---- lights
        P = lambda n, e, c, p, r=.5, k='slime', sh=False: s.lights.append((point(n, 1, srgb(c), p, r, sh), e, k))
        P('S_out', 900, '#6dffb0', (0, Y1 - .8, 3.6), 1.2)
        for y in (-14, -8, -2, 4): 
            for sx in (-1, 1): P('S_chan', 70, '#4dffa0', (sx * 3.6, y, .3), .5)
        for y in (-12, -5.5, 1): P('S_top', 210, '#9fe8ff', (.2, y, 5.8), 1.2, 'top')
    def mood(s, k, t):
        """k 0: calm and bright. 1: the boss fight, darker with the slime glowing harder."""
        for i, (o, e, kind) in enumerate(s.lights): o.data.energy = e * {'slime': lerp(1, 1.35, k) * (1 + .10 * math.sin(t * 5 + i)), 'mush': 1 + .12 * math.sin(t * 3 + i * 2), 'top': lerp(1, .55, k)}[kind]
        s.bg.inputs[1].default_value = lerp(.30, .18, k)
        for f in s.times: f(t)
        for o, p, r, ph in s.foam: u = (t * 1.7 + ph) % 1.0; place(o, p + Vector((0, -.3 * u, .10 * math.sin(u * math.pi))), 0, 0, 0, r * (.6 + .6 * math.sin(u * math.pi)))
        for o, p, r, ph in s.flies: place(o, p + Vector((.3 * math.sin(t * 1.1 + ph), .3 * math.cos(t * .9 + ph * 2), .2 * math.sin(t * 1.7 + ph * 3))), 0, 0, 0, r * (.55 + .45 * math.sin(t * 6 + ph * 5)))


if __name__ == '__main__':
    out = sys.argv[sys.argv.index('--') + 1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; setup(sc, .5, 16); lib.FOG = FG
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
    import boss; S = sewer(); S.mood(.7, 1.0); A = boss.Boss(); A.pose((0, .7, 0), 0, 1.55, **boss.CROSS); point('k', 420, (1, .93, .8), (1.6, -3.2, 4.2), .9); point('rm', 700, (.4, 1, .7), (0, 3.4, 5), .5)
    cam = new_cam(22)
    for i, (c, t) in enumerate((((.75, -7.2, 1.75), (.1, .6, 1.95)), ((.3, -14, 2.0), (0, 0, 2.0)), ((.55, -5.7, 1.35), (0, .6, 2.75)))): look(cam, c, t); sc.render.filepath = os.path.join(out, 's%d.png' % i); bpy.ops.render.render(write_still=True)
