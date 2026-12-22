# Effects kit for the Exploding Duck shots: soft lit smoke, additive glows, sparks, shock rings,
# debris, floor cracks. Everything is a pure function of time, so sub-frame motion blur works.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Quaternion, noise
from lib import *

HIDE = Matrix.Translation((0, 0, -400)) @ Matrix.Diagonal((1e-4, 1e-4, 1e-4, 1))
_M = {}


def _attr(me, vals):
    ca = me.color_attributes.new('a', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(vals): ca.data[i].color = (v, v, v, 1.0)


def m_add():
    """Additive glow. colour = object colour, strength = pass_index/100 x object alpha x vertex 'a'."""
    if 'add' in _M: return _M['add']
    m = bpy.data.materials.new('fx_add'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); ad = nt.nodes.new('ShaderNodeAddShader')
    oi = nt.nodes.new('ShaderNodeObjectInfo'); at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'a'
    def mul(a, b):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = 'MULTIPLY'
        for k, x in enumerate((a, b)):
            if isinstance(x, (int, float)): n.inputs[k].default_value = x
            else: nt.links.new(x, n.inputs[k])
        return n.outputs[0]
    s = mul(mul(mul(oi.outputs['Object Index'], 0.01), oi.outputs['Alpha']), at.outputs['Fac'])
    nt.links.new(oi.outputs['Color'], em.inputs[0]); nt.links.new(s, em.inputs[1])
    nt.links.new(tr.outputs[0], ad.inputs[0]); nt.links.new(em.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], out.inputs[0])
    m.surface_render_method = 'BLENDED'
    _M['add'] = m
    return m


