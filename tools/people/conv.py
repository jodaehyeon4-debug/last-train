# Microsoft Rocketbox(MIT) 사람과 움직임을 게임용 묶음으로 옮긴다
# ../v/bin/python tools/people/conv.py <Rocketbox/Assets> [이름 ...]   (이름 anim = 움직임만)
import bpy, sys, json, gzip, struct, colorsys, glob, os
import numpy as np
from mathutils import Matrix, Quaternion
from PIL import Image
SRC = sys.argv[1]; OUT = 'static/assets/p/'; WANT = sys.argv[2:]
C = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))  # z가 위 -> y가 위
# 이름: (폴더, 옷 빛깔 바꾸기 [빛깔에서 ±폭, 새 빛깔, 짙기 곱, 밝기 곱, 짙기 최소], 위아래 자리)
P = {
 'm1': ('Adults/Male_Adult_10', None), 'm2': ('Adults/Male_Adult_02', None), 'm3': ('Adults/Male_Adult_08', None),
 'f1': ('Adults/Female_Adult_12', None), 'f2': ('Adults/Female_Adult_14', None), 'f3': ('Adults/Female_Adult_07', None),
 's0': ('Adults/Female_Adult_09', None), 's1': ('Children/Female_Child_01', None), 's2': ('Adults/Male_Adult_03', None),
 's3': ('Professions/Business_Female_02', None), 's4': ('Adults/Male_Adult_07', None), 's5': ('Professions/Business_Male_02', None),
 'dad': ('Professions/Pilot_Male_02', None), 'ian': ('Adults/Female_Adult_05', None)}
