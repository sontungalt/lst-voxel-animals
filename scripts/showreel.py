# Rigged-animation showreel of any brick_rig animal (anim .blend from animate.py) on a dark grey background:
# 360 turntable on Idle, Walk side + 3/4 (2 loops), and jaw open/close close-ups (3/4 + side) when the rig has a 'jaw' bone.
# Run: Blender -b <Name>_anim.blend --python showreel.py -- <out_dir> [test]
#   env JAW="-10,22"  jaw shut/wide degrees about the jaw's local X (+ opens). Find the real range with jaw_check.py first:
#                     models built mouth-open are at 0 deg, so "shut" is negative and limited by where the hinge tears.
#   env CLIPS="Idle,Walk"  turntable clip, walk clip names.
# Then: python3 showreel_pack.py <out_dir> "<Animal name>"  ->  MP4 + GIF + views sheet.
import bpy, math, os, sys
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:]
OUT = args[0]; TEST = 'test' in args
os.makedirs(OUT, exist_ok=True)
J0, J1 = (float(v) for v in os.environ.get('JAW', '-10,22').split(','))
IDLE_N, WALK_N = os.environ.get('CLIPS', 'Idle,Walk').split(',')
sc = bpy.context.scene; R = math.radians
arm = next(o for o in sc.objects if o.type == 'ARMATURE'); P = arm.pose.bones
meshes = [o for o in sc.objects if o.type == 'MESH' and o.parent == arm]
for o in list(sc.objects):
    if o.type in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)

# EEVEE, Standard view (AgX washes the brick colours), dark grey world, 3 suns
sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items.keys() else 'BLENDER_EEVEE_NEXT'
sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x, sc.render.resolution_y = 960, 720; sc.render.fps = 30
sc.world = bpy.data.worlds.new('Dark'); sc.world.use_nodes = True
bg = sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.032, 0.032, 0.036, 1); bg.inputs[1].default_value = 1.0  # ~#333335
for nm, e, rot in (('Key', 3.4, (50, 0, -30)), ('Fill', 1.4, (65, 0, 130)), ('Back', 1.6, (60, 0, 200))):
    L = bpy.data.objects.new(nm, bpy.data.lights.new(nm, 'SUN')); sc.collection.objects.link(L)
    L.data.energy = e; L.rotation_euler = tuple(R(v) for v in rot)
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'

def rest():
    for pb in P: pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)

def bounds():
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for o in meshes:
        e = o.evaluated_get(dg); pts += [e.matrix_world @ Vector(c) for c in e.bound_box]
    return (Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)]))
arm.animation_data_create(); arm.animation_data.action = None
for pb in P: pb.rotation_mode = 'XYZ'
rest(); mn, mx = bounds(); CEN = (mn + mx) / 2; SIZE = (mx - mn).length
HAS_JAW = 'jaw' in P
HEAD = arm.matrix_world @ P['head'].tail
HC = (HEAD + arm.matrix_world @ P['jaw'].head) / 2 if HAS_JAW else HEAD
print('SIZE', [round(v, 1) for v in (mx - mn)], 'HEADC', [round(v, 1) for v in HC], 'JAW', HAS_JAW)

def aim(cen, az, el, scale):                                   # az 0 = front (creature faces -Y), 270 = its left side
    a, e = R(az), R(el)
    cam.location = cen + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * SIZE * 3
    cam.rotation_euler = (cen - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cam.data.ortho_scale = scale; cam.data.clip_end = SIZE * 10

def shoot(path, f):
    sc.frame_set(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True)

idle = bpy.data.actions[IDLE_N]; walk = bpy.data.actions[WALK_N]
WL = int(walk.frame_range[1] - walk.frame_range[0])
SHOTS = [('turn', idle, 120, lambda f: aim(CEN, f * 3, 12, SIZE * 0.95)),
         ('walk_side', walk, 2 * WL, lambda f: aim(CEN, 270, 0, SIZE * 0.95)),
         ('walk_34', walk, 2 * WL, lambda f: aim(CEN, -35, 14, SIZE * 0.78))]

if HAS_JAW:                                                    # JawDemo: rest body, jaw shut -> wide -> hold -> snap shut, 3 x 1 s
    jaw = bpy.data.actions.new('JawDemo'); span = J1 - J0
    def jaw_deg(f):
        t = (f % 30) / 30
        if t < .35: s = t / .35; return J0 + span * s * s * (3 - 2 * s)
        if t < .55: return J1
        if t < .70: s = (t - .55) / .15; return J1 - span * s * s
        return J0
    arm.animation_data.action = jaw
    for f in range(91):
        rest(); P['jaw'].rotation_euler[0] = R(jaw_deg(f)); P['head'].rotation_euler[0] = R(-4 * (jaw_deg(f) - J0) / span)
        for pb in P: pb.keyframe_insert('rotation_euler', frame=f); pb.keyframe_insert('location', frame=f)
    FOCUS = HC + Vector((0, -0.06 * SIZE, 0.02 * SIZE))
    SHOTS += [('jaw_34', jaw, 90, lambda f: aim(FOCUS, -35, 10, SIZE * 0.42)),
              ('jaw_side', jaw, 90, lambda f: aim(FOCUS, 270, 0, SIZE * 0.42))]

for name, act, n, fn in SHOTS:
    arm.animation_data.action = act
    L = int(act.frame_range[1] - act.frame_range[0]) or n
    for i in range(0, n, max(n // 3, 1) if TEST else 1):
        fn(i); shoot(os.path.join(OUT, name, '%04d.png' % i), int(act.frame_range[0]) + (i if act.name == 'JawDemo' else i % L))
print('REEL_OK', [(s[0], s[2]) for s in SHOTS])
