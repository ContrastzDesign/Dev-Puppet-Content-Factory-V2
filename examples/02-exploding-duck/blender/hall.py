# Exploding Duck — boss level shots, built on the old DND hallway + Wizard skelly files.
# Blender -b --disable-autoexec -P hall.py -- <shot> <scale> <step> <outdir> [samples] [frames]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib, vfx, random
from vfx import FX, HIDE, hemi, flat_dir


def get_lights():
    L = {'torch': [], 'fill': [], 'hallfill': [], 'brazier': [], 'candle': [], 'seal': []}
    for o in sorted(bpy.context.scene.objects, key=lambda o: o.name):
        if o.type != 'LIGHT': continue
        n = o.name
        if n.startswith('TorchLight'): L['torch'].append(o)
        elif n.startswith('HallFill'): L['hallfill'].append(o)
        elif n.startswith('Fill'): L['fill'].append(o)
        elif n.startswith('Brazier'): L['brazier'].append(o)
        elif n.startswith('Candle'): L['candle'].append(o)
        elif n.startswith('Seal'): L['seal'].append(o)
    base = {o.name: (o.data.energy, tuple(o.data.color)) for k in L for o in L[k]}
    w = bpy.context.scene.world
    bgs = [(n, n.inputs[1].default_value) for n in w.node_tree.nodes if n.type == 'BACKGROUND'] if w and w.use_nodes else []
    return L, base, bgs


def mood(LB, k, t=0.0, fl=0.12):
    """k=0: the hall as authored (warm torches). k=1: scary red."""
    L, base, bgs = LB
    for key in L:
        for j, o in enumerate(L[key]):
            e, c = base[o.name]
            f = 1 + fl * math.sin(t * 31 + j * 2.3) * math.sin(t * 17 + j)
            if key in ('hallfill', 'fill'):
                o.data.energy = e * lerp(1.0, 0.035, k)
            elif key == 'torch':
                o.data.energy = e * lerp(1.0, 1.7, k) * f; o.data.color = tuple(vlerp(c, (1.0, 0.1, 0.04), k))
            elif key == 'brazier':
                o.data.energy = e * lerp(1.0, 1.4, k) * f; o.data.color = tuple(vlerp(c, (1.0, 0.12, 0.04), k))
            elif key == 'seal':
                o.data.energy = e * lerp(1.0, 4.0, k) * (1 + 0.25 * math.sin(t * 9)); o.data.color = tuple(vlerp(c, (1.0, 0.06, 0.12), k))
            elif key == 'candle':
                o.data.energy = e * f
    for n, v in bgs: n.inputs[1].default_value = v * lerp(1.0, 0.07, k)


def tint_glow(prefixes, col, mult=1.0):
    for o in bpy.context.scene.objects:
        if o.type == 'MESH' and any(o.name.startswith(p) for p in prefixes):
            for ms in o.material_slots:
                m = ms.material
                if not m or not m.use_nodes: continue
                m = m.copy(); ms.material = m
                for n in m.node_tree.nodes:
                    if n.type == 'EMISSION':
                        if not n.inputs[0].is_linked: n.inputs[0].default_value = (*col, 1)
                        if not n.inputs[1].is_linked: n.inputs[1].default_value *= mult
                    elif n.type == 'BSDF_PRINCIPLED':
                        if not n.inputs['Emission Color'].is_linked: n.inputs['Emission Color'].default_value = (*col, 1)
                        if not n.inputs['Emission Strength'].is_linked: n.inputs['Emission Strength'].default_value *= mult
                print("GLOW", o.name, [n.type for n in m.node_tree.nodes])


def cam_pitch(cam, cp, pitch_deg, xo=0.0, roll=0.0):
    p = math.radians(pitch_deg)
    look(cam, cp, (xo, cp[1] + 10 * math.cos(p), cp[2] - 10 * math.sin(p)), roll)


def party(n_eggs=2):
    d = load_duck(); eggs = [make_egg('egg%d' % i) for i in range(n_eggs)]
    key = point('duckkey', 90, (1.0, 0.95, 0.86), (0, 0, 0), 0.6)
    return d, eggs, key