def clear(): bpy.ops.wm.read_factory_settings(use_empty=True)
def rig(): return [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
def nm(n): return n.replace('Bip02', 'Bip01').replace('Bip01 ', '')
def noscale(m): l, r, s = m.decompose(); return Matrix.Translation(l) @ r.to_matrix().to_4x4()
def bones(A, posed): # 이름 -> 세상 자리(위가 y)
    b = {'Root': noscale(C @ A.matrix_world)}
    for x in A.pose.bones: b[nm(x.name)] = noscale(C @ A.matrix_world @ (x.matrix if posed else x.bone.matrix_local))
    return b
def pack(path, H, parts):
    b = b''; 
    for k, a in parts.items():
        a = np.ascontiguousarray(a); H[k] = [len(b), a.size]; b += a.tobytes(); b += b'\0' * (-len(b) % 4)
    j = json.dumps(H, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    raw = struct.pack('<I', len(j)) + j + b; open(path, 'wb').write(gzip.compress(raw, 9)); print(path, len(raw), os.path.getsize(path))
def person(n):
    d, _ = P[n]; clear(); f = d.split('/')[1]; bpy.ops.import_scene.fbx(filepath=f'{SRC}/Avatars/{d}/Export/{f}.fbx', use_anim=False)
    A = rig(); M = [o for o in bpy.data.objects if o.type == 'MESH']; assert len(M) == 1, M; M = M[0]; B = bones(A, False)
    names = ['Root'] + [nm(b.name) for b in A.data.bones]; par = [-1] + [names.index(nm(b.parent.name)) if b.parent else 0 for b in A.data.bones]
    me = M.data; W = np.array(C @ M.matrix_world); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]
    me.calc_loop_triangles(); T = len(me.loop_triangles); L = np.empty(T * 3, int); me.loop_triangles.foreach_get('loops', L); mt = np.empty(T, int); me.loop_triangles.foreach_get('material_index', mt)
    lv = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', lv); uv = np.empty(len(me.loops) * 2); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    no = np.array([x.vector for x in me.corner_normals]) @ np.array(C @ M.matrix_world)[:3, :3].T; no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-9
    gi = {g.index: names.index(nm(g.name)) for g in M.vertex_groups if nm(g.name) in names or g.name == 'Bip01'} ; gi.update({g.index: 0 for g in M.vertex_groups if g.name == 'Bip01'})
    si = np.zeros((len(me.vertices), 4), np.uint8); sw = np.zeros((len(me.vertices), 4), np.uint8)
    for v in me.vertices:
        g = sorted([(x.weight, gi[x.group]) for x in v.groups if x.group in gi and x.weight > 0], reverse=True)[:4]; s = sum(x[0] for x in g) or 1; w = [round(x[0] / s * 255) for x in g]; 
        if w: w[0] += 255 - sum(w)
        for i, x in enumerate(g): si[v.index, i] = x[1]; sw[v.index, i] = w[i]
    order = []; mats = [m.name for m in me.materials]
    for k in ('body', 'head', 'opacity', 'glasses'):
        for i, m in enumerate(mats):
            if k in m.lower(): order.append((k, i))
    assert len(order) == len(mats), mats
    key = {}; vv = []; idx = []; grp = []
    for k, i in order:
        s = len(idx)
        for l in L.reshape(-1, 3)[mt == i].ravel():
            q = (lv[l], i, round(uv[l, 0] * 4096), round(uv[l, 1] * 4096), *np.round(no[l] * 24).astype(int)); 
            if q not in key: key[q] = len(vv); vv.append(l)
            idx.append(key[q])
        if len(idx) > s: grp.append([k, s, len(idx) - s])
    vv = np.array(vv); u = uv[vv]; print(n, 'v', len(vv), 't', len(idx) // 3, grp, 'uv', u.min(0), u.max(0))
    lo = co.min(0); ps = co.max(0) - lo; e = np.zeros((len(vv), 4), np.uint16); e[:, :3] = np.round((co[lv[vv]] - lo) / ps * 65535); nq = np.zeros((len(vv), 4), np.int8); nq[:, :3] = np.round(no[vv] * 127)
    us = np.maximum(u.max(0), 1e-3); assert u.min() > -.001, u.min(0)
    H = {'lo': lo.round(5).tolist(), 'ps': ps.round(5).tolist(), 'us': us.round(6).tolist(), 'g': grp, 'bn': names, 'bp': par, 'n': len(vv)}
    bm = np.array([[*B[x].to_translation(), *[B[x].to_quaternion()[j] for j in (1, 2, 3, 0)]] for x in names], np.float32)
    pack(OUT + n + '.bin', H, {'pos': e, 'nor': nq, 'uv': np.round(np.clip(u / us, 0, 1) * 65535).astype(np.uint16), 'si': si[lv[vv]], 'sw': sw[lv[vv]], 'idx': np.array(idx, np.uint16), 'bind': bm})
    tex(n, d)
def tex(n, d):
    for f in sorted(glob.glob(f'{SRC}/Avatars/{d}/Textures/*.tga')):
        k = os.path.basename(f)[:-4].split('_', 1)[1]; im = Image.open(f); kind, w = k.replace('glasses_opacity', 'glasses').rsplit('_', 1)
        if kind in ('opacity', 'glasses'):
            if w == 'color': im.convert('RGBA').resize((512, 512), Image.LANCZOS).save(OUT + n + '_' + kind + '.webp', quality=84, method=6)
            continue
        if w == 'normal': im.convert('RGB').resize((512, 512), Image.LANCZOS).save(OUT + n + '_' + kind + '_n.webp', quality=80, method=6)
        else: recolor(n, kind, im.convert('RGB').resize((1024, 1024), Image.LANCZOS)).save(OUT + n + '_' + kind + '.webp', quality=84, method=6)
def hsv(a): return np.array(Image.fromarray(a).convert('HSV')).astype(float)
def recolor(n, kind, im):
    # 손님 이름(초록 옷, 노란 옷...)에 맞춰 옷 빛깔을 바꾼다
    a = np.array(im); h = hsv(a); H, S, V = h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255; y, x = np.mgrid[0:1024, 0:1024] / 1024; dh = lambda c: np.abs((H - c + 180) % 360 - 180); mid = (x > .3) & (x < .7); arm = (y > .27) & (y < .52); m = None
    def put(m, hue, sat, val):
        m = np.array(Image.fromarray((m * 255).astype(np.uint8)).resize((1024, 1024))).astype(float) / 255; m = m[..., None]; q = np.stack([np.full_like(H, hue * 255 / 360) if hue is not None else h[..., 0], np.clip(sat(S), 0, 1) * 255, np.clip(val(V), 0, 1) * 255], -1).astype(np.uint8); return np.where(m > .5, np.array(Image.fromarray(q, 'HSV').convert('RGB')), a)
    if kind == 'body':
        if n == 's0': a = put((mid | arm) & (V < .62) & (S < .5) & (S > .12) & (y < .93), 152, lambda s: .45 + s * .2, lambda v: v * .95)
        if n == 's1': a = put((dh(300) < 25) & (S > .3), 43, lambda s: s * .78, lambda v: v * 1.08)
        if n == 's2': a = put((S < .4) & (y < .8), None, lambda s: s * .45, lambda v: v * 1.12)
        if n == 's3': a = put((mid | arm | (y > .4)) & (dh(5) < 22) & (S > .25) & (V < .62), 285, lambda s: .2 + s * .5, lambda v: v * 1.25)
        if n == 's4': a = put((S < .22) & (V > .1) & (V < .6) & (mid | (y > .44)), 26, lambda s: .5 + 0 * s, lambda v: v * 1.45)
        if n == 's5': a = put((dh(235) < 40) & (S > .05), 222, lambda s: .3 + s, lambda v: v * 1.25)
        if n == 'ian': a = put((mid | arm) & ((dh(0) < 14) | (S < .16)) & (V > .35) & (y < .79) & ~((x > .44) & (x < .56) & (y > .38) & (y < .66) & (dh(210) < 40)), 11, lambda s: .6 + s * .25, lambda v: v * .68)
    if n == 'm1': a = put((dh(26) < 16) & (S > .25) & (V > .35), 21, lambda s: s * .82, lambda v: v)
    if kind == 'head' and n == 'dad': a = put(((x < .27) | (x > .73) | (y < .2)) & (V < .55) & (dh(25) < 30) & (y < .45) & (S > .1), None, lambda s: s * .3, lambda v: v * 1.5 + .1)
    return Image.fromarray(a.astype(np.uint8))
CL = {'Idle': ('static', 'idle_neutral_01', 8), 'Clapping': ('static', 'claphands_01', 5), 'Walk': ('xy', 'walk_neutral', 9), 'Run': ('xy', 'run_neutral', 9), 'Sit': ('static', 'sit_chair_breathe_01', 9), 'Look': ('static', 'sit_chair_idle_look_around', 9)}
def anims():
    F = 15; H = {'fps': F}; parts = {}
    for s in 'mf':
        for c, (a, b, mx) in CL.items():
            clear(); bpy.ops.import_scene.fbx(filepath=f'{SRC}/Animations/all_animations_max_motextr_{a}/{s}_{b}.max.fbx'); A = rig(); r = A.animation_data.action.frame_range; sc = bpy.context.scene; st = 1 if a == 'xy' else 2; n = min(int((r[1] - r[0]) // st), mx * F * (2 if a == 'xy' else 1)); fps = 30 / st
            names = ['Root'] + [nm(x.name) for x in A.data.bones]; par = [None] + [nm(x.parent.name) if x.parent else 'Root' for x in A.data.bones]; keep = [i for i, x in enumerate(names) if not any(t in x for t in ('Nub', 'Eye', 'Mouth', 'Lip', 'lip', 'Jaw', 'Tongue', 'Masseter', 'Caninus', 'Cheek', 'brow', 'Nose', 'Finger', 'Footsteps'))]; fin = [i for i, x in enumerate(names) if 'Finger' in x and 'Nub' not in x]
            q = np.zeros((n + 1, len(keep), 4), np.int16); p = np.zeros((n + 1, 3), np.float32); fq = np.zeros((len(fin), 4), np.int16)
            for f in range(n + 1):
                sc.frame_set(int(r[0]) + f * st); B = bones(A, True); lq = lambda i: (B[par[i]].inverted() @ B[names[i]]).to_quaternion() if par[i] else B[names[i]].to_quaternion()
                e = lambda x: np.round(np.array([x[1], x[2], x[3], x[0]]) * 32767)
                for j, i in enumerate(keep): q[f, j] = e(lq(i))
                p[f] = B['Pelvis'].to_translation()
                if f == n // 2:
                    for j, i in enumerate(fin): fq[j] = e(lq(i))
            k = s + c; H[k] = {'n': n + 1, 'fps': fps, 'b': [names[i] for i in keep], 'fb': [names[i] for i in fin], 'hip': 0}; parts[k + 'q'] = q; parts[k + 'p'] = p; parts[k + 'f'] = fq; print(k, n, fps, p[0], p[-1])
    pack(OUT + 'move.bin', H, parts)
if __name__ == '__main__' and WANT[:1] == ['tex']:
    for n in WANT[1:] or P: tex(n, P[n][0])
elif __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n in WANT or [*P, 'anim']: anims() if n == 'anim' else person(n)
