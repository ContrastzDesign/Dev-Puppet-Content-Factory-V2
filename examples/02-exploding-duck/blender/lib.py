# Shared helpers for the Exploding Duck game shots (Blender 5.x, EEVEE, headless).
import bpy, bmesh, math, random, os, sys
from mathutils import Vector, Euler, Matrix, noise

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SKILL = os.path.join(REPO, "skills", "devlog")
DUCK = os.path.join(SKILL, "assets", "duck-character", "duck-character.blend")
HALL = os.path.join(SKILL, "assets", "3d", "dungeon-hall.blend")
WIZ = os.path.join(SKILL, "assets", "3d", "skeleton-wizard.glb")
FONTFILE = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FOG = None          # (hex, near, far, max) set by a scene before making materials
ALPHA = {}          # material name -> alpha socket


def srgb(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (f(r), f(g), f(b))


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(a, b, x):
    t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def vlerp(a, b, t): return Vector(a).lerp(Vector(b), t)
def ease_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def back_out(t, s=1.9):
    t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1


def setup(sc, scale=1.0, samples=16, transparent=False):
    r = sc.render
    r.engine = 'BLENDER_EEVEE'
    r.resolution_x = 1080; r.resolution_y = 1920; r.resolution_percentage = int(round(scale * 100))
    r.fps = 30; r.film_transparent = transparent
    try: r.image_settings.media_type = 'IMAGE'
    except Exception: pass
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    r.image_settings.compression = 15
    sc.eevee.taa_render_samples = samples


def render(sc, nframes, update, outdir, step=1, only=None):
    os.makedirs(outdir, exist_ok=True)
    frames = only if only else range(0, nframes, step)
    for i in frames:
        fp = os.path.join(outdir, "%04d.png" % i)
        if os.path.exists(fp) and os.path.getsize(fp) > 1000 and not os.environ.get('RD_FORCE'): continue
        update(i, i / 30.0)
        bpy.context.view_layer.update()
        sc.render.filepath = fp + ".tmp.png"
        bpy.ops.render.render(write_still=True)
        os.replace(fp + ".tmp.png", fp)


def link(o):
    bpy.context.scene.collection.objects.link(o); return o


def mat(name, hexc, emit=0.0, rough=0.85, alpha=1.0, fog=True, spec=0.2):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    c = srgb(hexc)
    b.inputs['Base Color'].default_value = (*c, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    if emit:
        b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha; m.surface_render_method = 'BLENDED'
    ALPHA[m.name] = b.inputs['Alpha']
    if fog and FOG:
        cd = nt.nodes.new('ShaderNodeCameraData'); mr = nt.nodes.new('ShaderNodeMapRange')
        mr.inputs['From Min'].default_value = FOG[1]; mr.inputs['From Max'].default_value = FOG[2]
        mr.inputs['To Max'].default_value = FOG[3]
        em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*srgb(FOG[0]), 1)
        mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(cd.outputs['View Distance'], mr.inputs['Value']); nt.links.new(mr.outputs[0], mx.inputs[0])
        nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs[0])
    return m