def shot_enter(LB):
    cam = new_cam(20); d, eggs, key = party()
    def up(i, t):
        mood(LB, 0.0, t)
        y = -14.6 + 3.0 * t
        duck_walk(d, (0, y, 0.02), math.pi, t)
        for k, e in enumerate(eggs): egg_pose(e, (0.05 * (k - 0.5), y - 0.9 - 0.6 * k, 0.02), t, ph=k * 1.1)
        key.location = (0.4, y - 1.6, 2.2)
        cam_pitch(cam, Vector((0.3, y - 3.7, 2.05)), 17.0, 0.0)
    return 36, up


def shot_front(LB):
    cam = new_cam(20); d, eggs, key = party()
    def up(i, t):
        k = smooth(0.2, 1.4, t)
        mood(LB, 0.85 * k, t, 0.12 + 0.3 * k)
        y = -10.0 + 2.1 * t
        tr = 0.012 * k
        duck_walk(d, (tr * math.sin(t * 95), y, 0.02), math.pi, t, freq=2.4, amp=1 - 0.5 * k)
        for q, e in enumerate(eggs): egg_pose(e, ((-0.62, 0.66)[q], y - 0.55 - 0.3 * q, 0.02), t, ph=q * 1.1, hop=0.12)
        key.location = (0.5, y + 1.8, 1.6); key.data.energy = lerp(90, 45, k)
        look(cam, (0.6, y + 3.3 - 0.25 * t, 0.42), (-0.05, y - 0.6, 0.95), math.radians(lerp(0, -3.5, k)))
    return 48, up


def shot_scary(LB):
    cam = new_cam(22)
    red = point('redpulse', 0, (1.0, 0.03, 0.03), (0, 3.0, 1.7), 0.5)
    under = point('under', 0, (1.0, 0.05, 0.02), (0, 0.3, 0.3), 1.2)
    tint_glow(['Glow_DoorSeal', 'Glow_FloorCircle', 'Glow_KeystoneRune'], (1.0, 0.05, 0.02), 2.2)
    def up(i, t):
        mood(LB, 1.0, t, 0.45)
        k = ease_out(t / 0.9)
        red.data.energy = 300 * (0.7 + 0.3 * math.sin(t * 19)); under.data.energy = 90 * (0.7 + 0.3 * math.sin(t * 13 + 1))
        sh = shake(t, 0.03 + 0.03 * k)
        cam.data.lens = lerp(22, 17, k)
        look(cam, Vector((0.0, lerp(-3.1, -0.9, k), lerp(1.3, 1.55, k))) + sh, Vector((0, 4.17, lerp(1.9, 1.75, k))) + sh * 0.5, math.radians(4 * math.sin(t * 5)))
    return 32, up


def shot_tutorial(LB):
    cam = new_cam(22); d, eggs, key = party()
    def up(i, t):
        mood(LB, 0.5, t, 0.2)
        j = math.sin(clamp((t - 0.27) / 0.42) * math.pi)
        sq = 1 + 0.18 * j - (0.14 * math.sin(clamp((t - 0.13) / 0.14) * math.pi) if t < 0.27 else 0)
        place(d, (0, -3.1, 0.02 + 1.0 * j), math.pi, 0, 0, (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq))
        for q, e in enumerate(eggs): egg_pose(e, ((-0.7, 0.75)[q], -3.9 - 0.2 * q, 0.02), t, ph=q * 1.1, hop=0.06, freq=2.5)
        key.location = (0.3, -4.6, 2.6); key.data.energy = 130
        k = ease_out(t / 1.0)
        look(cam, (0.0, lerp(-7.7, -7.2, k), lerp(4.25, 4.05, k)), (0, 0.4, -1.2))
    return 30, up