def m_puff():
    """Soft smoke/fire blob: fades to nothing at its silhouette, broken up by noise, lit by the scene.
    colour = object colour, glow = pass_index/100, opacity = object alpha."""
    if 'puff' in _M: return _M['puff']
    m = bpy.data.materials.new('fx_puff'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    out = N('ShaderNodeOutputMaterial'); oi = N('ShaderNodeObjectInfo'); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = 0.5
    def math_(op, a, b=None):
        n = N('ShaderNodeMath'); n.operation = op
        for k, x in enumerate((a, b)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[k].default_value = x
            else: L(x, n.inputs[k])
        return n.outputs[0]
    edge = math_('POWER', math_('SUBTRACT', 1.0, lw.outputs['Facing']), 1.7)
    tc = N('ShaderNodeTexCoord'); cb = N('ShaderNodeCombineXYZ')
    L(math_('MULTIPLY', oi.outputs['Random'], 19.0), cb.inputs[0]); L(math_('MULTIPLY', oi.outputs['Random'], 7.0), cb.inputs[1])
    va = N('ShaderNodeVectorMath'); va.operation = 'ADD'; L(tc.outputs['Object'], va.inputs[0]); L(cb.outputs[0], va.inputs[1])
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 4.0; nz.inputs['Roughness'].default_value = 0.6
    L(va.outputs[0], nz.inputs['Vector'])
    mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.34; mr.inputs['From Max'].default_value = 0.68
    mr.inputs['To Min'].default_value = 0.1; mr.inputs['To Max'].default_value = 1.0; L(nz.outputs[0], mr.inputs['Value'])
    alpha = math_('MULTIPLY', math_('MULTIPLY', edge, mr.outputs[0]), oi.outputs['Alpha'])
    df = N('ShaderNodeBsdfDiffuse'); em = N('ShaderNodeEmission'); ad = N('ShaderNodeAddShader'); tr = N('ShaderNodeBsdfTransparent'); mx = N('ShaderNodeMixShader')
    # the noise also darkens the colour a little, so the blob has body
    cm = N('ShaderNodeMix'); cm.data_type = 'RGBA'; cm.blend_type = 'MULTIPLY'; cm.inputs[0].default_value = 0.55
    L(oi.outputs['Color'], cm.inputs[6]); L(mr.outputs[0], cm.inputs[7])
    L(cm.outputs[2], df.inputs[0]); L(oi.outputs['Color'], em.inputs[0]); L(math_('MULTIPLY', oi.outputs['Object Index'], 0.01), em.inputs[1])
    L(df.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1])
    L(alpha, mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(ad.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
    m.surface_render_method = 'BLENDED'; m.use_backface_culling = True
    try: m.use_transparency_overlap = False
    except Exception: pass
    _M['puff'] = m
    return m


_ME = {}
def me_puff():
    if 'puff' in _ME: return _ME['puff']
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
    for v in bm.verts:
        v.co *= 1.0 + 0.16 * noise.noise(v.co * 1.7)
    me = bpy.data.meshes.new('fx_puff'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m_puff()); _ME['puff'] = me
    return me


def me_spark():
    if 'spark' in _ME: return _ME['spark']
    v = [(0, 0, 0), (0.5, 0, 0.72), (0, 0.5, 0.72), (-0.5, 0, 0.72), (0, -0.5, 0.72), (0, 0, 1.0)]
    f = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)]
    me = bpy.data.meshes.new('fx_spark'); me.from_pydata(v, [], f); _attr(me, [0.0, 1, 1, 1, 1, 1])
    me.materials.append(m_add()); _ME['spark'] = me
    return me


def me_ring(inner=0.62, mid=0.9, seg=64):
    key = ('ring', inner, mid)
    if key in _ME: return _ME[key]
    v = []; a = []; f = []
    for k in range(seg):
        an = k * math.tau / seg
        for r, al in ((inner, 0.0), (mid, 1.0), (1.0, 0.0)):
            v.append((r * math.cos(an), r * math.sin(an), 0)); a.append(al)
    for k in range(seg):
        i = 3 * k; j = 3 * ((k + 1) % seg)
        f += [(i, j, j + 1, i + 1), (i + 1, j + 1, j + 2, i + 2)]
    me = bpy.data.meshes.new('fx_ring'); me.from_pydata(v, [], f); _attr(me, a)
    me.materials.append(m_add()); _ME[key] = me
    return me


def me_disc(seg=40):
    """Round glow with a soft edge (billboard it)."""
    if 'disc' in _ME: return _ME['disc']
    v = [(0, 0, 0)]; a = [1.0]; f = []
    for k in range(seg):
        an = k * math.tau / seg
        v.append((0.45 * math.cos(an), 0.45 * math.sin(an), 0)); a.append(0.32)
        v.append((math.cos(an), math.sin(an), 0)); a.append(0.0)
    for k in range(seg):
        i = 1 + 2 * k; j = 1 + 2 * ((k + 1) % seg)
        f += [(0, i, j), (i, i + 1, j + 1, j)]
    me = bpy.data.meshes.new('fx_disc'); me.from_pydata(v, [], f); _attr(me, a)
    me.materials.append(m_add()); _ME['disc'] = me
    return me


def me_star(n=8, short=0.16, seed=1):
    key = ('star', n, seed)
    if key in _ME: return _ME[key]
    rnd = random.Random(seed)
    v = [(0, 0, 0)]; a = [1.0]; f = []
    for k in range(2 * n):
        an = k * math.tau / (2 * n)
        r = (rnd.uniform(0.6, 1.0) if k % 4 == 0 else rnd.uniform(0.35, 0.6)) if k % 2 == 0 else short
        v.append((r * math.cos(an), r * math.sin(an), 0)); a.append(0.0 if k % 2 == 0 else 0.85)
    for k in range(2 * n):
        f.append((0, 1 + k, 1 + (k + 1) % (2 * n)))
    me = bpy.data.meshes.new('fx_star'); me.from_pydata(v, [], f); _attr(me, a)
    me.materials.append(m_add()); _ME[key] = me
    return me


def me_rock(seed, mt):
    rnd = random.Random(seed)
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    sx, sy, sz = rnd.uniform(0.7, 1.3), rnd.uniform(0.6, 1.1), rnd.uniform(0.35, 0.8)
    for v in bm.verts:
        v.co *= rnd.uniform(0.72, 1.18); v.co.x *= sx; v.co.y *= sy; v.co.z *= sz
    me = bpy.data.meshes.new('fx_rock'); bm.to_mesh(me); bm.free(); me.materials.append(mt)
    return me


def obj(me, name='fx', shadow=False):
    o = link(bpy.data.objects.new(name, me)); o.visible_shadow = shadow; o.matrix_world = HIDE
    return o


def col(o, rgb, alpha=1.0, glow=1.0):
    o.color = (rgb[0], rgb[1], rgb[2], clamp(alpha)); o.pass_index = max(0, int(glow * 100))


def cam_rot(cam): return cam.matrix_world.to_3x3().normalized().to_4x4()


def hemi(rnd, up=0.15, spread=1.0):
    """Random direction in the upper hemisphere; up = minimum z, spread < 1 squeezes it towards +Z."""
    while True:
        d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), abs(rnd.gauss(0, 1)))).normalized()
        d.x *= spread; d.y *= spread; d.normalize()
        if d.z >= up: return d


