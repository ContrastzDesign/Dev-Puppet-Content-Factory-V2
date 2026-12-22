# Exploding Duck — boss level shots, built on the old DND hallway + Wizard skelly files.
# Blender -b --disable-autoexec -P hall.py -- <shot> <scale> <step> <outdir> [samples] [frames]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib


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


SHOTS = {'enter': shot_enter, 'front': shot_front, 'scary': shot_scary, 'tutorial': shot_tutorial, 'wizard': shot_wizard}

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
    render(sc, n, up, out, step, only)
    print("DONE", name, n)
