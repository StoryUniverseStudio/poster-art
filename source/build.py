"""Rebuilds Poster art.blend. Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

The materials use no pictures. Change the settings in LOOKS. Don't edit the .blend file by hand.
"""
import bpy, os
NAME = 'Poster art'
#        name: background, first colour, second colour, which picture (0 sunset, 1 rings, 2 hills, 3 blocks)
LOOKS = {'Sunset poster': ((.030, .040, .150), (.820, .220, .050), (.900, .560, .120), 0.),
         'Rings poster': ((.760, .700, .560), (.520, .050, .030), (.050, .120, .180), 1.),
         'Hills poster': ((.620, .690, .680), (.060, .180, .170), (.780, .420, .160), 2.),
         'Blocks poster': ((.730, .710, .650), (.030, .110, .330), (.780, .500, .040), 3.)}
ATTRIBUTES = ('wear',)
SIZES = ()
SETTINGS = (('Background', 'Color', (.03, .04, .15, 1)), ('First colour', 'Color', (.82, .22, .05, 1)), ('Second colour', 'Color', (.9, .56, .12, 1)), ('Picture', 'Float', 0.), ('Shape', 'Float', .667), ('Border', 'Float', .035), ('Gloss', 'Float', .5), ('Fading', 'Float', .15))


class Shade:   # short names for shader nodes
    def __init__(self, t): self.t, self.n = t, 0
    def N(self, kind, **k):
        n = self.t.nodes.new(kind); n.location = ((self.n % 14) * 190, -(self.n // 14) * 330); self.n += 1; [setattr(n, a, b) for a, b in k.items()]; return n
    def put(self, v, s): self.t.links.new(v, s) if hasattr(v, 'links') else setattr(s, 'default_value', v)
    def m(self, op, *a, clamp=False):
        n = self.N('ShaderNodeMath', operation=op, use_clamp=clamp); [self.put(v, n.inputs[i]) for i, v in enumerate(a)]; return n.outputs[0]
    def add(self, *a): return a[0] if len(a) == 1 else self.m('ADD', a[0], self.add(*a[1:]))
    def mul(self, *a): return a[0] if len(a) == 1 else self.m('MULTIPLY', a[0], self.mul(*a[1:]))
    def cl(self, v): return self.m('ADD', v, 0., clamp=True)
    def ramp(self, v, a, b, lo=0., hi=1.): n = self.N('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); [self.put(x, n.inputs[i]) for i, x in enumerate((v, a, b, lo, hi))]; return n.outputs[0]
    def at(self, p, scale): n = self.N('ShaderNodeVectorMath', operation='MULTIPLY'); self.put(p, n.inputs[0]); n.inputs[1].default_value = scale if isinstance(scale, tuple) else (scale,) * 3; return n.outputs[0]
    def noise(self, p, scale, detail=3., rough=.55): n = self.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; self.put(self.at(p, scale), n.inputs['Vector']); return n.outputs[0]
    def cells(self, p, scale, feature='F1'): n = self.N('ShaderNodeTexVoronoi', feature=feature); n.inputs['Scale'].default_value = 1.; self.put(self.at(p, scale), n.inputs['Vector']); return n
    def mix(self, f, a, b, kind='MIX'):
        n = self.N('ShaderNodeMix', data_type='RGBA', blend_type=kind); self.put(f, n.inputs[0]); c = [s for s in n.inputs if s.type == 'RGBA']; [self.put(v if hasattr(v, 'links') else (*v, 1.), s) for v, s in zip((a, b), c)]; return next(o for o in n.outputs if o.type == 'RGBA')


def group():
    g = bpy.data.node_groups.new(NAME, 'ShaderNodeTree'); I = g.interface
    for n, t, d in SETTINGS:
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t); s.default_value = d
        if t == 'Float' and isinstance(d, float) and d <= 1 and n not in SIZES: s.min_value, s.max_value, s.subtype = 0., 1., 'FACTOR'
        if n in SIZES: s.subtype = 'DISTANCE'; s.min_value = .0001
    for n, t in (('Colour', 'Color'), ('Roughness', 'Float'), ('Normal', 'Vector')): I.new_socket(n, in_out='OUTPUT', socket_type='NodeSocket' + t)
    q = Shade(g); gi = q.N('NodeGroupInput').outputs; out = q.N('NodeGroupOutput'); at = {a: q.N('ShaderNodeAttribute', attribute_name=a).outputs['Fac'] for a in ATTRIBUTES}
    uv = q.N('ShaderNodeUVMap', uv_map='UVMap').outputs[0]; ob = q.N('ShaderNodeObjectInfo').outputs['Random']; off = q.N('ShaderNodeVectorMath', operation='SCALE'); off.inputs[0].default_value = (13.7, 5.9, 3.1); q.put(ob, off.inputs['Scale']); j = q.N('ShaderNodeVectorMath', operation='ADD'); q.put(uv, j.inputs[0]); q.put(off.outputs[0], j.inputs[1]); p = j.outputs[0]
    part = lambda a, b: q.mul(q.add(a, -.5), b); mid, fine, wide = q.noise(p, 90., 4., .6), q.noise(p, 700., 3.), q.noise(p, 12., 3.)
    # simple printed pictures, worked out from sums. The map runs from 0 to 1 across the sheet, and Shape is its width divided by its height
    s2 = q.N('ShaderNodeSeparateXYZ'); q.put(uv, s2.inputs[0]); x = q.mul(q.add(s2.outputs[0], -.5), gi['Shape']); y = q.add(s2.outputs[1], -.5); M = lambda op, *a: q.m(op, *a); less = lambda a, b: M('LESS_THAN', a, b); more = lambda a, b: M('GREATER_THAN', a, b); dist = lambda cx, cy: M('SQRT', q.add(M('POWER', M('ABSOLUTE', q.add(x, -cx)), 2.), M('POWER', M('ABSOLUTE', q.add(y, -cy)), 2.))); bg, one, two = gi['Background'], gi['First colour'], gi['Second colour']
    d = dist(0., .06); stripes = more(M('SINE', q.mul(y, 150.)), q.add(-.2, q.mul(y, -5.))); sun = q.mul(less(d, .22), M('MAXIMUM', stripes, more(y, .10))); up = q.cl(q.add(q.mul(y, 2.2), .30)); a = q.mix(sun, q.mix(q.cl(q.add(1., q.mul(up, -1.3))), bg, one), q.mix(q.cl(q.add(.4, q.mul(y, 2.))), one, two)); a = q.mix(q.mul(less(y, -.17), .85), a, bg); refl = q.mul(less(y, -.18), less(M('ABSOLUTE', x), q.add(.10, q.mul(M('SINE', q.mul(y, 260.)), .06))), more(M('SINE', q.mul(y, 190.)), .1)); a = q.mix(refl, a, one)
    d2 = dist(.05, .05); ring = more(M('SINE', q.mul(d2, 95.)), .1); b_ = q.mix(q.mul(ring, less(d2, .40)), bg, q.mix(more(x, .05), one, two)); b_ = q.mix(less(d2, .035), b_, two)
    c_ = q.mix(less(dist(.10, .17), .075), bg, two)
    for k, (h, f, ph) in enumerate(((.05, 9., .3), (-.06, 6.5, 1.9), (-.18, 8., 4.1), (-.30, 5., .9))): ridge = q.add(h, q.mul(M('SINE', q.add(q.mul(x, f), ph)), .055), q.mul(M('SINE', q.add(q.mul(x, f * 2.7), ph)), .022)); c_ = q.mix(less(y, ridge), c_, q.mix(.30 + .23 * k, bg, one))
    gx, gy = M('FLOOR', q.mul(q.add(x, .5), 9.)), M('FLOOR', q.mul(q.add(y, .5), 9.)); cx = q.N('ShaderNodeCombineXYZ'); q.put(gx, cx.inputs[0]); q.put(gy, cx.inputs[1]); wn = q.N('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); q.put(cx.outputs[0], wn.inputs['Vector']); r = wn.outputs['Value']; fx, fy = M('FRACT', q.mul(q.add(x, .5), 9.)), M('FRACT', q.mul(q.add(y, .5), 9.)); cor = less(M('SQRT', q.add(q.mul(fx, fx), q.mul(fy, fy))), 1.); e = q.mix(q.mul(cor, less(r, .72)), bg, q.mix(less(r, .36), one, two))
    pic = gi['Picture']; col = q.mix(more(pic, .5), a, b_); col = q.mix(more(pic, 1.5), col, c_); col = q.mix(more(pic, 2.5), col, e); inside = M('MINIMUM', less(M('ABSOLUTE', x), q.add(q.mul(gi['Shape'], .5), q.mul(gi['Border'], -1.))), less(M('ABSOLUTE', y), q.add(.5, q.mul(gi['Border'], -1.)))); col = q.mix(inside, (.77, .76, .72), col)
    mid, fine = q.noise(p, 14., 4.), q.noise(p, 400., 2.); col = q.mix(q.mul(gi['Fading'], q.add(.5, q.mul(mid, .8))), col, (.66, .62, .54)); col = q.mix(q.mul(q.cl(at['wear']), .7), col, (.80, .78, .73)); rough = q.cl(q.add(.72, q.mul(gi['Gloss'], -.5), part(mid, .06))); high = q.mul(fine, .000004); n = q.N('ShaderNodeBump'); n.inputs['Strength'].default_value = 1.; n.inputs['Distance'].default_value = 1.; q.put(high, n.inputs['Height'])
    for i, s in enumerate((col, rough, n.outputs[0])): q.put(s, out.inputs[i])
    return g


def vec(q, v): n = q.N('ShaderNodeCombineColor'); [q.put(v, n.inputs[i]) for i in range(3)]; return n.outputs[0]


def build():
    g = group()
    for name, vals in LOOKS.items():
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; bs = t.nodes['Principled BSDF']; n = t.nodes.new('ShaderNodeGroup'); n.node_tree = g; n.name = n.label = NAME; n.location = (-320, 200); m.diffuse_color = (*vals[0], 1)
        for s, w in zip(n.inputs, vals): s.default_value = (*w, 1) if isinstance(w, tuple) else w
        for s, d in zip(n.outputs, ('Base Color', 'Roughness', 'Normal')): t.links.new(s, bs.inputs[d])
        m.asset_mark(); m.use_fake_user = True


if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); build(); bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.environ.get('OUT', os.path.dirname(HERE)), NAME + '.blend'), compress=True)
