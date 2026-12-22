# Exploding Duck — "Crypt Road": the game map, remade as a dungeon in the theme of the old DND hall file.
# The stonework is modelled with Forma (forma/crypt_kit.forma -> .glb) and dressed with the hall file's own
# stone textures, columns, banners, torches, braziers and arcane glows.
# Blender -b --disable-autoexec -P crypt.py -- <shot> <scale> <step> <outdir> [samples] [frames]
#   RD_MB=0 turns motion blur off (fast stills).  Shot "view": RD_Y, RD_CAM="x,y,z,tx,ty,tz", RD_LENS.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib, vfx
from vfx import FX, hemi, flat_dir, HIDE

NEST_Y = 65.0
NX = 0.0
JOINTS = [-24 + 12 * k for k in range(7)]       # bridge piers with a column pair: -24 .. 48
DECKS = [-36 + 12 * k for k in range(8)]        # start of each 12 m deck module: -36 .. 48 (road ends in the dais)
NAVE = [-36 + 12 * k for k in range(10)]        # giant piers: -36 .. 72
WARM = (1.0, 0.52, 0.20)


def px(y):
    """Centre line of the road: a slow S that straightens out before the nest."""
    return (2.0 * math.sin(y * 0.105 + 0.4) + 0.7 * math.sin(y * 0.031 + 1.0)) * (1 - smooth(44.0, 58.0, y))
def dpx(y): return (px(y + 0.05) - px(y - 0.05)) / 0.1
def P(y, dx=0.0, z=0.0): return Vector((px(y) + dx, y, z))
def tangent(y): return Vector((dpx(y), 1.0, 0.0)).normalized()
def yaw_at(y): return -math.atan(dpx(y))
NEST = Vector((NX, NEST_Y, 0.56))


# ------------------------------------------------------------------ pieces taken from the hall file
def grab():
    """The hall file is open: copy out the materials and prop meshes the new map reuses."""
    O = bpy.data.objects; G = {}
    def bake(name, world=False, crop=None, shift=None, base=False):
        o = O[name]; me = o.data.copy()
        me.transform(o.matrix_world if world else Matrix.Diagonal((*o.scale, 1)))
        bm = bmesh.new(); bm.from_mesh(me)
        if crop: bmesh.ops.delete(bm, geom=[v for v in bm.verts if not crop(v.co)], context='VERTS')
        if base:
            xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; zs = [v.co.z for v in bm.verts]
            shift = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, min(zs)))
        if shift is not None:
            for v in bm.verts: v.co -= Vector(shift)
        bm.to_mesh(me); bm.free(); me.use_fake_user = True
        return me, shift
    G['column'] = bake('Column.001')[0]              # 4 m tall, front is local -Y
    G['banner'] = bake('Banner')[0]                  # hangs down from its origin, front local -Y
    G['torch'] = bake('Torch_Iron')[0]; G['tflame'] = bake('Torch_Flame')[0]     # bracket sticks out local +X
    for k, n in (('barrel', 'Barrel'), ('chest', 'Chest'), ('crates', 'Crates')): G[k] = bake(n)[0]
    right = lambda co: co.x > 0
    G['brazier'], sh = bake('Gate_Braziers', world=True, crop=right, base=True)
    G['bflame'] = bake('Flames_Brazier', world=True, crop=right, shift=sh)[0]
    G['bcoal'] = bake('Glow_Coals', world=True, crop=right, shift=sh)[0]
    G['seal'] = bake('Glow_DoorSeal', world=True, shift=(0, 4.17, 1.45))[0]      # flat disc in XZ, faces -Y
    for k, n in (('circle', 'Glow_FloorCircle'), ('obelisks', 'Puzzle_Obelisks'), ('gemslit', 'Glow_GemsLit'), ('gemsdark', 'Puzzle_GemsDark')):
        G[k] = bake(n, world=True, shift=(0, 0.30, 0))[0]
    G['bones'] = bake('Prop_Bones', world=True, base=True)[0]
    for n in ('M_Wall', 'M_Floor', 'M_Vault', 'M_Carpet', 'M_CarpetTrim', 'M_Flame', 'M_Props', 'M_PropsMetal',
              'Glow_Arcane', 'Glow_ArcaneFloor', 'Glow_Embers', 'Glow_Teal'):
        m = bpy.data.materials[n]; m.use_fake_user = True; G[n] = m
    return G


# ------------------------------------------------------------------ mesh helpers for the Forma parts
def weld(me, smooth_deg=None):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.to_mesh(me); bm.free()
    a = me.attributes.get('custom_normal')
    if a: me.attributes.remove(a)
    me.polygons.foreach_set('use_smooth', [bool(smooth_deg)] * len(me.polygons))
    if smooth_deg: me.set_sharp_from_angle(angle=math.radians(smooth_deg))
    me.update()


def slice_y(me, ys):
    """Add edge loops across the mesh so a long piece can follow the road's curve."""
    bm = bmesh.new(); bm.from_mesh(me)
    for y in ys:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, 1, 0), clear_inner=False, clear_outer=False)
    bm.to_mesh(me); bm.free(); me.update()


def box_uv(me, T=0.25, cyl=False):
    """Box-project UVs at the hall's texel density (0.25 UV per metre)."""
    uvl = me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='UVMap')
    V = me.vertices; Lp = me.loops
    for p in me.polygons:
        n = p.normal; ax = max(range(3), key=lambda k: abs(n[k]))
        if cyl and abs(n.z) < 0.5:
            a0 = math.atan2(p.center.y, p.center.x); r = math.hypot(p.center.x, p.center.y)
            for li in p.loop_indices:
                co = V[Lp[li].vertex_index].co
                da = (math.atan2(co.y, co.x) - a0 + math.pi) % math.tau - math.pi
                uvl.data[li].uv = ((a0 + da) * r * T, co.z * T)
            continue
        for li in p.loop_indices:
            co = V[Lp[li].vertex_index].co
            uv = (co.y, co.z) if ax == 0 else ((co.x, co.z) if ax == 1 else (co.x, co.y))
            uvl.data[li].uv = (uv[0] * T, uv[1] * T)


def half_width_at(me, z, axis=0):
    r = 0.0
    for e in me.edges:
        a = me.vertices[e.vertices[0]].co; b = me.vertices[e.vertices[1]].co
        if (a.z - z) * (b.z - z) <= 0 and abs(a.z - b.z) > 1e-6:
            u = (z - a.z) / (b.z - a.z); r = max(r, abs(a[axis] + (b[axis] - a[axis]) * u))
    return r


def inst(me, name, pos=(0, 0, 0), yaw=0.0, sc=1.0, shadow=True, color=None, M=None):
    o = link(bpy.data.objects.new(name, me))
    if M is not None: o.matrix_world = M
    else: place(o, pos, yaw, 0, 0, sc)
    o.visible_shadow = shadow
    if color: o.color = color
    return o