def flat_dir(rnd, lift=0.0):
    a = rnd.uniform(0, math.tau); return Vector((math.cos(a), math.sin(a), lift)).normalized()


class FX:
    def __init__(s, cam): s.cam = cam; s.fn = []
    def update(s, t):
        for f in s.fn: f(t)

    # -- soft blobs ---------------------------------------------------------------------------
    def puffs(s, t0, n, origin, dirfn, speed, drag=5.0, rise=1.0, size=(0.4, 1.6), life=(0.6, 1.0),
              c0=(1, .9, .6), c1=(.08, .07, .08), glow=(8.0, 0.0), alpha=0.9, seed=1, cmid=None, spread0=0.2,
              glow_t=0.3, grow=3.0, fade_in=0.06, swirl=0.5):
        rnd = random.Random(seed); O = Vector(origin); me = me_puff(); P = []
        for k in range(n):
            d = dirfn(rnd)
            P.append(dict(o=obj(me, 'puff'), d=d, sp=rnd.uniform(*speed), life=rnd.uniform(*life), sf=rnd.uniform(0.75, 1.25),
                          o0=O + d * rnd.uniform(0, spread0), ph=rnd.uniform(0, 6.28), rot=rnd.uniform(-2, 2), dly=rnd.uniform(0, 0.03)))
        def f(t):
            for p in P:
                a = t - t0 - p['dly']
                if a < 0 or a > p['life']: p['o'].matrix_world = HIDE; continue
                u = a / p['life']
                pos = p['o0'] + p['d'] * (p['sp'] / drag) * (1 - math.exp(-drag * a)) + Vector((swirl * 0.25 * math.sin(a * 3 + p['ph']) * u, swirl * 0.25 * math.cos(a * 2.3 + p['ph']) * u, rise * a * (0.6 + 0.8 * u)))
                sz = lerp(size[0], size[1], 1 - math.exp(-grow * u)) * p['sf']
                p['o'].matrix_world = Matrix.Translation(pos) @ Matrix.Rotation(p['ph'] + p['rot'] * a, 4, 'Z') @ Matrix.Rotation(p['ph'] * 2, 4, 'X') @ Matrix.Diagonal((sz, sz, sz * 0.92, 1))
                g = smooth(0, glow_t, u)
                if cmid: c = vlerp(c0, cmid, smooth(0, glow_t * 0.6, u)).lerp(Vector(c1), smooth(glow_t * 0.5, glow_t * 1.8, u))
                else: c = vlerp(c0, c1, g)
                col(p['o'], c, alpha * smooth(0, fade_in, u) * (1 - smooth(0.4, 1.0, u)), lerp(glow[0], glow[1], smooth(0, glow_t * 1.3, u)))
        s.fn.append(f); return P

    # -- streaking sparks ---------------------------------------------------------------------
    def sparks(s, t0, n, origin, dirfn, speed, g=11.0, drag=1.4, life=(0.4, 0.9), c=(1, .55, .12), glow=30.0, width=0.03,
               stretch=0.03, seed=2, floor=None, spread0=0.15):
        rnd = random.Random(seed); O = Vector(origin); me = me_spark(); P = []
        for k in range(n):
            d = dirfn(rnd)
            P.append(dict(o=obj(me, 'spark'), v=d * rnd.uniform(*speed), life=rnd.uniform(*life), o0=O + d * rnd.uniform(0, spread0), w=width * rnd.uniform(0.6, 1.4)))
        def f(t):
            for p in P:
                a = t - t0
                if a < 0 or a > p['life']: p['o'].matrix_world = HIDE; continue
                e = math.exp(-drag * a)
                pos = p['o0'] + p['v'] * ((1 - e) / drag) + Vector((0, 0, -0.5 * g * a * a))
                vel = p['v'] * e + Vector((0, 0, -g * a))
                if floor is not None and pos.z < floor: p['o'].matrix_world = HIDE; continue
                ln = clamp(vel.length * stretch, 0.06, 2.5); u = a / p['life']
                q = vel.normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()
                p['o'].matrix_world = Matrix.Translation(pos - vel.normalized() * ln) @ q @ Matrix.Diagonal((p['w'], p['w'], ln, 1))
                col(p['o'], c, 1 - smooth(0.5, 1.0, u), glow * (1 - 0.6 * u))
        s.fn.append(f); return P

    # -- expanding shock ring (flat on the ground, or facing the camera) ------------------------
    def ring(s, t0, origin, r0, r1, life, c=(1, .8, .5), glow=6.0, rate=6.0, billboard=False, thin=False, tilt=None):
        o = obj(me_ring(0.86, 0.96) if thin else me_ring()); O = Vector(origin)
        def f(t):
            a = t - t0
            if a < 0 or a > life: o.matrix_world = HIDE; return
            R = r0 + (r1 - r0) * (1 - math.exp(-rate * a)) / (1 - math.exp(-rate * life))
            rot = cam_rot(s.cam) if billboard else (tilt if tilt else Matrix.Identity(4))
            o.matrix_world = Matrix.Translation(O) @ rot @ Matrix.Diagonal((R, R, 1, 1))
            col(o, c, 1 - smooth(0.15, 1.0, a / life), glow)
        s.fn.append(f); return o

    # -- camera-facing glow / hit star ----------------------------------------------------------
    def glow(s, posfn, sizefn, c=(1, .7, .3), glowfn=None, star=False, spin=0.0, seed=1):
        o = obj(me_star(seed=seed) if star else me_disc())
        def f(t):
            sz = sizefn(t)
            if sz <= 1e-4: o.matrix_world = HIDE; return
            p = posfn(t) if callable(posfn) else Vector(posfn)
            o.matrix_world = Matrix.Translation(p) @ cam_rot(s.cam) @ Matrix.Rotation(spin * t, 4, 'Z') @ Matrix.Diagonal((sz, sz, 1, 1))
            col(o, c(t) if callable(c) else c, 1.0, glowfn(t) if glowfn else 1.0)
        s.fn.append(f); return o

    # -- light spike ----------------------------------------------------------------------------
    def flash(s, t0, pos, energy, c=(1, .6, .25), decay=9.0, radius=0.6, pre=None, shadow=False):
        l = point('fxflash', 0, c, pos, radius, shadow)
        def f(t):
            a = t - t0
            l.data.energy = (pre(t) if pre else 0.0) if a < 0 else energy * math.exp(-decay * a)
        s.fn.append(f); return l

    # -- tumbling, bouncing chunks ----------------------------------------------------------------
    def debris(s, t0, n, origin, mt, dirfn, speed, size=(0.07, 0.22), g=16.0, floor=0.0, seed=3, spread0=0.6, life=3.0, shadow=True):
        rnd = random.Random(seed); O = Vector(origin); P = []
        mes = [me_rock(seed * 10 + k, mt) for k in range(5)]
        for k in range(n):
            d = dirfn(rnd)
            P.append(dict(o=obj(mes[k % 5], 'deb', shadow), v=d * rnd.uniform(*speed), sz=rnd.uniform(*size),
                          o0=O + Vector((d.x, d.y, 0)) * rnd.uniform(0.1, spread0), ax=Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized(), w=rnd.uniform(6, 22)))
        def f(t):
            for p in P:
                a = t - t0
                if a < 0 or a > life: p['o'].matrix_world = HIDE; continue
                pos = ballistic(p['o0'], p['v'], a, g, floor + p['sz'] * 0.3)
                spin = p['w'] * min(a, 1.1)
                p['o'].matrix_world = Matrix.Translation(pos) @ Matrix.Rotation(spin, 4, p['ax']) @ Matrix.Diagonal((p['sz'], p['sz'], p['sz'], 1))
        s.fn.append(f); return P


