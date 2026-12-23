# Episode 04 (Kirk): the pixel portal on Crypt Road, the modern gallery, and the hidden painting.
# Everything here is original: the armoured suit, the portal, the gallery and its abstract canvases.
# The only outside picture is the meme face still that the painting pastes on (assets/memes/, not in the repo).
#
# Blender -b --disable-autoexec -P kirk.py -- <armor|room|portal|gallery|found> <scale> <step> <outdir> [samples] [frames]
#   armor  -> one 900x1200 still, the source of tex/painting.png
#   room   -> one 700x1000 still of the gallery, the picture inside the portal (tex/portal_view.png)
import sys, os
HERE4 = os.path.dirname(os.path.abspath(__file__))
E2 = os.path.join(HERE4, "..", "..", "02-exploding-duck", "blender")
sys.path.insert(0, E2)
from lib import *
import lib
R = math.radians
TEX = os.path.join(HERE4, "tex")
MEME = os.path.join(HERE4, "..", "devlog-video", "assets", "memes")


# ------------------------------------------------------------------ small helpers
def step_val(t, keys, dur=0.14):
    v = keys[0][1]
    for (tk, val) in keys[1:]:
        if t >= tk: v = v + (val - v) * back_out((t - tk) / dur)
    return v


def bsdf(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
def metal(m, v=1.0):
    bsdf(m).inputs['Metallic'].default_value = v; return m
def box(mb, m, c, s, rot=(0, 0, 0)): mb.add('cube', m, TR(c, rot, s))


def pic(name, m, w, h):
    """Upright picture plane w x h, centred, facing -Y, with UVs."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='UVMap')
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    me.materials.append(m)
    o = link(bpy.data.objects.new(name, me)); o.visible_shadow = False
    return o


def ring_mesh(name, m, r0, r1, n=64, a0=0.0, a1=math.tau):
    """Flat ring (or arc, or disc when r0 == 0) in the XZ plane, facing -Y, radius 1 = the portal's edge."""
    v = []; f = []; uvs = []
    for k in range(n + 1):
        a = a0 + (a1 - a0) * k / n; c, s = math.cos(a), math.sin(a)
        v += [(r0 * c, 0, r0 * s), (r1 * c, 0, r1 * s)]
    for k in range(n): f.append((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2))
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    uvl = me.uv_layers.new(name='UVMap')
    for l in me.loops:
        co = me.vertices[l.vertex_index].co
        uvl.data[l.index].uv = (0.5 + 0.5 * co.x / r1, 0.5 + 0.5 * co.z / r1)
    me.materials.append(m)
    o = link(bpy.data.objects.new(name, me)); o.visible_shadow = False
    return o


def m_img(name, path, emit=0.0, alpha=False, rough=0.6, fallback='#8855cc'):
    if not os.path.exists(path):
        print("MISSING IMAGE", path); return mat(name, fallback, emit=emit, rough=rough, fog=False)
    img = bpy.data.images.load(path, check_existing=True)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = bsdf(m)
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img; tx.extension = 'EXTEND'
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if emit:
        nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if alpha:
        nt.links.new(tx.outputs['Alpha'], b.inputs['Alpha']); m.surface_render_method = 'BLENDED'
    return m


def m_view(name, path, strength=1.5):
    """Unlit picture that wobbles like water: the far side of the portal. Returns (material, noise node)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = strength
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'; nz.inputs['Scale'].default_value = 4.0
    if os.path.exists(path):
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(path, check_existing=True); tx.extension = 'EXTEND'
        uv = nt.nodes.new('ShaderNodeUVMap')
        sub = nt.nodes.new('ShaderNodeVectorMath'); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (0.5, 0.5, 0.5)
        scl = nt.nodes.new('ShaderNodeVectorMath'); scl.operation = 'SCALE'; scl.inputs['Scale'].default_value = 0.05
        add = nt.nodes.new('ShaderNodeVectorMath'); add.operation = 'ADD'
        nt.links.new(nz.outputs['Color'], sub.inputs[0]); nt.links.new(sub.outputs[0], scl.inputs[0])
        nt.links.new(uv.outputs[0], add.inputs[0]); nt.links.new(scl.outputs[0], add.inputs[1])
        nt.links.new(add.outputs[0], tx.inputs['Vector']); nt.links.new(tx.outputs['Color'], em.inputs[0])
    else:
        print("MISSING IMAGE", path); em.inputs[0].default_value = (0.8, 0.9, 1, 1)
    nt.links.new(em.outputs[0], out.inputs[0])
    return m, nz


def spot(name, pos, tgt, energy=900, size=45, color=(1, 0.95, 0.88), shadow=True):
    ld = bpy.data.lights.new(name, 'SPOT'); o = link(bpy.data.objects.new(name, ld))
    ld.energy = energy; ld.spot_size = R(size); ld.spot_blend = 0.5; ld.color = color; ld.shadow_soft_size = 0.12; ld.use_shadow = shadow
    look(o, pos, tgt)
    return o


def area(name, pos, size, energy, color=(1, 1, 1)):
    ld = bpy.data.lights.new(name, 'AREA'); ld.shape = 'RECTANGLE'; ld.size = size[0]; ld.size_y = size[1]
    ld.energy = energy; ld.color = color; ld.use_shadow = False
    o = link(bpy.data.objects.new(name, ld)); o.location = pos
    return o


def comp(sc, kind, **kw):
    """One compositor node over the render: 'bloom' (soft glow) or 'paint' (oil-paint look)."""
    try:
        tree = bpy.data.node_groups.new('Comp04', 'CompositorNodeTree'); sc.compositing_node_group = tree
        rl = tree.nodes.new('CompositorNodeRLayers'); out = tree.nodes.new('NodeGroupOutput')
        tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        if kind == 'bloom':
            n = tree.nodes.new('CompositorNodeGlare')
            vals = (('Type', 'Bloom'), ('Quality', 'High'), ('Threshold', kw.get('threshold', 1.6)), ('Strength', kw.get('strength', 0.5)),
                    ('Size', kw.get('size', 0.45)), ('Saturation', 1.0), ('Smoothness', 0.4))
        else:
            n = tree.nodes.new('CompositorNodeKuwahara')
            vals = (('Size', kw.get('size', 6.0)), ('Uniformity', 4), ('Sharpness', 0.6), ('Eccentricity', 1.0))
        for k, v in vals:
            try: n.inputs[k].default_value = v
            except Exception as e: print("COMP input", k, e)
        tree.links.new(rl.outputs['Image'], n.inputs['Image']); tree.links.new(n.outputs['Image'], out.inputs[0])
        sc.render.use_compositing = True
    except Exception as e:
        print("COMP off:", e)


# ------------------------------------------------------------------ the painting: an original armoured suit
def shot_armor():
    """Kirk as a knight of the nest: an original duck-tech power suit (cobalt, white, orange, an egg on the chest),
    in front of a modern skyline. The face is the meme still, pasted on flat, the way the meme does it."""
    sc = bpy.context.scene
    sc.render.resolution_x = 900; sc.render.resolution_y = 1200
    sky('#16225f', '#ff9550', 1.0)
    cam = new_cam(58)
    blue = metal(mat('ar_blue', '#1f56e0', rough=0.3, spec=0.7), 0.7)
    white = metal(mat('ar_white', '#f3f5fa', rough=0.3, spec=0.6), 0.25)
    orange = mat('ar_orange', '#ff8a1f', rough=0.35, emit=0.3)
    dark = metal(mat('ar_dark', '#161a24', rough=0.4), 0.8)
    glow = mat('ar_glow', '#ffe14a', emit=8.0)
    mb = MB()
    mb.add('ico', blue, TR((0, 0, 1.28), (0, 0, 0), (0.42, 0.26, 0.34)), sub=1)                 # chest
    box(mb, dark, (0, 0.02, 0.92), (0.52, 0.32, 0.34))                                          # waist
    mb.add('cone', white, TR((0, 0, 1.63), (0, 0, 0), (1, 1, 1)), seg=14, r1=0.22, r2=0.18, d=0.11)   # collar
    mb.add('uv', glow, TR((0, -0.262, 1.30), (0, 0, 0), (0.075, 0.03, 0.10)), u=16, v=10)       # egg emblem
    mb.add('uv', blue, TR((0, 0.05, 1.92), (0, 0, 0), (0.255, 0.28, 0.31)), u=18, v=12)         # helmet shell
    box(mb, orange, (0, 0.06, 2.24), (0.05, 0.46, 0.2), (R(-8), 0, 0))                          # crest fin
    mb.add('ico', orange, TR((0, -0.33, 2.185), (R(10), 0, 0), (0.2, 0.2, 0.035)), sub=2)        # duck-bill visor
    box(mb, blue, (0, 0.02, 0.985), (0.56, 0.36, 0.07))                                         # belt
    for sx in (-1, 1):
        box(mb, white, (sx * 0.175, -0.2, 1.39), (0.28, 0.07, 0.19), (R(-16), 0, sx * R(-14)))  # chest plates
        box(mb, orange, (sx * 0.14, -0.235, 1.12), (0.16, 0.04, 0.05), (0, sx * R(14), 0))      # rib stripes
        mb.add('ico', blue, TR((sx * 0.55, 0, 1.52), (0, sx * R(-18), 0), (0.27, 0.24, 0.2)), sub=1)     # pauldron
        box(mb, orange, (sx * 0.56, -0.03, 1.715), (0.3, 0.11, 0.03), (0, sx * R(-18), 0))
        mb.add('cone', dark, TR((sx * 0.6, 0, 1.12), (0, sx * R(6), 0), (1, 1, 1)), seg=8, r1=0.12, r2=0.105, d=0.55)   # upper arm
        mb.add('cone', white, TR((sx * 0.47, 0.24, 1.86), (R(-18), sx * R(52), 0), (1, 1, 1)), seg=4, r1=0.11, r2=0.015, d=0.5)  # wing fins
        box(mb, white, (sx * 0.245, -0.07, 1.82), (0.05, 0.22, 0.3))                             # cheek guards
        mb.add('cone', white, TR((sx * 0.285, 0.05, 1.93), (0, R(90), 0), (1, 1, 1)), seg=12, r1=0.08, r2=0.08, d=0.05)  # ear discs
        mb.add('cone', orange, TR((sx * 0.3, 0.05, 2.1), (0, sx * R(12), 0), (1, 1, 1)), seg=6, r1=0.012, r2=0.008, d=0.34)  # antenna
    mb.obj('armor')
    face = pic('face', m_img('face', os.path.join(MEME, 'kirk-head-neutral.png'), alpha=True, rough=0.7, emit=0.12), 0.43, 0.562)
    face.location = (0, -0.275, 1.9)
    # a modern skyline behind
    sk = MB(); rnd = random.Random(11)
    tone = [mat('sk%d' % i, c, emit=0.5, rough=1.0) for i, c in enumerate(('#1c2a6a', '#27367f', '#3a4a96'))]
    win = mat('skwin', '#ffd98a', emit=5.0)
    for i in range(34):
        x = rnd.uniform(-22, 22); y = rnd.uniform(26, 60); w = rnd.uniform(2.2, 4.5); top = rnd.uniform(1.0, 9.5)
        box(sk, tone[i % 3], (x, y, (top - 30) / 2), (w, 3, top + 30))
        for j in range(rnd.randint(2, 7)):
            box(sk, win, (x + rnd.uniform(-0.4, 0.4) * w, y - 1.52, top - rnd.uniform(0.4, 4.0)), (0.22, 0.02, 0.3))
    sk.obj('skyline', shadow=False)
    sun(4.2, rot=(58, 0, 32), color=(1.0, 0.93, 0.82))
    point('rim', 900, (1.0, 0.5, 0.18), (1.5, 1.6, 2.3), 0.5)
    point('fill', 320, (0.35, 0.8, 1.0), (-1.7, -1.6, 1.3), 0.6)
    comp(sc, 'paint', size=float(os.environ.get('RD_PAINT', '5')))
    def up(i, t):
        look(cam, (0.4, -2.75, 1.78), (0.0, 0, 1.66))
    return 1, up


# ------------------------------------------------------------------ the modern gallery
GX, GY0, GY1, GH = 6.0, -2.0, 20.0, 5.6
KP = Vector((GX - 0.06, 11.0, 1.5))          # centre of the Kirk painting, low on the right wall, behind the plant


def abstract(name, w, h, seed, pal):
    rnd = random.Random(seed); mb = MB()
    box(mb, mat(name + '_c', pal[0], rough=0.7, fog=False), (0, 0.04, 0), (w, 0.08, h))
    for i in range(rnd.randint(4, 6)):
        m = mat('%s_%d' % (name, i), pal[1 + i % (len(pal) - 1)], rough=0.6, emit=0.12, fog=False)
        x = rnd.uniform(-0.24, 0.24) * w; z = rnd.uniform(-0.24, 0.24) * h; y = -0.004 - 0.003 * i
        if rnd.random() < 0.4:
            mb.add('disc', m, TR((x, y, z), (R(90), 0, 0), (1, 1, 1)), r=rnd.uniform(0.1, 0.22) * min(w, h), seg=40)
        else:
            box(mb, m, (x, y, z), (rnd.uniform(0.12, 0.44) * w, 0.004, rnd.uniform(0.1, 0.42) * h))
    return mb.obj(name, shadow=False)


def plant(pos, h=2.3, seed=1):
    rnd = random.Random(seed); mb = MB()
    pot = mat('pot', '#f1f1ee', rough=0.35, fog=False); soil = mat('soil', '#2b1d14', fog=False); trunk = mat('trunk', '#5a3c22', fog=False)
    leaf = [mat('leaf%d' % i, c, rough=0.45, spec=0.5, fog=False) for i, c in enumerate(('#1f7a3a', '#2c9a48', '#176030'))]
    mb.add('cone', pot, TR((0, 0, 0.3)), seg=20, r1=0.26, r2=0.36, d=0.6)
    mb.add('disc', soil, TR((0, 0, 0.58)), r=0.33, seg=20)
    mb.add('cone', trunk, TR((0, 0, 0.6 + h * 0.3)), seg=7, r1=0.05, r2=0.03, d=h * 0.6)
    for i in range(30):
        a = rnd.uniform(0, math.tau); z = rnd.uniform(0.5, 1.0) * h; rr = rnd.uniform(0.12, 0.5) * (1.2 - z / h * 0.6)
        mb.add('ico', leaf[i % 3], TR((rr * math.cos(a), rr * math.sin(a), z), (rnd.uniform(-0.5, 0.5), rnd.uniform(0.3, 1.0), a), (0.3, 0.15, 0.028)), sub=1)
    o = mb.obj('plant'); o.location = pos
    return o


def build_gallery(sc):
    sky('#4f9dff', '#eaf5ff', float(os.environ.get('RD_SKY', '0.5')))
    ee = sc.eevee
    for k, v in (('use_raytracing', True), ('use_shadows', True)):
        try: setattr(ee, k, v)
        except Exception as e: print("EEVEE", k, e)
    try: sc.view_settings.look = 'AgX - Punchy'
    except Exception as e: print("LOOK", e)
    sc.view_settings.exposure = float(os.environ.get('RD_EXP', '0'))
    floor = mat('g_floor', '#5f646d', rough=0.13, spec=0.6, fog=False)
    wall = mat('g_wall', '#f3f2ee', rough=0.9, fog=False); ceil = mat('g_ceil', '#e6e6e6', rough=0.9, fog=False)
    dark = mat('g_dark', '#191b20', rough=0.45, fog=False); strip = mat('g_strip', '#fff6e6', emit=7.0, fog=False)
    chrome = metal(mat('g_chrome', '#d8dbe0', rough=0.18, fog=False), 1.0)
    mb = MB()
    box(mb, floor, (0, (GY0 + GY1) / 2, -0.1), (2 * GX + 0.4, GY1 - GY0 + 0.4, 0.2))
    box(mb, ceil, (0, (GY0 + GY1) / 2, GH + 0.1), (2 * GX + 0.4, GY1 - GY0 + 0.4, 0.2))
    for sx in (-1, 1): box(mb, wall, (sx * (GX + 0.1), (GY0 + GY1) / 2, GH / 2), (0.2, GY1 - GY0, GH))
    box(mb, wall, (0, GY0 - 0.1, GH / 2), (2 * GX, 0.2, GH))
    box(mb, wall, (0, GY1, 0.2), (2 * GX, 0.3, 0.4))                                             # window sill
    for x in range(-6, 7, 2): box(mb, dark, (x, GY1, GH / 2), (0.12, 0.18, GH))                  # mullions
    for z in (3.5, GH - 0.06): box(mb, dark, (0, GY1, z), (2 * GX, 0.18, 0.12))
    for sx in (-1, 1):
        box(mb, dark, (sx * 4.2, 9, GH - 0.12), (0.08, 20, 0.08))                                # light tracks
        for y in (3, 6.5, 10, 13.5, 17): mb.add('cone', dark, TR((sx * 4.2, y, GH - 0.3), (0, sx * R(-35), 0)), seg=10, r1=0.07, r2=0.1, d=0.3)
    for y in (2.5, 8.5, 14.5): box(mb, strip, (0, y, GH - 0.02), (7.0, 0.16, 0.04))             # light strips
    mb.obj('gallery')
    # the city outside
    sk = MB(); rnd = random.Random(7)
    far = [mat('gs%d' % i, c, emit=0.45, rough=1.0, fog=False) for i, c in enumerate(('#6f8fbe', '#8eabd3', '#abc3e2'))]
    for i in range(52):
        x = rnd.uniform(-120, 120); y = rnd.uniform(48, 170); w = rnd.uniform(8, 18); top = rnd.uniform(-22, 30) * (1 if y < 110 else 1.4)
        box(sk, far[min(2, int((y - 48) / 42))], (x, y, (top - 140) / 2), (w, rnd.uniform(8, 18), top + 140))
    sk.obj('city', shadow=False)
    # art on the walls
    PAL = [['#f7f5ef', '#ff3b30', '#ffd21f', '#2e9bff', '#111111'], ['#101114', '#ff7a00', '#ffffff', '#20c997', '#ff3b30'],
           ['#2e9bff', '#ffffff', '#ffd21f', '#111111', '#ff5fa2'], ['#ffd21f', '#111111', '#ff3b30', '#ffffff', '#2e9bff']]
    for k, (y, w, h, z, sx) in enumerate(((6.6, 3.0, 3.0, 2.6, 1), (15.6, 2.6, 3.6, 2.6, 1), (5.5, 2.8, 3.6, 2.6, -1), (13.5, 3.6, 2.6, 2.5, -1))):
        o = abstract('art%d' % k, w, h, 30 + k, PAL[k]); place(o, (sx * (GX - 0.09), y, z), R(-90) * sx)
        spot('artspot%d' % k, (sx * 4.2, y, GH - 0.4), (sx * GX, y, z), 1500, 52)
    # the Kirk painting: gold frame, small plaque, hung low behind the plant
    gold = metal(mat('gold', '#e0a92b', rough=0.26, spec=0.8, emit=0.06, fog=False), 1.0)
    fm = MB(); w, h, b = 0.84, 1.12, 0.10
    for sz in (-1, 1): box(fm, gold, (0, 0, sz * (h / 2 + b / 2)), (w + 2 * b, 0.11, b))
    for sx in (-1, 1): box(fm, gold, (sx * (w / 2 + b / 2), 0, 0), (b, 0.11, h))
    box(fm, gold, (0, 0.03, -h / 2 - b - 0.14), (0.36, 0.03, 0.11))
    frame = fm.obj('kirk_frame'); place(frame, KP, R(-90))
    kp = pic('kirk_pic', m_img('kirk_paint', os.path.join(TEX, 'painting.png'), emit=0.3, rough=0.5), w, h); place(kp, KP, R(-90))
    tx = text('KIRK', '#20160a', 0.07, outline=0)
    tx['f'].matrix_world = Matrix.Translation(KP + Vector((-0.02, 0, -h / 2 - b - 0.14))) @ Matrix.Rotation(R(-90), 4, 'Z') @ Matrix.Rotation(R(90), 4, 'X')
    kspot = spot('kirkspot', (4.2, KP.y - 0.4, GH - 0.4), KP, 0, 30, (1.0, 0.9, 0.7))
    pl = plant((5.42, KP.y - 0.86, 0), 2.35, 3)
    # sculpture: a golden egg on a plinth, and a bench
    ob = MB(); box(ob, wall, (0.9, 13.2, 0.55), (0.9, 0.9, 1.1))
    ob.add('uv', gold, TR((0.9, 13.2, 1.72), (0, 0, 0), (0.5, 0.5, 0.64)), u=24, v=16)
    box(ob, dark, (-2.4, 9.4, 0.46), (0.7, 2.6, 0.12))
    for dy in (-1.1, 1.1): box(ob, chrome, (-2.4, 9.4 + dy, 0.2), (0.6, 0.06, 0.4))
    rope = mat('g_rope', '#c21f2e', rough=0.6, fog=False)
    for k in range(4):
        a = R(45 + 90 * k); x, y = 0.9 + 1.15 * math.cos(a), 13.2 + 1.15 * math.sin(a)
        ob.add('cone', chrome, TR((x, y, 0.5)), seg=10, r1=0.035, r2=0.035, d=1.0)
        ob.add('uv', chrome, TR((x, y, 1.03), (0, 0, 0), (0.07, 0.07, 0.07)), u=10, v=6)
        ob.add('cone', chrome, TR((x, y, 0.02)), seg=14, r1=0.16, r2=0.14, d=0.04)
        a2 = R(45 + 90 * (k + 1)); x2, y2 = 0.9 + 1.15 * math.cos(a2), 13.2 + 1.15 * math.sin(a2)
        box(ob, rope, ((x + x2) / 2, (y + y2) / 2, 0.86), (1.62, 0.035, 0.035), (0, 0, a + R(135)))
    box(ob, dark, (-3.6, 15.5, 0.46), (0.7, 2.6, 0.12))
    for dy in (-1.1, 1.1): box(ob, chrome, (-3.6, 15.5 + dy, 0.2), (0.6, 0.06, 0.4))
    ob.obj('props', smooth_shade=False)
    sun(float(os.environ.get('RD_SUN', '8')), rot=(-62, 0, 14), color=(1.0, 0.94, 0.84))
    for y in (2.5, 8.5, 14.5): area('strip%d' % int(y), (0, y, GH - 0.15), (7.0, 0.5), 1400, (1.0, 0.97, 0.92))
    comp(sc, 'bloom', threshold=2.2, strength=0.3, size=0.4)
    return {'kspot': kspot, 'plant': pl, 'frame': frame, 'pic': kp}


def shot_room():
    """What you see through the portal: the gallery, with the painting in view."""
    sc = bpy.context.scene; sc.render.resolution_x = 700; sc.render.resolution_y = 1000
    G = build_gallery(sc); cam = new_cam(30); G['kspot'].data.energy = 1500
    def up(i, t): look(cam, (1.4, 7.6, 1.7), KP + Vector((-0.6, 0.5, 0.25)))
    return 1, up


def shot_gallery():
    """The long hold: the duck and its eggs stand in a big modern gallery and look around. He is on the side."""
    sc = bpy.context.scene; G = build_gallery(sc); cam = new_cam(18)
    d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    def up(i, t):
        yaw = math.pi + step_val(t, [(0, 0.15), (0.55, 0.9), (1.35, -0.85), (2.1, -0.25)], 0.22)   # looks left, then right
        hop = 0.16 * max(0, math.sin(clamp((t - 0.02) / 0.22) * math.pi))
        duck_walk(d, (0.5, 5.6, hop), yaw, t, freq=1.4, amp=0.35)
        for k, e in enumerate(eggs): egg_pose(e, (0.5 + 0.55 * (k - 1), 4.6 - 0.25 * abs(k - 1), 0), t, ph=k * 1.1, hop=0.1, freq=2.4)
        k = smooth(0, 2.7, t)
        look(cam, vlerp((-3.1, 0.2, 2.75), (-2.5, 1.5, 2.55), k), vlerp((2.4, 11.0, 1.45), (2.9, 11.0, 1.4), k))
    return 80, up


def shot_found():
    """Found him: the spotlight snaps on, the duck looks up at the painting."""
    sc = bpy.context.scene; G = build_gallery(sc); cam = new_cam(46)
    d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(3)]
    dp = Vector((4.5, 11.62, 0)); fy = yaw_to((KP - dp).normalized())
    def up(i, t):
        G['kspot'].data.energy = 2600 * smooth(0.05, 0.11, t)
        hop = 0.34 * max(0, math.sin(clamp((t - 0.1) / 0.3) * math.pi))
        sq = 1 + 0.12 * math.exp(-max(0, t - 0.4) * 9) * math.cos(max(0, t - 0.4) * 26) if t > 0.4 else 1
        place(d, dp + Vector((0, 0, hop)), fy + 0.1 * math.sin(t * 6), 0, R(-14) * smooth(0.1, 0.3, t), (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
        for k, e in enumerate(eggs): egg_pose(e, (4.0 + 0.3 * k, 11.05 - 0.42 * k, 0), t + 0.12 * k, ph=k * 1.1, hop=0.2, freq=3.4)
        k = ease_out(t / 1.3)
        look(cam, vlerp((0.8, 11.1, 1.3), (1.2, 11.1, 1.3), k), KP + Vector((0, 0.12, -0.42)))
    return 40, up


# ------------------------------------------------------------------ the portal (pixels, not sparks)
def make_portal(view_png, n=84, seed=5):
    rnd = random.Random(seed)
    vm, nz = m_view('portal_view', view_png)
    cy = emis('#3fe9ff', 10.0); mg = emis('#ff46e6', 10.0); wh = emis('#ffffff', 14.0); fl = emis('#dffcff', 16.0, 0.0)
    P = {'disc': ring_mesh('p_disc', vm, 0.0, 1.0), 'rim': ring_mesh('p_rim', cy, 0.985, 1.07), 'nz': nz, 'fl': fl,
         'flash': ring_mesh('p_flash', fl, 0.0, 1.08), 'arcs': [], 'px': []}
    for k, (m, r, a0, a1, sp) in enumerate(((mg, 1.10, 0.2, 1.9, 2.6), (wh, 1.15, 2.6, 3.5, -3.4), (cy, 1.2, 4.0, 5.6, 1.9), (mg, 1.25, 5.9, 6.6, -2.2))):
        P['arcs'].append((ring_mesh('p_arc%d' % k, m, r, r + 0.035, 24, a0, a1), sp))
    cubes = []
    for m in (cy, cy, mg, wh):
        mb = MB(); mb.add('cube', m, TR()); o = mb.obj('p_cube', shadow=False); cubes.append(o.data); bpy.data.objects.remove(o, do_unlink=True)
    for k in range(n):
        o = link(bpy.data.objects.new('p_px%d' % k, cubes[k % 4])); o.visible_shadow = False
        P['px'].append((o, k * math.tau / n + rnd.uniform(-0.05, 0.05), rnd.uniform(0.5, 1.3), rnd.random(), rnd.uniform(0.035, 0.085), rnd.uniform(-0.6, 0.6)))
    P['light'] = point('portal_light', 0, (0.45, 0.9, 1.0), (0, 0, 0), 0.8, shadow=True)
    return P


def portal_pose(P, c, yaw, t, op, rx=0.85, rz=1.25, flash=0.0, burst=0.0):
    """op 0..1 = how open; burst pushes the pixels outward (the pop when it opens)."""
    op = max(op, 1e-4)
    M = Matrix.Translation(c) @ Matrix.Rotation(yaw, 4, 'Z')
    S = Matrix.Diagonal((rx * op, 1, rz * op, 1))
    P['disc'].matrix_world = M @ S
    P['rim'].matrix_world = M @ Matrix.Translation((0, -0.01, 0)) @ S
    P['flash'].matrix_world = M @ Matrix.Translation((0, -0.03, 0)) @ S
    set_alpha(P['fl'], flash)
    P['nz'].inputs['W'].default_value = t * 1.3
    for k, (o, sp) in enumerate(P['arcs']):
        o.matrix_world = M @ Matrix.Translation((0, -0.02 - 0.01 * k, 0)) @ S @ Matrix.Rotation(t * sp, 4, 'Y')
    for (o, a, rate, ph, size, wob) in P['px']:
        u = (t * rate + ph) % 1.0
        r = 1.0 + (0.42 + 1.5 * burst) * u
        ang = a + wob * u
        q = M @ Vector((rx * op * r * math.cos(ang), -0.03 + 0.25 * burst * math.sin(a * 7), rz * op * r * math.sin(ang)))
        s = size * (1 - u) * (0.4 + 0.6 * op) * (1 + 1.2 * burst)
        o.matrix_world = Matrix.Translation(q) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Diagonal((s, s, s, 1))
    P['light'].location = (M @ Vector((0, -0.9, 0.1)))
    P['light'].data.energy = 2600 * op * (1 + 0.16 * math.sin(t * 23) * math.sin(t * 13)) + 9000 * flash


def shot_portal():
    """Crypt Road. A doorway of pixels pops open at the side of the road; the modern gallery shows through it.
    The duck stops, looks, and hops in; the eggs follow."""
    import crypt
    from crypt import P as RP, px, tangent, build_world, party
    Y0 = 14.0
    W = build_world(Y0 + 2); cam = new_cam(26); d, eggs, key = party()
    pt = make_portal(os.path.join(TEX, 'portal_view.png'))
    yp = Y0 + 4.4
    pc = RP(yp, 1.55, 1.5)
    face = Vector((-0.5, -1.0, 0)).normalized(); pyaw = yaw_to(face)
    ys = Y0 + 0.9                                           # where the duck stops
    T_STOP, T_JUMP = 0.30, 0.98
    def up(i, t):
        W['tick'](t)
        op = back_out((t - 0.03) / 0.3, 1.7) if t > 0.03 else 0.0
        burst = math.exp(-max(0, t - 0.05) * 7) if t > 0.05 else 0.0
        fl = 0.9 * math.exp(-max(0, t - 0.05) * 14) if t > 0.05 else 0.0
        end = smooth(1.5, 1.76, t)
        portal_pose(pt, pc, pyaw, t, op * (1 + 0.1 * end), flash=min(1.0, fl + end), burst=burst)
        # duck: walks, skids to a stop, stares at the portal, hops in
        y = min(ys, ys - 3.0 * (T_STOP - t)) if t < T_STOP else ys
        stand = RP(y, 0.15)
        to_p = (pc - stand); to_p.z = 0; to_p.normalize()
        if t < T_STOP:
            duck_walk(d, stand, yaw_to(tangent(y)), t)
        elif t < T_JUMP:
            a = t - T_STOP
            hop = 0.3 * max(0, math.sin(clamp(a / 0.26) * math.pi))
            yaw = lerp(yaw_to(tangent(y)), yaw_to(to_p), back_out(a / 0.2))
            crouch = 1 - 0.2 * smooth(T_JUMP - 0.14, T_JUMP, t) + 0.1 * math.exp(-a * 9) * math.cos(a * 26)
            place(d, stand + Vector((0, 0, hop)), yaw, 0, 0, (1 / math.sqrt(crouch), 1 / math.sqrt(crouch), crouch))
        else:
            a = clamp((t - T_JUMP) / 0.36)
            p = stand.lerp(pc - Vector((0, 0, 0.45)), a) + Vector((0, 0, 0.9 * math.sin(a * math.pi) * (1 - 0.5 * a)))
            s = max(1e-3, 1 - a ** 2.2)
            place(d, p, yaw_to(to_p) + a * 0.6, 0, -0.5 * a, (s, s, s * (1 + 0.25 * math.sin(a * math.pi))))
        for k, e in enumerate(eggs):
            ey = y - 0.9 - 0.6 * k; tj = T_JUMP + 0.14 + 0.13 * k
            if t < tj:
                egg_pose(e, RP(ey, 0.15), t, ph=k * 1.1, hop=0.16 if t < T_STOP else 0.26)
            else:
                a = clamp((t - tj) / 0.3); q0 = RP(ey, 0.15)
                p = q0.lerp(pc - Vector((0, 0, 0.3)), a) + Vector((0, 0, 1.0 * math.sin(a * math.pi) * (1 - 0.5 * a)))
                s = max(1e-3, 1 - a ** 2.2); place(e, p, a * 5, 0, a * 3, (s, s, s))
        key.location = stand + Vector((0.9, -2.2, 2.4))
        k = smooth(0, 1.76, t)
        sh = shake(t, 0.05 * burst)
        cp = Vector((px(Y0 - 4.2) * 0.7 - 0.75, Y0 - 4.4 + 0.8 * k, 2.25 - 0.15 * k)) + sh
        look(cam, cp, (pc.x - 0.75, pc.y - 1.2, 1.12 + 0.1 * k))
    return 53, up


SHOTS = {'armor': shot_armor, 'room': shot_room, 'portal': shot_portal, 'gallery': shot_gallery, 'found': shot_found}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    if name == 'portal': bpy.ops.wm.open_mainfile(filepath=HALL)
    else: bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 16)
    n, up = SHOTS[name]()
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    render_mb(sc, n, up, out, step, only, steps=int(os.environ.get('RD_MB', '4')))
    print("DONE", name, n)