# ------------------------------------------------------------------ materials that the hall file does not have
def m_emit(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = (*rgb, 1); em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def m_glass():
    """Stained glass: glowing blue-violet cells with dark leading."""
    m = bpy.data.materials.new('crypt_glass'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; Lk = nt.links.new
    out = N('ShaderNodeOutputMaterial'); em = N('ShaderNodeEmission'); tc = N('ShaderNodeTexCoord')
    v1 = N('ShaderNodeTexVoronoi'); v1.inputs['Scale'].default_value = 1.7
    v2 = N('ShaderNodeTexVoronoi'); v2.feature = 'DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value = 1.7
    Lk(tc.outputs['Object'], v1.inputs['Vector']); Lk(tc.outputs['Object'], v2.inputs['Vector'])
    sp = N('ShaderNodeSeparateColor'); Lk(v1.outputs['Color'], sp.inputs[0])
    cr = N('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.15; e[0].color = (0.05, 0.16, 1.0, 1); e[1].position = 0.85; e[1].color = (0.62, 0.12, 1.0, 1)
    mid = cr.color_ramp.elements.new(0.5); mid.color = (0.08, 0.55, 1.0, 1)
    Lk(sp.outputs[0], cr.inputs[0]); Lk(cr.outputs[0], em.inputs[0])
    mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.012; mr.inputs['From Max'].default_value = 0.05
    mr.inputs['To Min'].default_value = 0.0; mr.inputs['To Max'].default_value = 6.0
    Lk(v2.outputs['Distance'], mr.inputs['Value']); Lk(mr.outputs[0], em.inputs[1]); Lk(em.outputs[0], out.inputs[0])
    return m


def m_crystal():
    """Glowing crystal; the object colour picks teal or violet."""
    m = bpy.data.materials.new('crypt_crystal'); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); oi = nt.nodes.new('ShaderNodeObjectInfo')
    N = nt.nodes.new; Lk = nt.links.new
    lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = 0.35
    mr = N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.35; mr.inputs['To Max'].default_value = 2.2
    Lk(lw.outputs['Facing'], mr.inputs['Value'])
    tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); Lk(tc.outputs['Object'], sp.inputs[0])
    gz = N('ShaderNodeMapRange'); gz.inputs['From Min'].default_value = 0.0; gz.inputs['From Max'].default_value = 1.7
    gz.inputs['To Min'].default_value = 2.2; gz.inputs['To Max'].default_value = 0.3            # glows from the roots
    Lk(sp.outputs['Z'], gz.inputs['Value'])
    geo = N('ShaderNodeNewGeometry'); dt = N('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = (0.55, -0.3, 0.78)
    Lk(geo.outputs['Normal'], dt.inputs[0])
    fc = N('ShaderNodeMapRange'); fc.inputs['From Min'].default_value = -1.0; fc.inputs['To Min'].default_value = 0.45; fc.inputs['To Max'].default_value = 1.5
    Lk(dt.outputs['Value'], fc.inputs['Value'])
    m1 = N('ShaderNodeMath'); m1.operation = 'MULTIPLY'; Lk(mr.outputs[0], m1.inputs[0]); Lk(gz.outputs[0], m1.inputs[1])
    m2 = N('ShaderNodeMath'); m2.operation = 'MULTIPLY'; Lk(m1.outputs[0], m2.inputs[0]); Lk(fc.outputs[0], m2.inputs[1])
    Lk(oi.outputs['Color'], b.inputs['Base Color']); Lk(oi.outputs['Color'], b.inputs['Emission Color'])
    Lk(m2.outputs[0], b.inputs['Emission Strength'])
    b.inputs['Roughness'].default_value = 0.18; b.inputs['Specular IOR Level'].default_value = 0.8
    return m


def m_abyss():
    """The floor of the abyss: veins of arcane light under the mist."""
    m = bpy.data.materials.new('crypt_abyss'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; Lk = nt.links.new
    out = N('ShaderNodeOutputMaterial'); em = N('ShaderNodeEmission'); tc = N('ShaderNodeTexCoord')
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.07; nz.inputs['Detail'].default_value = 7.0
    nz.inputs['Roughness'].default_value = 0.62; nz.inputs['Distortion'].default_value = 1.6
    Lk(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.44; e[0].color = (0.0, 0.0, 0.0, 1); e[1].position = 0.72; e[1].color = (0.15, 0.75, 1.0, 1)
    mid = cr.color_ramp.elements.new(0.56); mid.color = (0.34, 0.06, 0.95, 1)
    Lk(nz.outputs[0], cr.inputs[0]); Lk(cr.outputs[0], em.inputs[0]); em.inputs[1].default_value = 5.0
    Lk(em.outputs[0], out.inputs[0])
    return m


def m_carpet():
    """Worn crimson runner (the hall's carpet colour, with a woven pattern so it is not a flat stripe)."""
    m = bpy.data.materials.new('crypt_carpet'); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; Lk = nt.links.new
    uv = N('ShaderNodeUVMap'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (5.8, 23.2, 1)
    ck = N('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 2.0
    ck.inputs['Color1'].default_value = (0.105, 0.007, 0.02, 1); ck.inputs['Color2'].default_value = (0.075, 0.005, 0.016, 1)
    mp2 = N('ShaderNodeMapping'); mp2.inputs['Rotation'].default_value = (0, 0, math.radians(45))
    Lk(uv.outputs[0], mp.inputs[0]); Lk(mp.outputs[0], mp2.inputs[0]); Lk(mp2.outputs[0], ck.inputs['Vector'])
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.0; nz.inputs['Detail'].default_value = 5.0
    Lk(uv.outputs[0], nz.inputs['Vector'])
    mx = N('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 0.75
    cr = N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.3; cr.color_ramp.elements[0].color = (0.45, 0.45, 0.45, 1)
    cr.color_ramp.elements[1].position = 0.7; cr.color_ramp.elements[1].color = (1.25, 1.25, 1.25, 1)
    Lk(nz.outputs[0], cr.inputs[0]); Lk(ck.outputs['Color'], mx.inputs[1]); Lk(cr.outputs[0], mx.inputs[2]); Lk(mx.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.95; b.inputs['Specular IOR Level'].default_value = 0.1
    return m


def m_fog(d_hi=float(os.environ.get('RD_FOG', '0.0022')), d_lo=0.02, z_lo=-21.0, z_hi=-5.0):
    """Dungeon haze: thin up in the nave, thick mist down in the abyss."""
    m = bpy.data.materials.new('crypt_fog'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; Lk = nt.links.new
    out = N('ShaderNodeOutputMaterial'); vs = N('ShaderNodeVolumeScatter')
    vs.inputs['Color'].default_value = (0.6, 0.68, 1.0, 1)
    try: vs.inputs['Anisotropy'].default_value = 0.45
    except Exception as e: print("fog aniso", e)
    geo = N('ShaderNodeNewGeometry'); sp = N('ShaderNodeSeparateXYZ'); mr = N('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = z_lo; mr.inputs['From Max'].default_value = z_hi
    mr.inputs['To Min'].default_value = d_lo; mr.inputs['To Max'].default_value = d_hi
    Lk(geo.outputs['Position'], sp.inputs[0]); Lk(sp.outputs['Z'], mr.inputs['Value']); Lk(mr.outputs[0], vs.inputs['Density'])
    Lk(vs.outputs[0], out.inputs['Volume'])
    return m


def eevee_setup(sc):
    ee = sc.eevee
    tile = '8' if sc.render.resolution_percentage >= 70 else '4'
    for k, v in (('use_volume_custom_range', True), ('volumetric_start', 0.3), ('volumetric_end', 170.0), ('volumetric_tile_size', tile),
                 ('volumetric_samples', 128), ('volumetric_sample_distribution', 0.9), ('use_volumetric_shadows', True),
                 ('volumetric_shadow_samples', 16), ('volumetric_ray_depth', 16), ('use_shadows', True)):
        try: setattr(ee, k, v)
        except Exception as e: print("EEVEE", k, e)


def bloom(sc, strength=0.55, size=0.45, threshold=1.6):
    """Soft glow around everything bright (flames, runes, blasts), done in the compositor."""
    try:
        tree = bpy.data.node_groups.new('CryptComp', 'CompositorNodeTree')
        sc.compositing_node_group = tree
        rl = tree.nodes.new('CompositorNodeRLayers'); gl = tree.nodes.new('CompositorNodeGlare'); out = tree.nodes.new('NodeGroupOutput')
        tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        for k, v in (('Type', 'Bloom'), ('Quality', 'High'), ('Threshold', threshold), ('Strength', strength), ('Size', size), ('Saturation', 1.0), ('Smoothness', 0.4)):
            try: gl.inputs[k].default_value = v
            except Exception as e: print("GLARE input", k, e, [i.name for i in gl.inputs])
        tree.links.new(rl.outputs['Image'], gl.inputs['Image']); tree.links.new(gl.outputs['Image'], out.inputs[0])
        sc.render.use_compositing = True
    except Exception as e:
        print("BLOOM off:", e)


# ------------------------------------------------------------------ the map
def build_world(focus_y=20.0):
    sc = bpy.context.scene
    G = grab()
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    sky('#070a1e', '#15113a', float(os.environ.get('RD_SKY', '0.18')))
    eevee_setup(sc)
    sc.view_settings.exposure = float(os.environ.get('RD_EXP', '0'))
    if os.environ.get('RD_BLOOM', '1') != '0': bloom(sc)
    kit = forma_kit(os.path.join(lib.HERE, 'forma', 'crypt_kit.forma'))
    iron = mat('crypt_iron', '#17171c', rough=0.45, spec=0.6, fog=False)
    next(n for n in iron.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Metallic'].default_value = 0.9
    MM = {'stone': G['M_Wall'], 'floor': G['M_Floor'], 'glass': m_glass(), 'crystal': m_crystal(), 'iron': iron,
          'flame': m_emit('crypt_lamp', (1.0, 0.55, 0.16), 14.0)}
    SMOOTH = {'gpier': 40, 'stump': 40, 'dais': 30, 'dais_top': 30, 'lantern': 40, 'lantern_glow': 80, 'chain': 60}
    K = {}
    for name, (me, mn) in kit.items():
        weld(me, SMOOTH.get(name))
        if name in ('deck', 'deck_floor'): slice_y(me, [1.5 * k for k in range(1, 8)])
        if mn in ('stone', 'floor'): box_uv(me, cyl=name.startswith('dais'))
        me.materials.clear(); me.materials.append(MM[mn]); K[name] = me
    flames = []        # (light, base energy)
    flick = []         # (object, matrix, pivot) for the flame meshes
    def warm(name, e, pos, radius=0.25, col=WARM):
        l = point(name, e, col, pos, radius, False); flames.append((l, e)); return l

    # --- the road: deck modules and piers follow the centre line
    def bent(me, y0):
        m2 = me.copy()
        for v in m2.vertices: v.co.x += px(v.co.y + y0)
        m2.update(); return m2
    for y0 in DECKS:
        inst(bent(K['deck'], y0), 'deck', (0, y0, 0)); inst(bent(K['deck_floor'], y0), 'deck_floor', (0, y0, 0))
    for yj in JOINTS:
        inst(bent(K['pier'], yj), 'pier', (0, yj, 0))
    ub = UB(); cw = 0.70; tw = 0.07; zc = 0.012; carpet = m_carpet()
    for k in range(-29, 59):
        a, b = float(k), float(k + 1); xa, xb = px(a), px(b)
        for m, l0, l1 in ((carpet, -cw, cw), (G['M_CarpetTrim'], -cw - tw, -cw), (G['M_CarpetTrim'], cw, cw + tw)):
            ub.poly(m, [(xa + l0, a, zc), (xa + l1, a, zc), (xb + l1, b, zc), (xb + l0, b, zc)], [(l0, a * 0.25), (l1, a * 0.25), (l1, b * 0.25), (l0, b * 0.25)])
    ub.obj('carpet', shadow=False)

    # --- hall columns on the pier bays, each with a banner on its road face and a torch on both road-wise sides
    hw = half_width_at(G['column'], 1.8, 0)
    for yj in JOINTS:
        for sx in (-1, 1):
            base = Vector((px(yj) + sx * 3.75, yj, 0.53)); yaw = -sx * math.pi / 2 + yaw_at(yj)
            M = Matrix.Translation(base) @ Matrix.Rotation(yaw, 4, 'Z')
            inst(G['column'], 'Column', M=M)
            inst(G['banner'], 'Banner', M=M @ Matrix.Translation((0, -0.31, 3.30)), shadow=False)
            for s in (-1, 1):
                Mt = M @ Matrix.Translation((s * hw, 0, 1.75)) @ Matrix.Rotation(0 if s > 0 else math.pi, 4, 'Z')
                inst(G['torch'], 'Torch', M=Mt, shadow=False)
                f = inst(G['tflame'], 'TorchFlame', M=Mt, shadow=False); flick.append((f, Mt.copy(), Vector((0.21, -0.01, 0.32))))
            warm('TorchL', float(os.environ.get('RD_TORCH', '350')), (px(yj) + sx * 2.9, yj, 2.3))

    # --- braziers (the hall's own) standing on the road, alternating sides at mid-span
    brz = []
    for k, y0 in enumerate(DECKS[1:]):
        yb = y0 + 6.0; sx = 1 if k % 2 == 0 else -1; p = P(yb, sx * 2.02); yw = 1.3 * k
        M = Matrix.Translation(p) @ Matrix.Rotation(yw, 4, 'Z')
        inst(G['brazier'], 'Brazier', M=M); inst(G['bcoal'], 'Coals', M=M, shadow=False)
        f = inst(G['bflame'], 'BrazierFlame', M=M, shadow=False); flick.append((f, M.copy(), Vector((0, 0, 0.9))))
        warm('BrazierL', float(os.environ.get('RD_BRZ', '300')), p + Vector((-sx * 0.25, 0, 1.55)), 0.3, (1.0, 0.45, 0.15)); brz.append((yb, sx))

    # --- the nave: giant piers, arcade walls with stained glass, ribs, roof, end walls
    for yj in NAVE:
        for sx in (-1, 1):
            inst(K['gpier'], 'gpier', (sx * 13, yj, 0), 0 if sx > 0 else math.pi)
            inst(K['gpier'], 'gpier_far', (sx * 27, yj, 0), 0 if sx > 0 else math.pi)
        inst(K['grib'], 'grib', (0, yj, 0))
    for y0 in NAVE[:-1]:
        inst(K['gwall'], 'gwall', (13, y0, 0)); inst(K['gglass'], 'gglass', (13, y0, 0), shadow=False)
        inst(K['gwall'], 'gwall', (-13, y0 + 12, 0), math.pi); inst(K['gglass'], 'gglass', (-13, y0 + 12, 0), math.pi, shadow=False)
    ub = UB(); T = 0.25; ya, yb2 = -32.0, 73.2; zr = 42.6; xw = 13.85; sl = math.hypot(xw, zr - 30)
    for sx in (-1, 1):
        ub.poly(G['M_Vault'], [(sx * xw, ya, 30), (sx * xw, yb2, 30), (0, yb2, zr), (0, ya, zr)], [(ya * T, 0), (yb2 * T, 0), (yb2 * T, sl * T), (ya * T, sl * T)])
    for yy in (72.0, -31.0):
        ub.poly(G['M_Wall'], [(-xw, yy, 30), (xw, yy, 30), (0, yy, zr)], [(-xw * T, 30 * T), (xw * T, 30 * T), (0, zr * T)])
    ub.obj('roof')
    inst(K['gate'], 'gate', (0, 72, 0)); inst(K['gate'], 'gate_in', (0, -31, 0), math.pi)
    seal = inst(G['seal'], 'seal', shadow=False); place(seal, (0, 72.27, 8.8), 0, 0, 0, 5.2)
    seal_l = point('SealL', 5200, (0.62, 0.32, 1.0), (0, 70.2, 8.8), 2.0, False)

    # --- lanterns: big ones hanging in every arcade arch, chandeliers high over the road
    def lantern(pos, s, e):
        inst(K['lantern'], 'lantern', pos, 0.4, s, shadow=False); inst(K['lantern_glow'], 'lantern_glow', pos, 0, s, shadow=False)
        inst(K['chain'], 'chain', Vector(pos) + Vector((0, 0, 1.2 * s)), 0, s, shadow=False)
        if e: warm('LanternL', e, Vector(pos) + Vector((0, 0, 0.4 * s)), 0.3 * s, (1.0, 0.6, 0.25))
    for y0 in NAVE[:-1]:
        for sx in (-1, 1): lantern((sx * 12.4, y0 + 6, 8.0), 2.8, float(os.environ.get('RD_LAN', '800')))
    for yj in JOINTS: lantern((px(yj), yj, 10.5), 2.2, float(os.environ.get('RD_LAN2', '450')))

    # --- the nest dais under the sealed gate
    inst(K['dais'], 'dais', (0, NEST_Y, 0)); inst(K['dais_top'], 'dais_top', (0, NEST_Y, 0))
    for k in ('circle', 'obelisks', 'gemslit', 'gemsdark'):
        o = inst(G[k], k, shadow=(k == 'obelisks')); place(o, (0, NEST_Y, 0.572 if k == 'circle' else 0.56), math.radians(30), 0, 0, 1.95)
    for sx in (-1, 1):
        p = Vector((sx * 3.3, NEST_Y + 1.6, 0.56)); M = Matrix.Translation(p) @ Matrix.Diagonal((1.7, 1.7, 1.7, 1))
        inst(G['brazier'], 'Brazier', M=M); inst(G['bcoal'], 'Coals', M=M, shadow=False)
        f = inst(G['bflame'], 'BrazierFlame', M=M, shadow=False); flick.append((f, M.copy(), Vector((0, 0, 0.9))))
        warm('NestBrazierL', 700, p + Vector((-sx * 0.4, -0.3, 2.6)), 0.4, (1.0, 0.45, 0.15))
    rnd = random.Random(3)
    nb = MB(); twig = [mat('twig0', '#8b5e34', fog=False), mat('twig1', '#a9753f', fog=False), mat('twig2', '#6f4826', fog=False)]
    straw = mat('straw', '#f0d27a', fog=False, emit=0.15)
    nb.add('disc', straw, TR((0, 0, 0.1)), r=0.95, seg=14)
    for k in range(64):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0.85, 1.25); z = rnd.uniform(0.06, 0.5)
        nb.add('cube', twig[k % 3], TR((rr * math.cos(a), rr * math.sin(a), z), (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), a + math.pi / 2 + rnd.uniform(-0.5, 0.5)), (rnd.uniform(0.5, 0.95), 0.085, 0.085)))
    nest = nb.obj('nest'); nest.location = NEST
    sd = bpy.data.lights.new('NestShaft', 'SPOT'); shaft = link(bpy.data.objects.new('NestShaft', sd))
    sd.energy = 90000; sd.color = (1.0, 0.84, 0.48); sd.spot_size = math.radians(11); sd.spot_blend = 0.55; sd.shadow_soft_size = 0.6
    shaft.location = (0, NEST_Y, 40.5)
    db = MB(); dm = emis('#ffd21f', 1.6)
    db.add('cone', dm, TR((0, 0, 0.3)), seg=4, r1=0.36, d=0.6); db.add('cone', dm, TR((0, 0, -0.3), (math.pi, 0, 0)), seg=4, r1=0.36, d=0.6)
    marker = db.obj('marker', shadow=False)

    # --- clutter along the parapets (the middle of the road stays clear)
    rnd = random.Random(7); y = -23.0; side = 1; glows = []
    TEAL = (0.08, 0.95, 0.72, 1); VIO = (0.55, 0.16, 1.0, 1)
    while y < 56.5:
        y += rnd.uniform(1.7, 3.3); side = -side if rnd.random() < 0.72 else side
        if any(abs(y - by) < 1.4 and bs == side for by, bs in brz): continue
        r = rnd.random(); yw = rnd.uniform(0, 6.28)
        if r < 0.32:
            for q in range(rnd.randrange(2, 5)):
                inst(K['rub%d' % rnd.randrange(1, 4)], 'rubble', P(y + rnd.uniform(-0.6, 0.6), side * rnd.uniform(1.75, 2.3)), rnd.uniform(0, 6.28), rnd.uniform(0.7, 1.5))
        elif r < 0.40: inst(K['stump'], 'stump', P(y, side * 2.12), yw, rnd.uniform(0.42, 0.6))
        elif r < 0.62:
            c = TEAL if rnd.random() < 0.6 else VIO; s = rnd.uniform(0.42, 0.75); p = P(y, side * 2.08)
            inst(K['crystals'], 'crystals', p, yw, s, shadow=False, color=c)
            glows.append(point('CrystalL', 70, c[:3], p + Vector((-side * 0.35, 0, 0.6)), 0.3, False))
        elif r < 0.76:
            inst(G['barrel'], 'Barrel', P(y, side * 2.08), yw)
            if rnd.random() < 0.5: inst(G['barrel'], 'Barrel', P(y + 0.8, side * 2.12), yw + 1)
        elif r < 0.88: inst(G['crates'], 'Crates', P(y, side * 2.1), yw)
        elif r < 0.94: inst(G['chest'], 'Chest', P(y, side * 2.0), -side * math.pi / 2 + rnd.uniform(-0.3, 0.3))
        else: inst(G['bones'], 'Bones', P(y, side * 1.5), yw, 1.6, shadow=False)

    # --- the abyss: glowing floor, giant crystals in the mist, violet light from below
    me = bpy.data.meshes.new('abyss'); me.from_pydata([(-80, -90, 0), (80, -90, 0), (80, 130, 0), (-80, 130, 0)], [], [(0, 1, 2, 3)])
    me.materials.append(m_abyss()); inst(me, 'abyss', (0, 0, -21.9), shadow=False)
    rnd = random.Random(21)
    for k in range(14):
        yy = -24 + k * 6.6 + rnd.uniform(-2, 2); sx = 1 if k % 2 else -1; xx = px(yy) + sx * rnd.uniform(5.0, 10.5); s = rnd.uniform(6.0, 10.5)
        c = TEAL if k % 3 else VIO
        inst(K['crystals'], 'abyss_crystals', (xx, yy, -22.0), rnd.uniform(0, 6.28), s, shadow=False, color=c)
        point('AbyssCrystalL', 5000, c[:3], (xx, yy, -22 + 1.25 * s), 2.0, False)
    for k, yy in enumerate((-18, 6, 30, 54)):
        point('AbyssL', 14000, (0.46, 0.2, 1.0), (px(yy) + (7.5 if k % 2 else -7.5), yy, -13.5), 3.0, False)

    # --- haze and moonlight
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); me = bpy.data.meshes.new('fogbox'); bm.to_mesh(me); bm.free()
    me.materials.append(m_fog()); fo = inst(me, 'Fog', shadow=False); fo.matrix_world = TR((0, 20, 12), (0, 0, 0), (72, 150, 68))
    md = bpy.data.lights.new('Moon', 'SUN'); moon = link(bpy.data.objects.new('Moon', md))
    md.energy = float(os.environ.get('RD_MOON', '12')); md.color = (0.50, 0.66, 1.0); md.angle = math.radians(1.5)
    moon.rotation_euler = Vector((-0.80, 0.42, -0.62)).normalized().to_track_quat('-Z', 'Y').to_euler()

    # only the flames near the action cast shadows
    for l, e in flames:
        l.data.use_shadow = abs(l.location.y - focus_y) < 15 and l.location.z < 5
    def tick(t):
        for j, (l, e) in enumerate(flames):
            l.data.energy = e * (1 + 0.13 * math.sin(t * 31 + j * 2.3) * math.sin(t * 17 + j) + 0.05 * math.sin(t * 53 + j * 1.3))
        for j, (o, M, pv) in enumerate(flick):
            sz = 1 + 0.16 * math.sin(t * 23 + j * 1.7) + 0.08 * math.sin(t * 41 + j * 0.6); sxy = 1 + 0.07 * math.sin(t * 29 + j)
            o.matrix_world = M @ Matrix.Translation(pv) @ Matrix.Diagonal((sxy, sxy, sz, 1)) @ Matrix.Translation(-pv)
        seal_l.data.energy = 5200 * (1 + 0.14 * math.sin(t * 5.5))
    return {'nest': nest, 'marker': marker, 'tick': tick, 'G': G, 'K': K, 'moon': moon, 'shaft': shaft, 'seal_l': seal_l, 'flames': flames}


def marker_pose(W, t, cam, tx=None, size=1.0, h=2.6, tsize=1.0):
    p = NEST + Vector((0, 0, h + 0.18 * size * math.sin(t * 5)))
    place(W['marker'], p, t * 3.0, 0, 0, size)
    if tx: bill(tx, p + Vector((0, 0, 0.95 * size * tsize + 0.2 * size)), cam, size * tsize)


def party(n=3):
    d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(n)]
    key = point('duckkey', 170, (1.0, 0.94, 0.84), (0, 0, 0), 0.7)
    return d, eggs, key


def lit_slime(name, hexc, kind='slime', glow=0.6):
    """The same slime as before, but its body glows so it reads in the dark."""
    o = make_slime(name, hexc, kind)
    for m in o.data.materials:
        if m.name.startswith(name + '_b'):
            b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
            b.inputs['Emission Color'].default_value = (*srgb(hexc), 1); b.inputs['Emission Strength'].default_value = glow
    return o


# ------------------------------------------------------------------ shots
def shot_view():
    yv = float(os.environ.get('RD_Y', '14')); W = build_world(yv); cam = new_cam(float(os.environ.get('RD_LENS', '24'))); d, eggs, key = party()
    c = [float(x) for x in os.environ['RD_CAM'].split(',')] if os.environ.get('RD_CAM') else None
    if os.environ.get('RD_ONLY') is not None:
        keep = [k for k in os.environ['RD_ONLY'].split(',') if k]
        for o in bpy.data.objects:
            if o.type == 'LIGHT': o.hide_render = not any(o.name.startswith(k) for k in keep)
    def up(i, t):
        W['tick'](t); p = P(yv)
        duck_walk(d, p, yaw_to(tangent(yv)), t)
        for k, e in enumerate(eggs): egg_pose(e, P(yv - 0.9 - 0.6 * k), t, ph=k * 1.1)
        key.location = p + Vector((0.9, -2.2, 2.4))
        if c: look(cam, c[:3], c[3:6])
        else: look(cam, (px(yv - 4.5) * 0.7 + 0.3, yv - 5.2, 2.6), (px(yv + 2.8), yv + 2.8, -0.31))
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 1, up


def shot_walk():
    W = build_world(14); cam = new_cam(24); d, eggs, key = party()
    sl = [(lit_slime('s0', '#a45cff'), 1.6, 23.0, 0.0), (lit_slime('s1', '#ff5c7a', 'spike'), -1.7, 28.0, 1.2),
          (lit_slime('s2', '#4fd6ff'), 0.9, 36.0, 0.6)]
    bars = [make_bar() for _ in sl]
    tx = text('NEST', '#ffd21f', 1.0)
    def up(i, t):
        W['tick'](t)
        y = 8 + 3.0 * t
        p = P(y)
        duck_walk(d, p, yaw_to(tangent(y)), t)
        for k, e in enumerate(eggs): egg_pose(e, P(y - 0.9 - 0.6 * k), t, ph=k * 1.1)
        key.location = p + Vector((0.9, -2.2, 2.4))
        look(cam, (px(y - 4.5) * 0.7 + 0.3, y - 5.2, 2.6), (px(y + 2.8), y + 2.8, -0.31))
        for (o, dx, yy, ph), b in zip(sl, bars):
            q = P(yy, dx); z = slime_pose(o, q, yaw_to((p - q).normalized()), t, ph=ph)
            bar(b, q + Vector((0, 0, 1.3 + z)), 1.0, cam)
        marker_pose(W, t, cam, tx, size=2.2, h=5.0)
    return 43, up


def shot_explode():
    W = build_world(22); cam = new_cam(26); d, eggs, key = party()
    C = P(22.0); O = C + Vector((0, 0, 0.75))
    cols = ['#a45cff', '#ff5c7a', '#4fd6ff', '#a45cff', '#ffa23d', '#4fd6ff', '#ff5c7a', '#ffa23d']
    kinds = ['slime', 'spike', 'slime', 'slime', 'slime', 'slime', 'spike', 'slime']
    N = 8
    sl = [lit_slime('s%d' % k, cols[k], kinds[k]) for k in range(N)]; bars = [make_bar() for _ in range(N)]
    dmg = [text('-99', '#ffe14a', 0.42) for _ in range(N)]
    te = 10 / 30.0
    fx = FX(cam)
    up_dir = lambda r: hemi(r, 0.0)
    along = lambda r: (lambda a: Vector((0.45 * math.sin(a), math.copysign(1, math.cos(a)) * (0.5 + abs(math.cos(a))), r.uniform(0.5, 1.4))).normalized())(r.uniform(0, math.tau))
    side = lambda r: (lambda s: Vector((s * r.uniform(0.7, 1.0), r.uniform(-0.5, 0.5), r.uniform(0.5, 1.3))).normalized())(r.choice((-1, 1)))
    # hot core -> rolling orange fire -> dark smoke, a dust skirt along the floor, sparks, two shock rings
    fx.puffs(te, 9, O, up_dir, (2, 6), drag=7.0, rise=1.2, size=(0.35, 0.95), life=(0.22, 0.36), c0=(1, 0.62, 0.12), cmid=(1, 0.32, 0.02),
             c1=(0.9, 0.13, 0.0), glow=(5.5, 2.6), alpha=0.95, seed=11, glow_t=0.7)
    fx.puffs(te + 0.01, 16, O, up_dir, (4, 10), drag=6.0, rise=1.9, size=(0.3, 1.2), life=(0.42, 0.72), c0=(1, 0.36, 0.03), cmid=(0.95, 0.15, 0.0),
             c1=(0.05, 0.04, 0.045), glow=(4.2, 0), alpha=0.95, seed=1, glow_t=0.42)
    fx.puffs(te + 0.02, 14, C + Vector((0, 0, 0.22)), lambda r: flat_dir(r, 0.08), (5, 11), drag=5.0, rise=0.45, size=(0.22, 0.85), life=(0.45, 0.85),
             c0=(0.55, 0.46, 0.4), c1=(0.2, 0.19, 0.22), glow=(0.5, 0), alpha=0.6, seed=5)
    fx.puffs(te + 0.08, 9, O + Vector((0, 0, 0.5)), lambda r: hemi(r, 0.6, 0.5), (2, 5), drag=3.0, rise=2.9, size=(0.5, 1.6), life=(0.65, 0.88),
             c0=(0.45, 0.16, 0.04), c1=(0.045, 0.04, 0.045), glow=(2.2, 0), alpha=0.8, seed=9, glow_t=0.3)
    fx.sparks(te, 80, O, lambda r: hemi(r, 0.05), (7, 22), g=12, drag=1.6, life=(0.35, 0.85), c=(1, 0.5, 0.1), glow=38, width=0.03, stretch=0.035, seed=2)
    fx.sparks(te, 30, O, lambda r: hemi(r, 0.3), (3, 9), g=6, drag=2.5, life=(0.6, 0.9), c=(1, 0.8, 0.4), glow=24, width=0.02, stretch=0.02, seed=6)
    fx.ring(te, C + Vector((0, 0, 0.09)), 0.4, 2.35, 0.3, c=(1, 0.7, 0.32), glow=8.0)
    fx.ring(te, O, 0.5, 6.5, 0.3, c=(1, 0.8, 0.6), glow=2.4, billboard=True, thin=True)
    fx.glow(O, lambda t: 0.0 if t < te else 4.2 * math.exp(-(t - te) * 14), c=(1, 0.74, 0.4), glowfn=lambda t: 11 * math.exp(-(t - te) * 10), star=True, seed=3)
    fx.glow(O, lambda t: 0.6 + 1.2 * clamp(t / te) ** 2 if t < te else 6.0 * math.exp(-(t - te) * 8), c=(1, 0.42, 0.08),
            glowfn=lambda t: 1.2 * clamp(t / te) ** 2 if t < te else 4.5 * math.exp(-(t - te) * 8))
    fx.flash(te, O + Vector((0, 0, 0.5)), 1800, c=(1, 0.5, 0.16), decay=9.0, radius=0.7, pre=lambda t: 260 * clamp(t / te) ** 2 * (1 + 0.3 * math.sin(t * 90)), shadow=True)
    stone = W['G']['M_Wall']
    fx.debris(te, 12, C, stone, along, (4, 10), size=(0.06, 0.2), floor=0.0, seed=3, life=1.2)
    fx.debris(te, 10, C, stone, side, (5, 11), size=(0.06, 0.2), floor=-30.0, seed=8, life=1.2)
    dark, hot = vfx.make_cracks(seed=4, R=2.25, n=8, w0=0.07)
    scm = emis('#0a0807', 1.0, 0.0); b = MB(); b.add('disc', scm, Matrix.Identity(4), r=1.0, seg=28); scorch = b.obj('scorch', False, False)
    cbase = C + Vector((2.0, -5.2, 3.9)); ctgt = C + Vector((0, 0.5, 0.8))
    dyaw = yaw_to(Vector((2.0, -5.2, 0)).normalized())
    def up(i, t):
        W['tick'](t)
        tau = t - te
        k0 = clamp(t / te)
        sh = shake(t, 0.03 * k0) if tau < 0 else shake(t, 0.33 * math.exp(-tau * 4.5))
        look(cam, vlerp(cbase, cbase + (ctgt - cbase) * 0.1, k0) + sh, ctgt + sh * 0.6)
        key.location = C + Vector((1.2, -2.4, 2.6))
        if tau < 0:
            s = 1 + 0.42 * k0 * k0 + 0.03 * math.sin(t * 90)
            place(d, C + Vector((0.03 * math.sin(t * 120), 0, 0)), dyaw, 0.05 * math.sin(t * 80), 0, (s, s, s * (1 - 0.06 * k0)))
        else:
            w = math.exp(-tau * 6) * math.cos(tau * 26)
            place(d, C + Vector((0, 0, 0.9 * math.sin(clamp(tau / 0.42) * math.pi))), dyaw, 0, 0, (1 - 0.22 * w, 1 - 0.22 * w, 1 + 0.4 * w))
        for k in range(N):
            a = k * math.tau / N + 0.35; dr = Vector((math.cos(a), math.sin(a), 0))
            if tau < 0:
                q = C + Vector((dr.x * lerp(2.0, 1.45, k0), dr.y * lerp(3.7, 1.75, k0), 0))
                z = slime_pose(sl[k], q, yaw_to((q - C).normalized() * -1), t, freq=4.2, hop=0.3, ph=k * 0.9)
                bar(bars[k], q + Vector((0, 0, 1.3 + z)), 1.0, cam)
                bill(dmg[k], q, cam, 0.0)
            else:
                q0 = C + Vector((dr.x * 1.45, dr.y * 1.75, 0))
                q = q0 + dr * (11 * (1 - math.exp(-tau * 3.2))) + Vector((0, 0, 0.4 + 8.5 * tau - 9.0 * tau * tau))
                s = max(0.05, 1 - 0.55 * tau)
                place(sl[k], q, yaw_to(-dr) + tau * (9 + k), tau * 7 * (1 if k % 2 else -1), tau * 11, s)
                bar(bars[k], q + Vector((0, 0, 1.2)), max(0.0, 1 - tau * 9), cam, show=tau < 0.14)
                bill(dmg[k], q0 + Vector((0, 0, 1.2 + 2.3 * ease_out(tau / 0.55))), cam, back_out(tau / 0.12) * (1.0 + 0.15 * (k % 3)), 1 - smooth(0.45, 0.75, tau))
        for k, e in enumerate(eggs):
            base = C + Vector((-0.75 + 0.75 * k, 3.1 + 0.25 * (k % 2), 0))
            if tau < 0: egg_pose(e, base, t, ph=k * 1.1, hop=0.05, freq=7)
            else:
                push = 1.5 * ease_out(tau / 0.45); q = base + Vector((0.2 * (k - 1) * push, push, 0)); q.z = 0.5 * math.sin(clamp(tau / 0.45) * math.pi)
                place(e, q, tau * 6 * (k - 1.2), 0.5 * math.sin(tau * 14) * math.exp(-tau * 3), -0.9 * math.exp(-tau * 4), 1.0)
        fx.update(t)
        if tau < 0:
            for o in (dark, hot, scorch): o.matrix_world = HIDE
        else:
            g = ease_out(tau / 0.08)
            place(scorch, C + Vector((0, 0, 0.016)), 0, 0, 0, (1.9 * g, 1.9 * g, 1)); set_alpha(scm, 0.6 * smooth(0.0, 0.08, tau))
            dark.matrix_world = Matrix.Translation(C + Vector((0, 0, 0.022))) @ Matrix.Diagonal((g, g, 1, 1))
            hot.matrix_world = Matrix.Translation(C + Vector((0, 0, 0.027))) @ Matrix.Diagonal((g, g, 1, 1))
            vfx.col(hot, (1, 0.34, 0.05), 1.0, 14 * math.exp(-tau * 2.6))
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 37, up


def shot_path():
    W = build_world(30); cam = new_cam(30); d, eggs, key = party()
    tx = text('NEST  40m', '#ffd21f', 1.0)
    sl = [(lit_slime('s0', '#a45cff'), 1.6, 38.0, 0.0), (lit_slime('s1', '#ff5c7a', 'spike'), -1.7, 44.0, 1.2),
          (lit_slime('s2', '#4fd6ff'), 1.5, 50.0, 0.6), (lit_slime('s3', '#ffa23d'), -1.2, 55.5, 2.0)]
    bars = [make_bar() for _ in sl]
    def up(i, t):
        W['tick'](t)
        y = 25 + 3.0 * t
        p = P(y)
        duck_walk(d, p, yaw_to(tangent(y)), t)
        for k, e in enumerate(eggs): egg_pose(e, P(y - 0.9 - 0.6 * k), t, ph=k * 1.1)
        key.location = p + Vector((0.9, -2.2, 2.4))
        k = ease_out(t / 1.0)
        cp = Vector((px(y - 5) * 0.6 + 0.3 - 0.4 * k, y - 5.2 - 3.8 * k, 2.6 + 6.0 * k))
        pit = math.radians(lerp(20, 27, k)); xo = lerp(px(y + 2.8), lerp(px(y + 8), NX, 0.35), k)
        look(cam, cp, (xo, cp.y + 10 * math.cos(pit), cp.z - 10 * math.sin(pit)))
        for (o, dx, yy, ph), b in zip(sl, bars):
            q = P(yy, dx); z = slime_pose(o, q, yaw_to((p - q).normalized()), t, ph=ph)
            bar(b, q + Vector((0, 0, 1.3 + z)), 1.0, cam, w=1.1, h=0.16)
        marker_pose(W, t, cam, tx, size=lerp(2.0, 2.8, k), h=5.0, tsize=0.8)
    return 35, up


def shot_nest():
    W = build_world(62); cam = new_cam(32)
    ghosts = [make_egg('ghost%d' % i, ghost=True) for i in range(3)]
    fx = FX(cam)
    for j in range(14):
        an = j * 2.4; r = 0.75 + 0.35 * ((j * 7) % 5) / 4
        pos = lambda t, j=j, an=an, r=r: NEST + Vector((r * math.cos(an + 0.5 * t), r * math.sin(an + 0.5 * t), 0.3 + 2.8 * ((t * 0.9 + j * 0.137) % 1.0)))
        fx.glow(pos, lambda t, j=j: 0.26 * math.sin(((t * 0.9 + j * 0.137) % 1.0) * math.pi), c=(1, 0.9, 0.5), glowfn=lambda t: 9.0, star=True, spin=3.0, seed=10 + j % 3)
    glow = point('nestglow', 320, (1, 0.85, 0.35), NEST + Vector((0, 0, 1.2)), 0.5)
    def up(i, t):
        W['tick'](t)
        k = ease_out(t / 1.1)
        a = math.radians(lerp(-118, -88, k)); r = lerp(7.2, 5.0, k)
        look(cam, NEST + Vector((r * math.cos(a), r * math.sin(a), lerp(3.0, 2.0, k))), NEST + Vector((0, 0, 1.25)))
        for j, g in enumerate(ghosts):
            an = j * math.tau / 3 + 0.5
            s = 1.25 + 0.06 * math.sin(t * 6 + j)
            place(g, NEST + Vector((0.48 * math.cos(an), 0.48 * math.sin(an), 0.12)), an, 0.12 * math.sin(an), 0, s)
        fx.update(t)
        marker_pose(W, t, cam, None, size=0.85, h=2.5)
    return 35, up


def shot_eggs():
    W = build_world(40); cam = new_cam(34); d, eggs, key = party()
    hb = make_egg_half('half_b', False); ht = make_egg_half('half_t', True)
    yb = MB(); yw = mat('yolkw', '#fffdf2', rough=0.2, spec=0.8, emit=0.3, fog=False); yy = mat('yolky', '#ffb81c', rough=0.2, spec=0.9, emit=0.35, fog=False)
    yb.add('disc', yw, TR((0, 0, 0.05), (0, 0, 0), (1.25, 0.95, 1)), r=0.4, seg=11)
    yb.add('disc', yw, TR((0.33, 0.2, 0.05)), r=0.17, seg=8)
    yb.add('disc', yw, TR((-0.36, -0.14, 0.05)), r=0.14, seg=8)
    yb.add('ico', yy, TR((0.05, 0.02, 0.07), (0, 0, 0), (0.16, 0.16, 0.07)), sub=2)
    yolk = yb.obj('yolk', True, False)
    minus = text('-1 EGG', '#ff3b3b', 0.3)
    bang = text('!', '#ffffff', 0.5)
    thit = 19 / 30.0; t0 = thit - 0.3
    ystop = 40 + 2.6 * thit
    hitp = P(ystop - 1.3 - 1.6)
    src = hitp + Vector((-4.6, 3.4, 2.4)); dst = hitp + Vector((0, 0, 0.25))
    def orb(t):
        u = clamp((t - t0) / 0.3); return src.lerp(dst, u) + Vector((0, 0, 0.9 * math.sin(u * math.pi)))
    live = lambda t: t0 <= t < thit
    fx = FX(cam); PUR = (0.72, 0.28, 1.0)
    pm = m_emit('orb', (0.9, 0.6, 1.0), 12.0); b = MB(); b.add('ico', pm, Matrix.Identity(4), sub=2); core = b.obj('orbcore', True, False)
    for k in range(8):
        fx.glow(lambda t, k=k: orb(t - 0.016 * k), lambda t, k=k: (0.36 - 0.036 * k) if live(t - 0.016 * k) and live(t) else 0.0, c=PUR, glowfn=lambda t, k=k: 6.0 - 0.6 * k)
    pl = point('projlight', 0, (0.8, 0.3, 1.0), (0, 0, 0), 0.2)
    hp = hitp + Vector((0, 0, 0.3))
    fx.puffs(thit, 12, hp, lambda r: hemi(r, 0.1), (2.5, 6), drag=6.0, rise=1.0, size=(0.18, 0.75), life=(0.4, 0.75), c0=(0.8, 0.5, 1.0), cmid=(0.55, 0.16, 1.0),
             c1=(0.1, 0.05, 0.16), glow=(5, 0), alpha=0.85, seed=4, glow_t=0.4)
    fx.sparks(thit, 34, hp, lambda r: hemi(r, 0.1), (3, 10), g=10, drag=2.0, life=(0.3, 0.7), c=(0.8, 0.45, 1.0), glow=34, width=0.02, stretch=0.03, seed=7, floor=0.0)
    fx.ring(thit, hitp + Vector((0, 0, 0.05)), 0.15, 1.5, 0.3, c=PUR, glow=9.0)
    fx.glow(hp, lambda t: 0.0 if t < thit else 1.7 * math.exp(-(t - thit) * 14), c=(0.8, 0.5, 1.0), glowfn=lambda t: 4.5 * math.exp(-(t - thit) * 10), star=True, seed=5)
    def up(i, t):
        W['tick'](t)
        tau = t - thit
        y = 40 + 2.6 * min(t, thit) + (0.1 * ease_out(tau / 0.3) if tau > 0 else 0)
        p = P(y); tg = tangent(y)
        key.location = p + Vector((1.6, -2.0, 2.2))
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
        Gp = P(y - 2.1)
        base = Gp + Vector((2.1, -2.7, 1.45)); tgt = Gp + Vector((-0.15, 0.6, 0.38))
        if tau > 0:
            k = ease_out(tau / 0.3)
            base = base.lerp(hitp + Vector((2.25, -2.9, 1.5)), k); tgt = tgt.lerp(hitp + Vector((0.3, 0.62, 0.42)), k)
            sh = shake(t, 0.07 * math.exp(-tau * 6)); base += sh; tgt += sh
        look(cam, base, tgt)
        fx.update(t)
        if tau < 0:
            q = orb(t)
            place(core, q, t * 20, t * 14, 0, 0.13 if live(t) else 0.001)
            pl.location = q; pl.data.energy = 260 if live(t) else 0
            for o in (hb, ht, yolk): place(o, (0, 0, -60), sc=0.01)
            bill(minus, hitp, cam, 0.0); bill(bang, hitp, cam, 0.0)
        else:
            place(core, (0, 0, -60), sc=0.001); pl.data.energy = 900 * math.exp(-tau * 12); pl.location = hitp + Vector((0, 0, 0.5))
            place(hb, hitp + Vector((0.05, 0.05, 0.0)), 0.6, 0.55 * ease_out(tau / 0.15), 0.25, 1.0)
            q = hitp + Vector((-0.55 * ease_out(tau / 0.4), 0.5 * ease_out(tau / 0.4), max(0.0, 0.2 + 2.2 * tau - 7.5 * tau * tau)))
            place(ht, q, tau * 3, min(tau * 9, 2.4), min(tau * 6, 1.9), 1.0)
            place(yolk, hitp + Vector((0.1, -0.12, 0.02)), 0.4, 0, 0, back_out(tau / 0.16) * 1.05)
            bill(minus, hitp + Vector((0.1, 0, 0.7 + 0.45 * ease_out(tau / 0.5))), cam, back_out(tau / 0.12), 1.0)
            e1 = P(y - 1.3)
            bill(bang, e1 + Vector((0, 0, 1.25)), cam, back_out((tau - 0.05) / 0.1) if tau > 0.05 else 0.0, 1 - smooth(0.5, 0.7, tau))
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 51, up


def shot_horde():
    W = build_world(44); cam = new_cam(21); d, eggs, key = party()
    rnd = random.Random(11)
    cols = ['#a45cff', '#ff5c7a', '#4fd6ff', '#ffa23d', '#ff4fd0']
    mobs = []
    for k in range(20):
        kind = 'spike' if k % 4 == 1 else 'slime'
        mobs.append(dict(o=lit_slime('m%d' % k, cols[k % 5], kind), dx=rnd.uniform(-1.9, 1.9), back=3.2 + k * 0.62 + rnd.uniform(-0.3, 0.3),
                         sc=rnd.uniform(0.8, 1.35), ph=rnd.uniform(0, 3), f=rnd.uniform(3.0, 4.2), bar=make_bar()))
    king = lit_slime('king', '#7a3cff', 'king', 0.9); kbar = make_bar()
    kl = point('kinglight', 1500, (0.55, 0.25, 1.0), (0, 0, 0), 1.0)
    bats = [(make_bat('bat%d' % k), rnd.uniform(-2.6, 2.6), 4.5 + 2.2 * k, 2.3 + 0.5 * (k % 3), make_bar()) for k in range(5)]
    dust = [vfx.obj(vfx.me_puff(), 'dust') for k in range(14)]
    def up(i, t):
        W['tick'](t)
        y = 44 + 5.0 * t
        p = P(y); fw = tangent(y)
        duck_walk(d, p, yaw_to(fw), t, freq=5.0, amp=1.25, pitch=0.16)
        for k, e in enumerate(eggs):
            egg_pose(e, P(y - 0.35 - 0.5 * k, (-0.85, 0.9, -1.55)[k]), t, ph=k * 1.3, hop=0.3, freq=5.5)
        key.location = p + Vector((0.8, 2.6, 1.8))
        sh = shake(t, 0.035)
        look(cam, Vector((px(y + 4.6) + 0.75, y + 4.6, 0.85)) + sh, Vector((px(y) + 0.1, y - 3.0, 0.95)) + sh)
        close = 1.3 * t
        for m in mobs:
            q = P(y - m['back'] + close, m['dx'])
            z = slime_pose(m['o'], q, yaw_to(fw), t, freq=m['f'], hop=0.55, ph=m['ph'], sc=m['sc'])
            bar(m['bar'], q + Vector((0, 0, 1.15 * m['sc'] + z + 0.2)), 1.0, cam, w=0.85 * m['sc'], h=0.12 * m['sc'])
        q = P(y - 15.5 + close, 0.2)
        z = slime_pose(king, q, yaw_to(fw), t, freq=2.2, hop=0.9, ph=0.3, sc=4.2)
        bar(kbar, q + Vector((0, 0, 5.4 + z)), 1.0, cam, w=3.6, h=0.42)
        kl.location = q + Vector((0, 3.0, 3.0))
        for b, dx, back, hz, bb in bats:
            q = P(y - back + close * 1.2, dx) + Vector((0, 0, hz))
            bat_pose(b, q, yaw_to(fw), t, ph=dx * 3, sc=1.25)
            bar(bb, q + Vector((0, 0, 0.75)), 1.0, cam, w=0.8, h=0.11)
        for k, o in enumerate(dust):
            u = (t * 2.6 + k / 14.0) % 1.0
            q = P(y - 0.4 - 2.6 * u, 0.55 * math.sin(k * 2.3)) + Vector((0, 0, 0.12 + 0.55 * u))
            s = 0.12 + 0.42 * u
            o.matrix_world = Matrix.Translation(q) @ Matrix.Rotation(k * 1.3 + t, 4, 'Z') @ Matrix.Diagonal((s, s, s * 0.8, 1))
            vfx.col(o, (0.62, 0.6, 0.66), 0.55 * math.sin(u * math.pi) ** 0.7, 0.0)
        marker_pose(W, t, cam, None, size=2.2, h=5.0)
    return 35, up


SHOTS = {'view': shot_view, 'walk': shot_walk, 'explode': shot_explode, 'path': shot_path, 'nest': shot_nest, 'eggs': shot_eggs, 'horde': shot_horde}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.open_mainfile(filepath=HALL)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 16)
    n, up = SHOTS[name]()
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    render_mb(sc, n, up, out, step, only, steps=int(os.environ.get('RD_MB', '4')))
    print("DONE", name, n)