def m_blob():
    """Soft round contact shadow: black, opacity = object alpha x a radial falloff."""
    m = bpy.data.materials.new('blob'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    out = N('ShaderNodeOutputMaterial'); tc = N('ShaderNodeTexCoord'); gr = N('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    oi = N('ShaderNodeObjectInfo'); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'
    tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (0, 0, 0, 1); em.inputs[1].default_value = 0.0
    mx = N('ShaderNodeMixShader')
    L(tc.outputs['Object'], gr.inputs['Vector']); L(gr.outputs['Fac'], mu.inputs[0]); L(oi.outputs['Alpha'], mu.inputs[1])
    L(mu.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
    m.surface_render_method = 'BLENDED'
    return m


def shot_stomp(LB):
    """The boss (the giant skeleton, legs only in frame) steps in behind the duck and stomps it flat."""
    cam = new_cam(float(os.environ.get('RD_LENS', '21'))); d, eggs, key = party()
    root, arm = load_wizard(); arm.animation_data.action = None
    for pb in arm.pose.bones:                            # the emote leaves the hips offset: back to the rest pose so the IK is exact
        pb.location = (0, 0, 0); pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)
    S = float(os.environ.get('RD_S', '10.5'))
    Bn = arm.data.bones
    hipL = Bn['mixamorigLeftUpLeg'].head_local.copy(); hipR = Bn['mixamorigRightUpLeg'].head_local.copy()
    zL = Bn['mixamorigLeftFoot'].head_local.z * S; zR = Bn['mixamorigRightFoot'].head_local.z * S
    Hd = max(c[2] for c in d.bound_box)
    print("DUCK height", Hd, "ankles", zL, zR)
    dk = [float(x) for x in os.environ.get('RD_DK', '0.0,-3.1').split(',')]
    DK = Vector((dk[0], dk[1], 0.02)); C = Vector((DK.x, DK.y, 0.0))
    for o in bpy.context.scene.objects:
        if 'andle' in o.name: print("CANDLE", o.name, o.type, tuple(round(x, 2) for x in o.matrix_world.translation))
    ti = 28 / 30.0; t1 = 6 / 30.0; tw = 0.76            # stomp lands / first step lands / slam starts
    YAW = math.radians(float(os.environ.get('RD_YAW', '25')))      # the boss walks down the hall, turned so the camera sees its foot side-on
    Fw = Vector((math.sin(YAW), -math.cos(YAW), 0)); Lf = Vector((math.cos(YAW), math.sin(YAW), 0))
    def W(lft, fwd, z): return Vector((C.x + Lf.x * lft + Fw.x * fwd, C.y + Lf.y * lft + Fw.y * fwd, z))   # boss-relative point
    PK = 0.15                                            # how thick the flattened duck is
    A = W(1.75, -1.7, zL)                                # planted (left) ankle
    A_S = W(1.75, -3.6, 3.1)                             # ... where it is at frame 0
    BZ = W(0.03, -0.45, zR + PK - 0.02)                  # stomping ankle, on the duck
    T0 = W(-0.8, -4.0, 2.1); HOV = W(-0.05, -0.7, 3.15); HOV2 = W(-0.05, -0.9, 3.65)
    cv = [float(x) for x in os.environ.get('RD_CAM', '-2.75,-6.05,0.6,0.15,-2.9,0.72').split(',')]
    cp0 = Vector(cv[:3]); tg0 = Vector(cv[3:])
    face = yaw_to((Vector((cp0.x, cp0.y, 0)) - C).normalized()) + 0.3
    rim = point('bossrim', 1100, (0.62, 0.25, 1.0), W(0.6, -4.7, 3.0), 0.5)
    legkey = point('legkey', 420, (1.0, 0.86, 0.72), (cp0.x + 0.3, cp0.y + 1.2, 2.7), 0.8)
    fld = bpy.data.lights.new('footlight', 'SPOT'); fld.color = (1.0, 0.82, 0.62); fld.spot_size = 0.95; fld.spot_blend = 0.7; fld.shadow_soft_size = 0.4; fld.use_shadow = False
    footl = link(bpy.data.objects.new('footlight', fld))      # lights the raised foot only, not the floor
    toc = (Vector((cp0.x, cp0.y, 0)) - C).normalized(); rgt = Vector((-toc.y, toc.x, 0))
    DX = float(os.environ.get('RD_DX', '0.12')); DZ = float(os.environ.get('RD_DZ', '1.0'))
    bm_ = m_blob(); b = MB(); b.add('disc', bm_, Matrix.Identity(4), r=1.0, seg=40); blob = b.obj('blob', False, False)
    bang = text('!', '#ff3b3b', 0.55); dmg = text('-999', '#ff3b3b', 0.62)
    fx = FX(cam)
    stone = bpy.data.materials.get('M_Floor') or bpy.data.materials.get('M_Wall')
    # ---- first step (behind the duck) ----
    A0 = W(1.75, -1.2, 0.05)
    fx.puffs(t1, 10, A0 + Vector((0, 0, 0.15)), lambda r: flat_dir(r, 0.1), (3, 7), drag=5.0, rise=0.4, size=(0.2, 0.75), life=(0.4, 0.7),
             c0=(0.55, 0.48, 0.43), c1=(0.24, 0.22, 0.25), glow=(0.3, 0), alpha=0.55, seed=21)
    fx.ring(t1, A0, 0.4, 2.6, 0.28, c=(1, 0.86, 0.7), glow=1.5)
    fx.debris(t1, 6, A0, stone, lambda r: hemi(r, 0.4), (2, 5), size=(0.04, 0.1), floor=0.0, seed=23, life=0.9)
    # ---- the stomp ----
    O = C + Vector((0, 0, 0.35))
    fx.glow(O, lambda t: 0.0 if t < ti else 1.6 * math.exp(-(t - ti) * 16), c=(1, 0.86, 0.5), glowfn=lambda t: 3.4 * math.exp(-(t - ti) * 12), star=True, seed=5)
    fx.glow(O, lambda t: 0.0 if t < ti else 2.0 * math.exp(-(t - ti) * 9), c=(1, 0.68, 0.26), glowfn=lambda t: 1.0 * math.exp(-(t - ti) * 9))
    fx.ring(ti, C + Vector((0, 0, 0.07)), 0.6, 3.3, 0.36, c=(1, 0.86, 0.66), glow=2.0)
    fx.ring(ti + 0.05, C + Vector((0, 0, 0.08)), 0.3, 2.5, 0.36, c=(1, 0.78, 0.5), glow=1.6, thin=True)
    fx.ring(ti, O, 0.5, 5.2, 0.26, c=(1, 0.9, 0.8), glow=0.9, billboard=True, thin=True)
    fx.puffs(ti, 24, C + Vector((0, 0, 0.2)), lambda r: flat_dir(r, 0.12), (6, 14), drag=5.0, rise=0.5, size=(0.25, 1.0), life=(0.4, 0.75),
             c0=(0.64, 0.56, 0.5), c1=(0.26, 0.24, 0.27), glow=(0.7, 0), alpha=0.56, seed=31)
    fx.puffs(ti + 0.02, 10, C + Vector((0, 0, 0.3)), lambda r: hemi(r, 0.5, 0.7), (2, 5), drag=3.5, rise=1.5, size=(0.4, 1.2), life=(0.45, 0.7),
             c0=(0.5, 0.45, 0.42), c1=(0.2, 0.19, 0.22), glow=(0.3, 0), alpha=0.36, seed=33)
    fx.puffs(ti, 9, O, lambda r: hemi(r, 0.15), (3, 8), drag=6.0, rise=0.8, size=(0.14, 0.5), life=(0.28, 0.5),
             c0=(1, 0.86, 0.16), c1=(0.95, 0.6, 0.08), glow=(1.8, 0.4), alpha=0.9, seed=35)
    fx.sparks(ti, 28, O, lambda r: hemi(r, 0.08), (6, 17), g=13, drag=1.6, life=(0.25, 0.6), c=(1, 0.84, 0.5), glow=24, width=0.028, stretch=0.03, seed=37, floor=0.0)
    fx.debris(ti, 18, C, stone, lambda r: hemi(r, 0.35), (4, 10.5), size=(0.05, 0.17), floor=0.0, seed=39, life=1.0)
    fx.flash(ti, O + toc * 0.7 + Vector((0, 0, 0.6)), 520, c=(1, 0.86, 0.6), decay=10.0, radius=0.6)
    dark, hot = vfx.make_cracks(seed=7, R=2.7, n=9, w0=0.075)
    # yolk blobs: fly out low, land, flatten
    yy = mat('yolk_s', '#ffc61e', rough=0.25, spec=0.8, emit=0.12, fog=False); rnd = random.Random(41); yolks = []
    for k in range(0):
        bq = MB(); bq.add('uv', yy, Matrix.Identity(4), u=10, v=6); o = bq.obj('yolk', True, False)
        a = rnd.uniform(0, math.tau); sp = rnd.uniform(2.2, 6.0)
        yolks.append((o, Vector((math.cos(a) * sp, math.sin(a) * sp, rnd.uniform(1.5, 4.5))), rnd.uniform(0.045, 0.1)))
    # feathers: burst, then drift down
    fm = mat('feather', '#ffe066', rough=0.7, emit=0.18, fog=False); feathers = []
    fme = bpy.data.meshes.new('feather'); fme.from_pydata([(0, -0.11, 0), (0.035, 0, 0.012), (0, 0.11, 0), (-0.035, 0, 0.012)], [], [(0, 1, 2, 3)]); fme.materials.append(fm)
    for k in range(16):
        o = link(bpy.data.objects.new('feather', fme)); o.visible_shadow = False
        feathers.append((o, hemi(rnd, 0.35), rnd.uniform(3.5, 8.5), rnd.uniform(0, 6.28), rnd.uniform(4, 11), rnd.uniform(0.6, 1.1)))
    ev = [Vector((-3.0, -2.6, 7.4)), Vector((3.3, -1.2, 6.6))]; e0 = [C + Vector((-0.85, -0.3, 0.02)), C + Vector((0.82, -0.5, 0.02))]

    RZ = float(os.environ.get('RD_RZ', '-0.45'))

    def root_m(t):
        fw = lerp(-2.8, -1.2, smooth(-0.1, 0.7, t))
        z = RZ - 0.2 * math.exp(-((t - t1 - 0.03) / 0.07) ** 2) + 0.2 * smooth(0.42, 0.72, t) - 0.7 * smooth(tw, ti, t) + (0.14 * (1 - math.exp(-(t - ti) * 6)) if t > ti else 0)
        pitch = -0.05 * smooth(0.45, 0.72, t) + 0.13 * smooth(tw, ti, t)
        roll = 0.035 * smooth(0.3, 0.7, t)
        return W(0.4, fw, z), roll, pitch

    def up(i, t):
        tau = t - ti
        mood(LB, 0.55, t, 0.25)
        # --- boss ---
        rp, roll, pitch = root_m(t)
        place(root, rp, YAW, roll, pitch, S)
        Mi = (Matrix.Translation(rp) @ Matrix.Rotation(YAW, 4, 'Z') @ Matrix.Rotation(roll, 4, 'Y') @ Matrix.Rotation(pitch, 4, 'X') @ Matrix.Diagonal((S, S, S, 1))).inverted()
        if t < t1:
            u = clamp(t / t1); la = A_S.lerp(A, u); la.z = lerp(A_S.z, A.z, u * u); lp = lerp(-0.4, 0.0, u)
        else: la = A; lp = 0.0
        if t < 0.22: ra = T0; rpit = 0.7; ryaw = 0.0
        elif t < 0.64:
            u = smooth(0.22, 0.64, t); ra = T0.lerp(HOV, u) + Vector((0, 0, 0.8 * math.sin(math.pi * u))); rpit = lerp(0.7, 0.1, u); ryaw = 0.0
        elif t < tw:
            v = smooth(0.64, tw, t); ra = HOV.lerp(HOV2, v) + Vector((0.02 * math.sin(t * 60), 0, 0)); rpit = lerp(0.1, -0.32, v); ryaw = 0.0
        elif t < ti:
            e = clamp((t - tw) / (ti - tw)) ** 2.6; ra = HOV2.lerp(BZ, e); rpit = lerp(-0.32, 0.0, e); ryaw = 0.0
        else:
            ra = BZ; rpit = 0.0; ryaw = 0.16 * math.sin(tau * 21) * math.exp(-tau * 2.2)
        vfx.leg_ik(arm, 'Left', hipL, Mi @ la, lp, 0.0)
        vfx.leg_ik(arm, 'Right', hipR, Mi @ ra, rpit, ryaw)
        sole = ra.z - zR
        look(footl, ra + toc * 2.6 + Vector((0, 0, -1.1)), ra + Vector((0, 0, -0.3))); fld.energy = 2600 * smooth(0.22, 0.45, t) * (1 - smooth(0.0, 0.15, tau))
        # --- camera ---
        k = ease_out(clamp(t / 1.5))
        cp = cp0 + Vector((0.22, 0.4, 0.04)) * k
        tg = tg0 + Vector((0, 0, 0.3 * smooth(0.3, 0.66, t) * (1 - smooth(tw + 0.02, ti, t))))
        sh = shake(t, 0.07 * math.exp(-(t - t1) * 9)) if t1 <= t < ti else Vector((0, 0, 0))
        if tau >= 0: sh = shake(t, 0.26 * math.exp(-tau * 11)) + Vector((0, 0, -0.16 * math.exp(-tau * 12)))   # hard for 3 frames, steady by +0.25 s so the squashed duck reads
        look(cam, cp + sh, tg + sh * 0.55, math.radians(-2.0))
        key.location = C + Vector((-1.4, -2.6, 2.2)); key.data.energy = 150 * (1 - 0.6 * smooth(0.45, ti, t))
        # --- duck ---
        if tau < 0:
            hop = math.sin(clamp((t - t1) / 0.3) * math.pi) if t > t1 else 0.0
            lookup = smooth(0.42, 0.62, t); fear = smooth(0.5, 0.9, t)
            sz = (1 + 0.04 * math.sin(t * 9)) * (1 + 0.12 * hop) * (1 - 0.1 * fear)
            top = Hd * sz
            if t >= tw and sole < top + 0.02: sz = max(PK, (sole - 0.02) / Hd)
            sx = min(2.0, 1 / math.sqrt(max(sz, 0.05)))
            place(d, DK + Vector((0.022 * fear * math.sin(t * 110), 0, 0.42 * hop)), face, 0.03 * fear * math.sin(t * 87), -0.5 * lookup, (sx, sx, sz))
        else:
            w = 1 + 0.09 * math.exp(-tau * 8) * math.cos(tau * 30)
            place(d, DK, face, 0, 0, (2.0 * w, 2.0 * w, PK * (2 - w)))
        for q, e in enumerate(eggs):
            if tau < 0:
                hp = 0.3 * math.sin(clamp((t - t1 - 0.02 * q) / 0.28) * math.pi) if t > t1 else 0.0
                egg_pose(e, e0[q] + Vector((0, 0, hp)), t, ph=q * 1.1, hop=0.03 + 0.02 * smooth(0.5, 0.9, t), freq=3 + 9 * smooth(0.45, 0.8, t))
            else:
                pos = ballistic(e0[q] + Vector((0, 0, 0.1)), ev[q], tau, 15.0, 0.03)
                place(e, pos, tau * 7 * (1 if q else -1), tau * 9, tau * 12, 1.0)
        # --- contact shadow, texts ---
        sk = smooth(0.4, ti, t) if tau < 0 else 1.0
        blob.matrix_world = Matrix.Translation(C + Vector((0.03, -0.05, 0.03))) @ Matrix.Rotation(YAW, 4, 'Z') @ Matrix.Diagonal((lerp(0.9, 2.1, sk), lerp(1.1, 3.0, sk), 1, 1))
        blob.color = (0, 0, 0, 1.0 * sk * (1 - 0.6 * smooth(0, 0.1, tau)))
        if t1 + 0.02 < t < ti:
            a = t - t1 - 0.02
            bill(bang, DK + Vector((0, 0, Hd + 0.55 + 0.42 * (math.sin(clamp((t - t1) / 0.3) * math.pi) if t > t1 else 0))), cam, back_out(a / 0.1) * (1 + 0.08 * math.sin(t * 40)), 1.0)
        else: bill(bang, DK, cam, 0.0, 0.0)
        if tau >= 0: bill(dmg, C + toc * 1.9 + rgt * DX + Vector((0, 0, DZ + 0.32 * ease_out(tau / 0.5))), cam, back_out(tau / 0.1) * 0.78, 1 - smooth(0.34, 0.46, tau))
        else: bill(dmg, C, cam, 0.0, 0.0)
        # --- effects ---
        fx.update(t)
        if tau < 0:
            for o in (dark, hot): o.matrix_world = HIDE
            for o, v, r in yolks: o.matrix_world = HIDE
            for f in feathers: f[0].matrix_world = HIDE
        else:
            g = ease_out(tau / 0.07)
            dark.matrix_world = Matrix.Translation(C + Vector((0, 0, 0.018))) @ Matrix.Diagonal((g, g, 1, 1))
            hot.matrix_world = Matrix.Translation(C + Vector((0, 0, 0.023))) @ Matrix.Diagonal((g, g, 1, 1))
            vfx.col(hot, (1, 0.74, 0.3), 1.0, 9 * math.exp(-tau * 5.0))
            for o, v, r in yolks:
                th = (v.z + math.sqrt(v.z * v.z + 2 * 14.0 * 0.3)) / 14.0
                if tau < th:
                    p = C + Vector((v.x * tau, v.y * tau, 0.3 + v.z * tau - 7.0 * tau * tau)); st = 1 + 0.5 * clamp(tau * 6)
                    q = v.normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()
                    o.matrix_world = Matrix.Translation(p) @ q @ Matrix.Diagonal((r / math.sqrt(st), r / math.sqrt(st), r * st, 1))
                else:
                    sp = ease_out((tau - th) / 0.12)
                    o.matrix_world = Matrix.Translation(C + Vector((v.x * th, v.y * th, 0.03))) @ Matrix.Diagonal((r * (1 + 1.6 * sp), r * (1 + 1.6 * sp), r * lerp(1.0, 0.16, sp), 1))
            for o, dr, sp, ph, w, fs in feathers:
                p = O + dr * (sp / 4.5) * (1 - math.exp(-4.5 * tau)) + Vector((0.18 * math.sin(tau * 5 + ph) * tau, 0.18 * math.cos(tau * 4.1 + ph) * tau, -0.7 * max(0.0, tau - 0.18) ** 1.3))
                p.z = max(p.z, 0.04)
                o.matrix_world = Matrix.Translation(p) @ Matrix.Rotation(ph + w * tau, 4, 'Z') @ Matrix.Rotation(ph * 2 + w * 0.8 * tau, 4, 'X') @ Matrix.Diagonal((fs * 1.5, fs * 1.5, fs * 1.5, 1))
    return 45, up


def load_wizard():
    before = set(o.name for o in bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=WIZ)
    for o in [o for o in bpy.data.objects if o.name not in before]:
        if o.type == 'MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o, do_unlink=True)
    new = [o for o in bpy.data.objects if o.name not in before]
    arm = next(o for o in new if o.type == 'ARMATURE')
    root = link(bpy.data.objects.new('WizRoot', None))
    for o in new:
        if o.parent is None: o.parent = root
    ad = arm.animation_data
    for tr in ad.nla_tracks: tr.mute = True
    act = next(a for a in bpy.data.actions if a.name.startswith('Motion: a angry emote'))
    ad.action = act
    try:
        if act.slots: ad.action_slot = act.slots[0]
    except Exception as e: print("slot:", e)
    return root, arm


def shot_wizard(LB):
    sc = bpy.context.scene
    cam = new_cam(24); d, eggs, key = party()
    root, arm = load_wizard()
    rim = point('wizrim', 520, (0.62, 0.25, 1.0), (0, 2.8, 4.2), 0.4)
    under = point('wizunder', 420, (0.25, 1.0, 0.45), (0, 0.6, 0.3), 0.6)
    face = point('wizface', 300, (0.95, 0.9, 1.0), (0.9, -1.6, 3.4), 0.8)
    om = emis('#c36bff', 3.0, 0.55); cm2 = emis('#f6e6ff', 4.0)
    orbs = []
    for k in range(6):
        b = MB(); b.add('ico', om, Matrix.Identity(4), sub=2); b.add('ico', cm2, TR((0, 0, 0), (0, 0, 0), (0.6, 0.6, 0.6)), sub=2); orbs.append(b.obj('orb', True, False))
    bm_ = emis('#a640ff', 3.5, 0.5); bc = emis('#ffffff', 5.0); bh = emis('#7a2cff', 2.5, 0.2)
    b = MB(); b.add('ico', bm_, Matrix.Identity(4), sub=3); b.add('ico', bh, TR((0, 0, 0), (0, 0, 0), (1.45, 1.45, 1.45)), sub=3); ball = b.obj('ball', True, False)
    b = MB(); b.add('ico', bc, TR((0, 0, 0), (0, 0, 0), (0.62, 0.62, 0.62)), sub=3); ballc = b.obj('ballc', True, False)
    bl = point('balllight', 0, (0.7, 0.3, 1.0), (0, 0, 0), 0.5)
    WP = Vector((0, 0.6, 0.0)); SC = 3.3
    hold = Vector((0, 0.1, 4.95))
    def up(i, t):
        af = 8 + t * 24.0
        sc.frame_set(int(af), subframe=af - int(af))
        mood(LB, 0.8, t, 0.3)
        bob = 0.14 * math.sin(t * 2.6)
        place(root, WP + Vector((0, 0, 0.5 + bob)), 0, 0, 0, SC)
        under.location = WP + Vector((0, -0.4, 0.25)); under.data.energy = 420 * (0.8 + 0.2 * math.sin(t * 11))
        place(d, (0.42, -3.3, 0.02), math.pi + 0.1, 0.02 * math.sin(t * 70), -0.1, 1.0)
        for q, e in enumerate(eggs): egg_pose(e, ((-0.35, 1.2)[q], -3.75 - 0.15 * q, 0.02), t, ph=q * 1.1, hop=0.03, freq=12)
        key.location = (0.7, -4.6, 2.0); key.data.energy = 85
        k = t / 3.0
        cp = vlerp((1.2, -6.0, 1.5), (0.95, -5.3, 1.45), k)
        g = smooth(1.2, 2.3, t)            # orbs gather
        th = t - 2.35                      # throw
        for q, o in enumerate(orbs):
            a = q * math.tau / 6 + t * (2.2 + 5.0 * t)
            r = lerp(2.1, 0.0, g); z = lerp(2.2 + 0.6 * math.sin(t * 3 + q), hold.z, g)
            p = Vector((WP.x + r * math.cos(a), lerp(WP.y, hold.y, g) + r * 0.55 * math.sin(a), z))
            place(o, p, 0, 0, 0, 0.2 * (1 - smooth(0.85, 1.0, g)) * back_out(clamp(t / 0.25)))
        bs = 0.95 * smooth(0.25, 1.0, g) * (1 + 0.07 * math.sin(t * 40))
        if th < 0:
            bp = hold.copy(); sh = shake(t, 0.012 + 0.03 * g)
        else:
            u = clamp(th / 0.58); u = u * u
            bp = hold.lerp(cp + Vector((-0.15, 0.6, 0.05)), u); bs = 0.95 + 2.6 * u; sh = shake(t, 0.05 + 0.12 * u)
        place(ball, bp, t * 5, t * 3, 0, bs); place(ballc, bp, 0, 0, 0, bs)
        bl.location = bp; bl.data.energy = 40 + 650 * g + (3500 * clamp(th / 0.58) if th > 0 else 0)
        look(cam, cp + sh, Vector((0.0, 0.6, 2.0)) + sh * 0.5)
    return 93, up


SHOTS = {'enter': shot_enter, 'front': shot_front, 'scary': shot_scary, 'tutorial': shot_tutorial, 'stomp': shot_stomp, 'wizard': shot_wizard}
MB_SHOTS = {'stomp'}      # posed without sc.frame_set, so real motion blur works

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    name, scale, step, out = a[0], float(a[1]), int(a[2]), a[3]
    bpy.ops.wm.open_mainfile(filepath=HALL)
    sc = bpy.context.scene
    setup(sc, scale, samples=int(a[4]) if len(a) > 4 else 16)
    print("VIEW", sc.view_settings.view_transform, sc.view_settings.look)
    LB = get_lights()
    n, up = SHOTS[name](LB)
    only = [int(x) for x in a[5].split(',')] if len(a) > 5 else None
    if name in MB_SHOTS: render_mb(sc, n, up, out, step, only, steps=int(os.environ.get('RD_MB', '4')))
    else: render(sc, n, up, out, step, only)
    print("DONE", name, n)