def make_cracks(seed=5, R=3.0, n=9, w0=0.085, glow_frac=0.45):
    """Radial floor cracks: a dark mesh and a narrower hot core (additive). Both lie in z=0, radius R."""
    rnd = random.Random(seed)
    dv = []; df = []; gv = []; gf = []; ga = []
    def strip(pts, wfn, V, F, A=None, frac=1.0):
        base = len(V)
        for i, p in enumerate(pts):
            if i == 0: d = pts[1] - pts[0]
            elif i == len(pts) - 1: d = pts[i] - pts[i - 1]
            else: d = pts[i + 1] - pts[i - 1]
            nr = Vector((-d.y, d.x)).normalized(); w = wfn(i / (len(pts) - 1)) * frac
            V.append((p.x + nr.x * w, p.y + nr.y * w, 0)); V.append((p.x - nr.x * w, p.y - nr.y * w, 0))
            if A is not None:
                al = 1 - (p.length / R) ** 0.8; A += [al, al]
            if i: F.append((base + 2 * i - 2, base + 2 * i - 1, base + 2 * i + 1, base + 2 * i))
    def crack(p0, ang, length, w, depth):
        pts = [p0.copy()]; a = ang; p = p0.copy(); L = 0
        while L < length:
            st = rnd.uniform(0.16, 0.34); a += rnd.uniform(-0.55, 0.55); a = lerp(a, ang, 0.35)
            p = p + Vector((math.cos(a), math.sin(a))) * st; pts.append(p.copy()); L += st
            if depth < 2 and rnd.random() < 0.3 and L > 0.4:
                crack(p, a + rnd.choice((-1, 1)) * rnd.uniform(0.5, 1.0), (length - L) * rnd.uniform(0.4, 0.8), w * (1 - L / length) * 0.75, depth + 1)
        if len(pts) < 2: return
        wf = lambda u: w * (1 - u) ** 0.7 + 0.004
        strip(pts, wf, dv, df); strip(pts, wf, gv, gf, ga, glow_frac)
    for k in range(n):
        a = k * math.tau / n + rnd.uniform(-0.25, 0.25)
        crack(Vector((math.cos(a), math.sin(a))) * rnd.uniform(0.1, 0.3), a, R * rnd.uniform(0.6, 1.0), w0 * rnd.uniform(0.7, 1.2), 0)
    # two rough concentric fracture rings
    for rr in (0.36, 0.68):
        pts = []
        for k in range(26):
            an = k * math.tau / 25
            pts.append(Vector((math.cos(an), math.sin(an))) * R * rr * rnd.uniform(0.86, 1.14))
        pts[-1] = pts[0].copy()
        wf = lambda u: w0 * 0.4 * (0.5 + 0.5 * abs(math.sin(u * 23)))
        strip(pts, wf, dv, df); strip(pts, wf, gv, gf, ga, glow_frac)
    dm = bpy.data.materials.new('crack_dark'); dm.use_nodes = True
    b = next(n_ for n_ in dm.node_tree.nodes if n_.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (0.004, 0.004, 0.005, 1); b.inputs['Roughness'].default_value = 1.0; b.inputs['Specular IOR Level'].default_value = 0.0
    me = bpy.data.meshes.new('cracks'); me.from_pydata(dv, [], df); me.materials.append(dm)
    dark = obj(me, 'cracks')
    me2 = bpy.data.meshes.new('crackglow'); me2.from_pydata(gv, [], gf); _attr(me2, ga); me2.materials.append(m_add())
    glow = obj(me2, 'crackglow')
    return dark, glow


def bone_pose(arm, name, D):
    """Rotate a bone by D (a rotation in armature axes, relative to its parent's pose)."""
    pb = arm.pose.bones[name]; R = pb.bone.matrix_local.to_3x3()
    pb.rotation_mode = 'QUATERNION'
    pb.rotation_quaternion = (R.inverted() @ D.to_matrix() @ R).to_quaternion()


def leg_ik(arm, side, hip, ankle, foot_pitch=0.0, foot_yaw=0.0, fwd=(0, -1, 0)):
    """Two-bone IK in armature space. hip, ankle: armature-space points. Knee bends towards fwd.
    Returns the knee point. The foot is kept level (plus foot_pitch: toes down for +)."""
    B = arm.data.bones
    up, lo, ft = B['mixamorig%sUpLeg' % side], B['mixamorig%sLeg' % side], B['mixamorig%sFoot' % side]
    r1 = (lo.head_local - up.head_local); r2 = (ft.head_local - lo.head_local)
    L1, L2 = r1.length, r2.length
    d = Vector(ankle) - Vector(hip); D = min(d.length, (L1 + L2) * 0.999)
    e1 = d.normalized(); f = Vector(fwd); e2 = (f - e1 * f.dot(e1))
    e2 = e2.normalized() if e2.length > 1e-5 else Vector((0, -1, 0))
    ca = clamp((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1); al = math.acos(ca)
    knee = Vector(hip) + e1 * (L1 * math.cos(al)) + e2 * (L1 * math.sin(al))
    u1 = (knee - Vector(hip)).normalized(); u2 = (Vector(hip) + e1 * D - knee).normalized()
    Dt = r1.normalized().rotation_difference(u1)
    Ds = r2.normalized().rotation_difference(Dt.inverted() @ u2)
    Fd = Quaternion((0, 0, 1), foot_yaw) @ Quaternion((1, 0, 0), foot_pitch)
    Df = (Dt @ Ds).inverted() @ Fd
    bone_pose(arm, up.name, Dt); bone_pose(arm, lo.name, Ds); bone_pose(arm, ft.name, Df)
    return knee
