# 스캔한 물건(glb, gltf)을 게임용 작은 묶음으로: ../v/bin/python tools/people/obj.py 이름 원본 삼각형수 키 [x회전 y회전] [뺄 재질]
import bpy, sys, os, json, struct, math, numpy as np
from mathutils import Matrix, Vector
name, src, tris, size = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]); rx, ry = (float(a) for a in (sys.argv[5:7] or (0, 0))); drop = sys.argv[7:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.abspath(src)); S = bpy.context.scene
obs = [o for o in S.objects if o.type == 'MESH']
for o in obs: o.data.transform(o.matrix_world); o.parent = None; o.matrix_world = Matrix(); o.select_set(True)
for o in list(S.objects):
    if o.type != 'MESH': bpy.data.objects.remove(o)
bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join() if len(obs) > 1 else None; o = bpy.context.object
if drop:
    k = [i for i, s in enumerate(o.material_slots) if s.material.name in drop]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
    for p in o.data.polygons: p.select = p.material_index in k
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='FACE'); bpy.ops.object.mode_set(mode='OBJECT')
o.data.transform(Matrix.Rotation(math.radians(ry), 4, 'Z') @ Matrix.Rotation(math.radians(rx), 4, 'X'))
# 텍스처 이음매가 있는 꼭짓점을 먼저 붙이고 줄인다
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-6); bpy.ops.object.mode_set(mode='OBJECT')
n = sum(len(p.vertices) - 2 for p in o.data.polygons); m = o.modifiers.new('t', 'TRIANGULATE')
if n > tris: d = o.modifiers.new('d', 'DECIMATE'); d.ratio = tris / n
while o.modifiers: bpy.ops.object.modifier_apply(modifier=o.modifiers[0].name)
me = o.data; bpy.ops.object.shade_smooth()
c = np.array([v.co for v in me.vertices]); lo, hi = c.min(0), c.max(0); s = size / (hi - lo).max(); me.transform(Matrix.Scale(s, 4) @ Matrix.Translation(-Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]))))
a = me.color_attributes.new('ao', 'BYTE_COLOR', 'POINT'); me.color_attributes.active_color = a; S.render.engine = 'CYCLES'; S.cycles.samples = 64; S.render.bake.target = 'VERTEX_COLORS'; S.world = bpy.data.worlds.new('w'); bpy.ops.object.bake(type='AO')
ao = np.array([max(d.color[0], .12) for d in a.data]); uv = me.uv_layers.active.data; mats = [x.material.name for x in o.material_slots]; vid, V, I = {}, [], {}
me.calc_loop_triangles(); nor = me.corner_normals
for t in me.loop_triangles:
    for l in t.loops:
        vi = me.loops[l].vertex_index; u = uv[l].uv; k = (vi, round(u[0], 5), round(u[1], 5))
        if k not in vid: q, w = me.vertices[vi].co, nor[l].vector; vid[k] = len(V); V.append((q.x, q.z, -q.y, w.x, w.z, -w.y, u[0], 1 - u[1], ao[vi]))
        I.setdefault(t.material_index, []).append(vid[k])
V = np.array(V, 'f4'); idx = np.concatenate([np.array(I[k], 'u2') for k in sorted(I)]); H = json.dumps({'n': len(V), 'i': len(idx), 'g': [[mats[k], len(I[k])] for k in sorted(I)]}).encode(); H += b' ' * (-len(H) % 4)
os.makedirs('static/assets/o', exist_ok=True); open(f'static/assets/o/{name}.bin', 'wb').write(struct.pack('<I', len(H)) + H + V[:, :8].astype('f4').tobytes() + (V[:, 8] * 255).astype('u1').tobytes() + b'\0' * (-len(V) % 4) + idx.tobytes())
for im in bpy.data.images:
    if im.size[0]: print('image', im.name, tuple(im.size)); im.filepath_raw = f'/tmp/{name}_{im.name.replace("/", "_")}.png'; im.file_format = 'PNG'; im.save()
print(name, len(V), len(idx) // 3, H.decode())