def emis(hexc, strength=1.0, alpha=1.0, name='e'):
    """Unlit colour with an animatable alpha (ALPHA[m.name].default_value)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = (*srgb(hexc), 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    mx.inputs[0].default_value = alpha
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    m.surface_render_method = 'BLENDED'
    ALPHA[m.name] = mx.inputs[0]
    m['strength_node'] = 0
    return m


def set_alpha(m, a): ALPHA[m.name].default_value = clamp(a)


def TR(loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1)):
    return Matrix.Translation(loc) @ Euler(rot, 'XYZ').to_matrix().to_4x4() @ Matrix.Diagonal((*sc, 1))


def place(o, pos, yaw=0.0, roll=0.0, pitch=0.0, sc=(1, 1, 1)):
    if not hasattr(sc, '__len__'): sc = (sc, sc, sc)
    o.matrix_world = (Matrix.Translation(pos) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(roll, 4, 'Y')
                      @ Matrix.Rotation(pitch, 4, 'X') @ Matrix.Diagonal((*sc, 1)))


def yaw_to(d):
    """Yaw for a model whose front is -Y to face direction d."""
    return math.atan2(d[0], -d[1])


def look(cam, pos, tgt, roll=0.0):
    d = Vector(tgt) - Vector(pos)
    m = d.to_track_quat('-Z', 'Y').to_matrix().to_4x4(); m.translation = Vector(pos)
    if roll: m = m @ Matrix.Rotation(roll, 4, 'Z')
    cam.matrix_world = m
    return m


def shake(t, amp):
    return Vector((amp * math.sin(t * 97 + 1), amp * math.sin(t * 131 + 2), amp * math.sin(t * 113 + 3)))


def new_cam(lens=26):
    cd = bpy.data.cameras.new("ShotCam"); cam = link(bpy.data.objects.new("ShotCam", cd))
    cd.lens = lens; cd.clip_start = 0.05; cd.clip_end = 600
    bpy.context.scene.camera = cam
    return cam


class MB:
    """Accumulates primitives into one mesh with per-face materials."""
    def __init__(s): s.bm = bmesh.new(); s.mats = []
    def mi(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s, kind, m, mx, **kw):
        n = len(s.bm.faces)
        if kind == 'ico': bmesh.ops.create_icosphere(s.bm, subdivisions=kw.get('sub', 1), radius=kw.get('r', 1.0), matrix=mx)
        elif kind == 'cone': bmesh.ops.create_cone(s.bm, cap_ends=True, cap_tris=True, segments=kw.get('seg', 6), radius1=kw.get('r1', 1.0), radius2=kw.get('r2', 0.0), depth=kw.get('d', 1.0), matrix=mx)
        elif kind == 'tube': bmesh.ops.create_cone(s.bm, cap_ends=False, segments=kw.get('seg', 24), radius1=kw.get('r1', 1.0), radius2=kw.get('r2', 1.0), depth=kw.get('d', 1.0), matrix=mx)
        elif kind == 'cube': bmesh.ops.create_cube(s.bm, size=1.0, matrix=mx)
        elif kind == 'uv': bmesh.ops.create_uvsphere(s.bm, u_segments=kw.get('u', 12), v_segments=kw.get('v', 8), radius=kw.get('r', 1.0), matrix=mx)
        elif kind == 'disc': bmesh.ops.create_circle(s.bm, cap_ends=True, radius=kw.get('r', 1.0), segments=kw.get('seg', 16), matrix=mx)
        i = s.mi(m)
        s.bm.faces.ensure_lookup_table()
        for f in list(s.bm.faces)[n:]:
            f.material_index = i
            if kind == 'disc':
                f.normal_update()
                if f.normal.dot(mx.to_3x3() @ Vector((0, 0, 1))) < 0: f.normal_flip()
    def obj(s, name, smooth_shade=False, shadow=True):
        me = bpy.data.meshes.new(name); s.bm.to_mesh(me); s.bm.free()
        for m in s.mats: me.materials.append(m)
        if smooth_shade:
            for p in me.polygons: p.use_smooth = True
        o = link(bpy.data.objects.new(name, me)); o.visible_shadow = shadow
        return o


def sky(top, hor, strength=1.0):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("Sky"); sc.world = w; w.use_nodes = True; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == 'BACKGROUND')
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0])
    e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (*srgb(hor), 1); e[1].position = 0.5; e[1].color = (*srgb(top), 1)
    bg.inputs[1].default_value = strength
    return w


def sun(energy=3.5, rot=(50, 0, -35), color=(1, 0.96, 0.88)):
    sd = bpy.data.lights.new("Sun", 'SUN'); o = link(bpy.data.objects.new("Sun", sd))
    sd.energy = energy; sd.color = color; sd.angle = math.radians(3)
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    return o


def point(name, energy, color, pos=(0, 0, 0), radius=0.2, shadow=False):
    ld = bpy.data.lights.new(name, 'POINT'); o = link(bpy.data.objects.new(name, ld))
    ld.energy = energy; ld.color = color; ld.shadow_soft_size = radius; ld.use_shadow = shadow
    o.location = pos
    return o


def load_duck():
    with bpy.data.libraries.load(DUCK, link=False) as (src, dst):
        dst.objects = ['Duck']
    d = dst.objects[0]; link(d)
    return d


_font = None
def text(body, hexc, size=0.5, outline=0.07, outline_hex='#000000'):
    global _font
    if _font is None: _font = bpy.data.fonts.load(FONTFILE)
    def mk(col, off):
        cu = bpy.data.curves.new('txt', 'FONT'); cu.body = body; cu.font = _font
        cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.offset = off
        o = link(bpy.data.objects.new('txt', cu)); o.visible_shadow = False
        m = emis(col); cu.materials.append(m)
        return o, m
    f, fm = mk(hexc, 0.0)
    b, bmat = mk(outline_hex, size * outline) if outline else (None, None)
    return {'f': f, 'b': b, 'fm': fm, 'bm': bmat}


def bill(tx, pos, cam, sc=1.0, alpha=1.0):
    r = cam.matrix_world.to_3x3().normalized().to_4x4()
    sc = max(sc, 1e-4)
    tx['f'].matrix_world = Matrix.Translation(pos) @ r @ Matrix.Diagonal((sc, sc, sc, 1))
    set_alpha(tx['fm'], alpha)
    if tx['b']:
        tx['b'].matrix_world = Matrix.Translation(pos) @ r @ Matrix.Translation((0, 0, -0.03 * sc)) @ Matrix.Diagonal((sc, sc, sc, 1))
        set_alpha(tx['bm'], alpha)


def quad(name, m):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)])
    me.materials.append(m)
    o = link(bpy.data.objects.new(name, me)); o.visible_shadow = False
    return o


_barmats = None
def make_bar():
    global _barmats
    if _barmats is None: _barmats = (emis('#16161a'), emis('#ff2e2e'), emis('#ffffff'))
    return (quad('bar_bg', _barmats[0]), quad('bar_fill', _barmats[1]))


def bar(b, pos, frac, cam, w=0.85, h=0.12, show=True):
    r = cam.matrix_world.to_3x3().normalized().to_4x4()
    if not show: w = 1e-4; h = 1e-4
    frac = clamp(frac, 0.001, 1)
    b[0].matrix_world = Matrix.Translation(pos) @ r @ Matrix.Diagonal((w, h, 1, 1))
    iw = w - h * 0.45
    b[1].matrix_world = (Matrix.Translation(pos) @ r @ Matrix.Translation((-iw * (1 - frac) / 2, 0, 0.01))
                         @ Matrix.Diagonal((iw * frac, h * 0.58, 1, 1)))


# ---------------------------------------------------------------- creatures
def make_slime(name, hexc, kind='slime'):
    mb = MB()
    body = mat(name + '_b', hexc, rough=0.3, spec=0.7, emit=0.08)
    white = mat(name + '_w', '#ffffff', emit=0.35); black = mat(name + '_k', '#15131a')
    mb.add('ico', body, TR((0, 0, 0.36), (0, 0, 0), (0.54, 0.54, 0.44)), sub=2)
    for v in mb.bm.verts:
        if v.co.z < 0.0: v.co.z = 0.0
    for sx in (-1, 1):
        mb.add('ico', white, TR((sx * 0.2, -0.42, 0.47), (0, 0, 0), (0.14, 0.09, 0.16)), sub=2)
        mb.add('ico', black, TR((sx * 0.19, -0.50, 0.45), (0, 0, 0), (0.06, 0.04, 0.08)), sub=1)
        mb.add('cube', black, TR((sx * 0.19, -0.41, 0.63), (0.25, -sx * 0.5, 0), (0.2, 0.05, 0.05)))
    mb.add('ico', black, TR((0, -0.52, 0.25), (0, 0, 0), (0.13, 0.04, 0.06)), sub=1)
    if kind == 'spike':
        sp = mat(name + '_s', '#fff4e0', rough=0.4)
        for a in range(7):
            an = a * math.tau / 7
            mb.add('cone', sp, TR((0.3 * math.cos(an), 0.3 * math.sin(an), 0.78), (0.55 * math.sin(an), -0.55 * math.cos(an), 0), (1, 1, 1)), seg=5, r1=0.1, d=0.34)
        mb.add('cone', sp, TR((0, 0, 0.9), (0, 0, 0), (1, 1, 1)), seg=5, r1=0.11, d=0.4)
    if kind == 'king':
        gold = mat(name + '_g', '#ffcf2e', rough=0.25, spec=0.9, emit=0.25)
        mb.add('tube', gold, TR((0, 0, 0.84), (0, 0, 0), (1, 1, 1)), seg=10, r1=0.3, r2=0.33, d=0.14)
        for a in range(5):
            an = a * math.tau / 5
            mb.add('cone', gold, TR((0.31 * math.cos(an), 0.31 * math.sin(an), 1.0), (0, 0, 0), (1, 1, 1)), seg=4, r1=0.09, d=0.24)
    o = mb.obj(name, smooth_shade=(kind != 'spike'))
    return o


def slime_pose(o, pos, yaw, t, freq=2.2, hop=0.35, ph=0.0, sc=1.0):
    p = t * freq * math.pi + ph
    s = abs(math.sin(p))
    z = hop * s
    sq = 0.8 + 0.38 * s
    place(o, (pos[0], pos[1], pos[2] + z * sc), yaw, 0, 0, (sc / math.sqrt(sq), sc / math.sqrt(sq), sc * sq))
    return z * sc


def make_bat(name):
    mb = MB()
    white = mat(name + '_w', '#fbf7ff', emit=0.25, rough=0.3); red = mat(name + '_r', '#e02440', emit=0.5); black = mat(name + '_k', '#120f18')
    purple = mat(name + '_p', '#4b2a78', rough=0.6)
    mb.add('ico', purple, TR((0, 0.03, 0), (0, 0, 0), (0.3, 0.3, 0.3)), sub=2)
    mb.add('ico', white, TR((0, -0.12, 0.0), (0, 0, 0), (0.24, 0.2, 0.24)), sub=2)
    mb.add('ico', red, TR((0, -0.27, 0.0), (0, 0, 0), (0.12, 0.06, 0.12)), sub=2)
    mb.add('ico', black, TR((0, -0.32, 0.0), (0, 0, 0), (0.06, 0.03, 0.06)), sub=1)
    for sx in (-1, 1):
        mb.add('cone', purple, TR((sx * 0.14, 0.02, 0.3), (0, sx * 0.3, 0), (1, 1, 1)), seg=4, r1=0.06, d=0.2)
    body = mb.obj(name, smooth_shade=True)
    wings = []
    for sx in (-1, 1):
        me = bpy.data.meshes.new(name + '_wing')
        v = [(0, 0, 0.1), (sx * 0.75, 0.05, 0.28), (sx * 0.55, 0.05, -0.08), (sx * 0.3, 0.04, 0.02), (0, 0, -0.12)]
        me.from_pydata(v, [], [(0, 1, 3), (3, 1, 2), (0, 3, 4)])
        me.materials.append(purple)
        w = link(bpy.data.objects.new(name + '_wing', me)); w.parent = body; w.location = (sx * 0.22, 0.03, 0)
        wings.append((w, sx))
    return body, wings


def bat_pose(b, pos, yaw, t, ph=0.0, sc=1.0):
    body, wings = b
    place(body, (pos[0], pos[1], pos[2] + 0.18 * math.sin(t * 9 + ph)), yaw, 0, 0.15, sc)
    for w, sx in wings:
        w.rotation_euler = (0, -sx * (0.25 + 0.75 * math.sin(t * 26 + ph)), 0)


def make_egg(name, ghost=False):
    mb = MB()
    m = emis('#fffbe6', 1.0, 0.33) if ghost else mat(name, '#fff0c8', rough=0.45, spec=0.5, emit=0.12)
    mb.add('uv', m, TR((0, 0, 0.21), (0, 0, 0), (0.165, 0.165, 0.21)), u=14, v=9)
    for v in mb.bm.verts:
        k = v.co.z / 0.42
        v.co.x *= (1.1 - 0.3 * k); v.co.y *= (1.1 - 0.3 * k)
    if not ghost:
        sp = mat(name + '_sp', '#d9a05b', rough=0.6)
        rnd = random.Random(hash(name) % 1000)
        for i in range(6):
            a = rnd.uniform(0, math.tau); z = rnd.uniform(0.08, 0.32)
            rr = 0.165 * math.sin(math.acos(clamp((z - 0.21) / 0.21, -1, 1))) * (1.1 - 0.3 * z / 0.42)
            mb.add('ico', sp, TR((rr * math.cos(a), rr * math.sin(a), z), (0, 0, 0), (0.028, 0.028, 0.028)), sub=1)
    o = mb.obj(name, smooth_shade=True, shadow=not ghost)
    return o


def egg_pose(o, pos, t, ph=0.0, hop=0.16, freq=3.2, yaw=0.0, sc=1.0):
    p = t * freq * math.pi + ph
    s = abs(math.sin(p))
    place(o, (pos[0], pos[1], pos[2] + hop * s), yaw, 0.22 * math.sin(p), 0.1 * math.cos(p), (sc * (1.06 - 0.1 * s), sc * (1.06 - 0.1 * s), sc * (0.9 + 0.16 * s)))


def make_egg_half(name, top):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=9, radius=1.0, matrix=TR((0, 0, 0.21), (0, 0, 0), (0.165, 0.165, 0.21)))
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, 0.2), plane_no=(0.12, 0.05, 1), clear_outer=not top, clear_inner=top)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(mat(name, '#fff0c8', rough=0.45, spec=0.5, emit=0.12))
    for p in me.polygons: p.use_smooth = True
    return link(bpy.data.objects.new(name, me))


def duck_walk(d, pos, yaw, t, freq=3.0, amp=1.0, sc=1.0, pitch=0.0):
    ph = t * freq * math.tau
    roll = math.radians(10) * math.sin(ph) * amp
    z = 0.08 * abs(math.sin(ph)) * amp
    sq = 1 + 0.05 * math.sin(2 * ph) * amp
    place(d, (pos[0], pos[1], pos[2] + z), yaw + 0.06 * math.sin(ph) * amp, roll, pitch,
          (sc / math.sqrt(sq), sc / math.sqrt(sq), sc * sq))


# ---------------------------------------------------------------- render with real motion blur
def render_mb(sc, nframes, update, outdir, step=1, only=None, steps=4, shutter=0.5):
    """Like render(), but the shot is posed from a frame-change handler, so EEVEE's own
    motion blur sees the sub-frame motion of everything update(i, t) moves."""
    os.makedirs(outdir, exist_ok=True)
    def h(scene, *a):
        update(int(scene.frame_current), (scene.frame_current + scene.frame_subframe) / 30.0)
    bpy.app.handlers.frame_change_pre.append(h)
    sc.render.use_motion_blur = steps > 0
    if steps > 0:
        sc.eevee.motion_blur_steps = steps; sc.render.motion_blur_shutter = shutter
        sc.eevee.motion_blur_max = 80
    sc.frame_start = -2; sc.frame_end = nframes + 2
    frames = only if only else range(0, nframes, step)
    for i in frames:
        fp = os.path.join(outdir, "%04d.png" % i)
        if os.path.exists(fp) and os.path.getsize(fp) > 1000 and not os.environ.get('RD_FORCE'): continue
        sc.frame_set(i)
        sc.render.filepath = fp + ".tmp.png"
        bpy.ops.render.render(write_still=True)
        os.replace(fp + ".tmp.png", fp)


# ---------------------------------------------------------------- UV-mapped stonework builder
class UB:
    """Quads with explicit UVs (for the hall's tiling stone textures: 0.25 UV per metre)."""
    T = 0.25
    def __init__(s): s.v = []; s.f = []; s.uv = []; s.mi = []; s.mats = []
    def m(s, mt):
        if mt not in s.mats: s.mats.append(mt)
        return s.mats.index(mt)
    def poly(s, mt, pts, uvs):
        n = len(s.v); s.v += [tuple(p) for p in pts]; s.f.append(tuple(range(n, n + len(pts))))
        s.uv += [tuple(u) for u in uvs]; s.mi.append(s.m(mt))
    def wall(s, mt, a, b, z0, z1, u0=0.0):
        """Vertical quad from a=(x,y) to b=(x,y); its normal points to the right of a->b."""
        L = (Vector(b) - Vector(a)).length; T = s.T
        s.poly(mt, [(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)],
               [(u0 * T, z0 * T), ((u0 + L) * T, z0 * T), ((u0 + L) * T, z1 * T), (u0 * T, z1 * T)])
    def flat(s, mt, pts, z, up=True):
        """Horizontal polygon; pts counter-clockwise seen from above when up."""
        T = s.T
        if not up: pts = list(reversed(pts))
        s.poly(mt, [(p[0], p[1], z) for p in pts], [(p[0] * T, p[1] * T) for p in pts])
    def box(s, mside, mtop, c, tg, ht, hn, z0, z1, top=True, bottom=False):
        """Upright box centred at c=(x,y); tg = unit direction of its long axis, ht/hn = half sizes."""
        tg = Vector((tg[0], tg[1])); nr = Vector((tg.y, -tg.x)); c = Vector((c[0], c[1]))
        p = [c - tg * ht - nr * hn, c - tg * ht + nr * hn, c + tg * ht + nr * hn, c + tg * ht - nr * hn]
        # seen from above with tg=+y, nr=+x: p0 (-x,-y), p1 (+x,-y), p2 (+x,+y), p3 (-x,+y): counter-clockwise
        for k in range(4):
            a, b = p[k], p[(k + 1) % 4]
            s.wall(mside, a, b, z0, z1)
        if top: s.flat(mtop or mside, p, z1, True)
        if bottom: s.flat(mtop or mside, p, z0, False)
    def obj(s, name, smooth_shade=False, shadow=True):
        me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f)
        for mt in s.mats: me.materials.append(mt)
        uvl = me.uv_layers.new(name='UVMap')
        for i, uv in enumerate(s.uv): uvl.data[i].uv = uv
        for p in me.polygons:
            p.material_index = s.mi[p.index]; p.use_smooth = smooth_shade
        me.update()
        o = link(bpy.data.objects.new(name, me)); o.visible_shadow = shadow
        return o


