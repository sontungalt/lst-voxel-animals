# Head QA renders for a brick_rig animal: the eyes from 4 angles (incl. the HIGH 3/4 a player/orbit camera sees) and the jaw at
# several angles from the side + 3/4. Catches doubled/broken eyes and jaw seams that a straight side view hides.
# Run: Blender -b <Name>_anim.blend --python head_check.py -- <out_dir> [jaw=-10,0,22,34]
# Then: python3 head_compare.py <before_dir> <after_dir> <out.png>   (or one dir for a single sheet)
import bpy, math, os, sys
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:]
OUT = args[0]; os.makedirs(OUT, exist_ok=True)
opt = dict(a.split('=', 1) for a in args[1:] if '=' in a)
JAWS = [float(v) for v in opt.get('jaw', '-10,0,22,34').split(',')]
sc = bpy.context.scene; R = math.radians
arm = next(o for o in sc.objects if o.type == 'ARMATURE'); P = arm.pose.bones
meshes = [o for o in sc.objects if o.type == 'MESH' and o.parent == arm]
for o in list(sc.objects):
    if o.type in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)
sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items.keys() else 'BLENDER_EEVEE_NEXT'
sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 640, 480
sc.world = bpy.data.worlds.new('Dark'); sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.032, 0.032, 0.036, 1)
for nm, e, rot in (('Key', 3.4, (50, 0, -30)), ('Fill', 1.4, (65, 0, 130)), ('Back', 1.6, (60, 0, 200))):
    L = bpy.data.objects.new(nm, bpy.data.lights.new(nm, 'SUN')); sc.collection.objects.link(L); L.data.energy = e; L.rotation_euler = tuple(R(v) for v in rot)
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
arm.animation_data_create(); arm.animation_data.action = None
for pb in P: pb.rotation_mode = 'XYZ'
def rest():
    for pb in P: pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)
rest(); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
pts = [e.matrix_world @ Vector(c) for o in meshes for e in [o.evaluated_get(dg)] for c in e.bound_box]
SIZE = (Vector([max(p[i] for p in pts) for i in range(3)]) - Vector([min(p[i] for p in pts) for i in range(3)])).length

# head size + centre from the head (and jaw) piece vertices, so framing works for any animal
# pieces are named after their bone (head, head_1, head_glow2, jaw); glTF import gives every mesh every vertex group, so go by name
hv = [o.matrix_world @ v.co for o in meshes if o.name.split('_')[0].split('.')[0] in ('head', 'jaw') for v in list(o.data.vertices)[::7]]
assert hv, 'no head/jaw pieces found: mesh names are ' + ', '.join(o.name for o in meshes)
hmn = Vector([min(p[i] for p in hv) for i in range(3)]); hmx = Vector([max(p[i] for p in hv) for i in range(3)])
HC = (hmn + hmx) / 2; HS = max(hmx - hmn) * 1.25
def aim(cen, az, el, scale):                                   # az 0 = front (creature faces -Y)
    a, e = R(az), R(el)
    cam.location = cen + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * SIZE * 3
    cam.rotation_euler = (cen - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.ortho_scale = scale; cam.data.clip_end = SIZE * 10
def shoot(name):
    sc.render.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True)

for nm, az, el in (('eye_front', 0, 5), ('eye_high34', -25, 32), ('eye_34', -40, 10), ('eye_side', -90, 5)):
    rest(); aim(HC, az, el, HS); shoot(nm)
if 'jaw' in P:
    for vn, az in (('side', -90), ('34', -35)):
        for d in JAWS:
            rest(); P['jaw'].rotation_euler[0] = R(d); aim(HC, az, 5, HS * 1.15); shoot('jaw_%s_%+03d' % (vn, d))
print('HEADCHECK_OK', OUT)