def ballistic(p0, v0, tau, g=14.0, floor=0.0, rest=0.35, fric=0.55):
    """Position after tau seconds of a thrown thing that bounces on the floor."""
    p = Vector(p0); v = Vector(v0); t = max(0.0, tau)
    for _ in range(3):
        c = p.z - floor
        disc = v.z * v.z + 2 * g * max(c, 0.0)
        th = (v.z + math.sqrt(disc)) / g
        if t <= th: break
        vz = -(v.z - g * th) * rest
        p = Vector((p.x + v.x * th, p.y + v.y * th, floor)); v = Vector((v.x * fric, v.y * fric, vz)); t -= th
        if vz < 0.6:
            s = min(t, 0.3); return Vector((p.x + v.x * s * 0.5, p.y + v.y * s * 0.5, floor))
    return Vector((p.x + v.x * t, p.y + v.y * t, max(floor, p.z + v.z * t - 0.5 * g * t * t)))


# ---------------------------------------------------------------- Forma (headless CSG modeller) -> Blender
def forma_kit(path, rebuild=None):
    """Build a .forma file with the Forma CLI when its .glb is missing or older, import the .glb and
    return {part name: (mesh, forma material name)}. Meshes are in metres, Z up, in each part's own frame.
    The imported objects are removed again, so the caller instances the meshes itself.
    FORMA_CMD overrides the command (default: the published npm package, pinned)."""
    import subprocess, shlex
    glb = os.path.splitext(path)[0] + ".glb"
    stale = (not os.path.exists(glb)) or os.path.getmtime(glb) < os.path.getmtime(path)
    if rebuild or (rebuild is None and stale):
        cmd = shlex.split(os.environ.get('FORMA_CMD', 'npx -y forma-3d@0.4.6')) + ['eval', '--scene', '--out', glb, path]
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(path))
        if r.returncode != 0 or not os.path.exists(glb):
            raise RuntimeError("forma failed (%d):\n%s\n%s" % (r.returncode, r.stdout[-2000:], r.stderr[-2000:]))
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=glb)
    new = [o for o in bpy.data.objects if o not in before]
    bpy.context.view_layer.update()
    kit = {}
    for o in new:
        if o.type != 'MESH': continue
        me = o.data; me.transform(o.matrix_world); me.update()
        mname = me.materials[0].name.split('.')[0] if me.materials and me.materials[0] else ''
        me.use_fake_user = True
        kit[o.name.split('.')[0]] = (me, mname)
    for o in new: bpy.data.objects.remove(o, do_unlink=True)
    return kit
