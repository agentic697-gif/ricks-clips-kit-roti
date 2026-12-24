# Stickman Chef roti tawar - kit ricks-clips-kit murni (gen.chef + kit parts).
# Orang ketiga, chef utuh bergerak bikin roti, 9 tahap, 100 dtk, 3000 frame.
# Tanpa narasi explainer: label tahap/bahan di post.py, SFX+musik di post.py.
s = 1
TOTAL = 3000
LEN[1] = TOTAL
LAMPS = []

ARMS = ["hang", "hip", "up", "pointR", "pointL", "presentR", "presentL", "hold",
        "holdWide", "liftLoaf", "thumbs", "wave0", "wave1", "workA", "workB", "workC",
        "knead0", "knead1", "knead2", "knead3", "window0", "window1", "window2",
        "round0", "round1", "round2", "round3", "cloth0", "cloth1", "cloth2",
        "flat0", "flat1", "flat2", "roll0", "roll1", "roll2", "roll3",
        "pour0", "pour1", "pour2", "sprinkle0", "sprinkle1", "sprinkle2",
        "crack0", "crack1", "crack2", "mix0", "mix1", "mix2",
        "scrape0", "scrape1", "scrape2", "grease0", "grease1", "grease2",
        "mittHold", "mittReach", "mittUp", "cut0", "cut1", "cut2", "cut3"]
chef = Char("chef", ARMS)
CHARS = [chef]
TINTS = []
for m_ in bpy.data.materials:
    if m_.use_nodes and m_.node_tree.nodes.get("TINT"):
        TINTS.append(m_.node_tree.nodes["TINT"].outputs[0])

LOOKS = {
    "warm": dict(sun_e=3.2, sun_c="#FFD9A8", sun_q=sunq((-0.55, -0.35, -0.75)), wc="#F7E3C2", ws=0.55,
                 fill=260, fill_c="#FFE8CC", lamps=55, hor="#F7DDB4", zen="#E8B98A", cloud="#FFF1E2",
                 sky=0.9, fog=0.0012, fog_c="#F7E3C2", tint=(1.02, 1.0, 0.97), sundisk=(-30, 120, 70)),
}
def look_at(f, name):
    L = LOOKS[name]; g = G(s, f)
    key(sun_d, "energy", g, L["sun_e"]); key(sun_d, "color", g, srgb(L["sun_c"])); key(sun, "rotation_quaternion", g, L["sun_q"])
    key(bg.inputs["Color"], "default_value", g, (*srgb(L["wc"]), 1)); key(bg.inputs["Strength"], "default_value", g, L["ws"])
    key(fill_d, "energy", g, L["fill"]); key(fill_d, "color", g, srgb(L["fill_c"]))
    for lt in LAMPS: key(lt, "energy", g, L["lamps"])
    for nm, k in (("HOR", "hor"), ("ZEN", "zen"), ("CLOUD", "cloud")):
        key(SKY.nodes[nm].outputs[0], "default_value", g, (*srgb(L[k]), 1))
    key(SKY.nodes["EM"].inputs["Strength"], "default_value", g, L["sky"])
    if FOG:
        key(FOG.inputs["Density"], "default_value", g, L["fog"]); key(FOG.inputs["Color"], "default_value", g, (*srgb(L["fog_c"]), 1))
    for t in TINTS: key(t, "default_value", g, (*L["tint"], 1))
    key(sun_disk, "location", g, Vector(L["sundisk"]))

# ---------------------------------------------------------------- helpers
def M(name, hexc, rough=0.75, metal=0.0, emit=0.0, alpha=1.0):
    return mat_flat(name, srgb(hexc), rough, emit=emit, emit_rgb=srgb(hexc), alpha=alpha, metal=metal)
def K(o, path, f, val, idx=None):
    key(o, path, G(s, f), val, idx)
def loc(o, keys):
    for f, p in keys: K(o, "location", f, Vector(p))
def scl(o, keys):
    for f, v in keys: K(o, "scale", f, Vector(v) if isinstance(v, tuple) else (v, v, v))
def rot(o, keys):
    for f, v in keys: K(o, "rotation_euler", f, tuple(math.radians(a) for a in v))
def show(o, f0, f1=TOTAL + 60):
    vis(o, G(s, f0), G(s, f1))
    for c in o.children:
        if c.name not in ("panDough", "ovenLoaf"):
            show(c, f0, f1)
def grp(name, p=(0, 0, 0)):
    e = link(bpy.data.objects.new(name, None)); e.location = p; return e
def put(o, parent, p=(0, 0, 0), r=None, sc=None):
    o.parent = parent; o.location = p
    if r: o.rotation_euler = tuple(math.radians(a) for a in r)
    if sc: o.scale = sc if isinstance(sc, tuple) else (sc, sc, sc)
    return o
def lcyl(name, r, h, mat, r_top=None, ink=0.0, verts=28):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r_top is None else r_top, depth=h)
    o = mesh_obj(name, bm); o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    if ink: outline(o, ink)
    return o
def cycle(f0, f1, poses, step=5):
    f, i = f0, 0
    while f < f1:
        chef.pose(s, f, poses[i % len(poses)], False); f += step; i += 1
def sway(f0, f1, amp=4.0, step=10):
    f, i = f0, 0
    while f <= f1:
        chef.lean(s, f, amp if i % 2 else -amp); f += step; i += 1
    chef.lean(s, f1 + 4, 0)

STEEL = M("steel", "#B9C2CC", 0.32, metal=0.85)
STEELD = M("steelD", "#7E8894", 0.4, metal=0.8)
WHITE = M("whiteM", "#FFFFFF", 0.55)
CREAM = M("creamM", "#FFF3D6", 0.8)
DOUGH = M("dough", "#F3DFB8", 0.85)
DOUGH2 = M("dough2", "#EFD3A0", 0.85)
CRUST = M("crust", "#C47A34", 0.7)
CRUMB = M("crumb", "#FFF0D2", 0.95)
RED = M("redM", "#C8322C", 0.6, emit=0.08)
TEAL = M("tealM", "#2E7D74", 0.6)
WOODL = M("woodL", "#D9A868", 0.7)
DARK = M("darkM", "#2E2A33", 0.6)

# ---------------------------------------------------------------- kitchen set
box("floor", -3.4, 3.4, -3.2, 2.6, -0.08, 0.0, mat_proc("floorM", "#CBB89A", "#E4D4B4", 1.4, bump=0.15, rough=0.85))
for i in range(7):
    for j in range(5):
        if (i + j) % 2 == 0:
            box(f"tile{i}_{j}", -3.15 + i * 0.9, -2.25 + i * 0.9, -2.7 + j * 0.9, -1.8 + j * 0.9, 0.0, 0.012,
                M(f"tileM{i}{j}", "#A89880", 0.8))
box("backwall", -3.4, 3.4, 2.35, 2.55, 0, 5.2, mat_proc("wallM", "#F2DFC0", "#FAEED6", 1.1, bump=0.06, rough=0.95))
box("backsplash", -3.4, 3.4, 2.28, 2.36, 0.92, 1.95, mat_proc("splashM", "#6FA89C", "#93C4B8", 3.2, bump=0.2, rough=0.45))
box("sidewallL", -3.4, -3.2, -3.2, 2.55, 0, 5.2, mat_proc("wallL", "#EAD8B8", "#F6E8CC", 1.1, bump=0.06, rough=0.95))
box("sidewallR", 3.2, 3.4, -3.2, 2.55, 0, 5.2, mat_proc("wallR", "#EAD8B8", "#F6E8CC", 1.1, bump=0.06, rough=0.95))
# back cabinets + counter
rbox("backcab", -2.6, 0.9, 1.78, 2.3, 0.05, 0.9, M("cabM", "#3E6B62", 0.65), r=0.02, ink=0.008)
box("backtop", -2.65, 0.95, 1.74, 2.34, 0.9, 0.96, STEEL)
for i, cx in enumerate((-2.1, -1.3, -0.5, 0.3)):
    box(f"cabdoor{i}", cx - 0.32, cx + 0.32, 1.76, 1.79, 0.18, 0.78, M(f"cabD{i}", "#356055", 0.65))
    ball(f"cabknob{i}", 0.025, STEEL).location = (cx + 0.22, 1.74, 0.68)
# stove left on back counter
box("stove", -2.45, -1.75, 1.82, 2.28, 0.96, 1.0, DARK)
for i, (bx, by) in enumerate(((-2.28, 1.95), (-1.92, 1.95), (-2.28, 2.16), (-1.92, 2.16))):
    c = lcyl(f"burner{i}", 0.11, 0.02, M(f"burnM{i}", "#17141C", 0.5)); c.location = (bx, by, 1.01)
pot = grp("pot", (-2.1, 2.05, 1.02))
put(lcyl("potbody", 0.17, 0.2, STEEL, ink=0.006), pot, (0, 0, 0.1))
put(lcyl("potlid", 0.18, 0.035, STEELD), pot, (0, 0, 0.215))
put(ball("potknob", 0.035, DARK), pot, (0, 0, 0.26))
beam("pothandle", (-2.32, 2.05, 1.16), (-2.52, 2.05, 1.16), 0.02, DARK, 8)
# window with warm light, back-left
box("winframe", -1.55, -0.45, 2.3, 2.38, 2.05, 3.05, WHITE)
box("winglass", -1.46, -0.54, 2.31, 2.37, 2.14, 2.96, M("winM", "#A8CCE0", 0.3, emit=0.85))
box("winbarV", -1.03, -0.97, 2.3, 2.38, 2.05, 3.05, WHITE)
box("winbarH", -1.55, -0.45, 2.3, 2.38, 2.5, 2.56, WHITE)
# shelf + jars right-back
box("shelf", 0.15, 1.05, 2.02, 2.3, 2.18, 2.24, WOODL)
for i, (jx, jc, jh) in enumerate(((0.32, "#E8B84A", 0.26), (0.55, "#C86A4A", 0.32), (0.78, "#7FA86A", 0.24), (0.97, "#E4D4B4", 0.3))):
    j = lcyl(f"jar{i}", 0.085, jh, M(f"jarM{i}", jc, 0.45), ink=0.005); j.location = (jx, 2.16, 2.24 + jh / 2)
    lid = lcyl(f"jarlid{i}", 0.09, 0.035, WOODL); lid.location = (jx, 2.16, 2.26 + jh)
# clock (hands spin during fermentation)
clock = grp("clock", (0.62, 2.3, 2.82))
put(lcyl("clockface", 0.21, 0.045, WHITE, ink=0.008), clock, (0, 0, 0), r=(90, 0, 0))
clock_h = grp("clockH", (0.62, 2.26, 2.82))
put(lbox("clockhandH", 0.03, 0.02, 0.15, DARK), clock_h, (0, 0, 0.06))
clock_m = grp("clockM", (0.62, 2.25, 2.82))
put(lbox("clockhandM", 0.02, 0.02, 0.19, RED), clock_m, (0, 0, 0.08))
# fridge far right
rbox("fridge", 2.35, 3.05, 1.75, 2.32, 0, 2.15, M("fridgeM", "#C9D2DA", 0.35, metal=0.6), r=0.03, ink=0.008)
box("fridgeline", 2.35, 3.05, 1.73, 1.76, 1.45, 1.48, STEELD)
beam("fridgehandle", (2.45, 1.72, 1.05), (2.45, 1.72, 1.38), 0.018, STEELD, 8)
# pendant lamps
for i, px in enumerate((-0.65, 0.65)):
    beam(f"pendcord{i}", (px, 0.15, 3.6), (px, 0.15, 2.95), 0.012, DARK, 6)
    shade = lcyl(f"pendshade{i}", 0.3, 0.26, TEAL, r_top=0.09, ink=0.008); shade.location = (px, 0.15, 2.82)
    bulb = ball(f"pendbulb{i}", 0.07, M(f"bulbM{i}", "#FFD9A0", 0.3, emit=3.0)); bulb.location = (px, 0.15, 2.68)
    ld = bpy.data.lights.new(f"pendL{i}", "POINT"); ld.color = srgb("#FFC98A"); ld.energy = 0
    ld.shadow_soft_size = 0.3; ld.use_shadow = False
    lo = link(bpy.data.objects.new(f"pendL{i}", ld)); lo.location = (px, -0.1, 2.55)
    LAMPS.append(ld)

# oven unit, back-right (door opens toward camera)
oven = grp("oven", (1.62, 2.02, 0))
put(rbox("ovenbody", -0.48, 0.48, -0.3, 0.3, 0.08, 1.78, STEEL, r=0.03, ink=0.01), oven)
put(box("ovencavity", -0.36, 0.36, -0.31, 0.18, 0.62, 1.28, M("cavityM", "#241A16", 0.7, emit=0.25)), oven)
oven_glow = put(box("ovenglow", -0.34, 0.34, 0.1, 0.17, 0.64, 1.26, M("glowM", "#FF8A3A", 0.6, emit=0.0)), oven)
put(box("ovenpanel", -0.48, 0.48, -0.32, -0.29, 1.42, 1.74, DARK), oven)
oven_knob = put(lcyl("ovenknob", 0.07, 0.06, RED, ink=0.006), oven, (-0.24, -0.35, 1.58), r=(90, 0, 0))
put(lcyl("ovenknob2", 0.07, 0.06, STEELD, ink=0.006), oven, (0.08, -0.35, 1.58), r=(90, 0, 0))
put(box("ovendisplay", 0.2, 0.42, -0.33, -0.3, 1.52, 1.66, M("dispM", "#FFB85A", 0.4, emit=1.8)), oven)
for i in range(4):
    put(lcyl(f"ovenburner{i}", 0.1, 0.02, DARK), oven, (-0.24 + (i % 2) * 0.48, -0.13 + (i // 2) * 0.3, 1.8))
oven_door = grp("ovenDoor", (1.62, 1.7, 0.58))
put(rbox("doorpanel", -0.44, 0.44, -0.035, 0.035, 0.02, 0.78, STEELD, r=0.02, ink=0.008), oven_door)
put(box("doorglass", -0.32, 0.32, -0.045, -0.02, 0.16, 0.64, M("glassM", "#3A2A20", 0.2, emit=0.35, alpha=0.72)), oven_door)
put(lcyl("doorhandle", 0.025, 0.8, STEEL), oven_door, (0, -0.09, 0.72), r=(0, 90, 0))

# stainless work island (open frame so chef legs/shoes stay visible)
box("islandtop", -1.02, 1.02, -0.42, 0.44, 0.88, 0.94, STEEL)
box("islandedge", -1.02, 1.02, -0.44, -0.4, 0.8, 0.94, STEELD)
for i, (lx, ly) in enumerate(((-0.94, -0.32), (0.94, -0.32), (-0.94, 0.36), (0.94, 0.36))):
    box(f"islandleg{i}", lx - 0.035, lx + 0.035, ly - 0.035, ly + 0.035, 0, 0.88, STEELD)
box("islandshelf", -0.97, 0.97, -0.36, 0.4, 0.22, 0.26, STEELD)
for i, bx in enumerate((-0.66, -0.22, 0.22, 0.66)):
    b = lcyl(f"shelfbowl{i}", 0.17, 0.11, M(f"shelfM{i}", ["#E8B84A", "#7FB3A8", "#C86A4A", "#E4D4B4"][i], 0.5), r_top=0.2, ink=0.005)
    b.location = (bx, 0.08, 0.32)
TOP = 0.94

# ---------------------------------------------------------------- ingredients
def bowl_prop(name, p, r, h, mat, fill_hex, fill_h=0.75):
    g = grp(name, p)
    put(lcyl(name + "bowl", r * 0.72, h, mat, r_top=r, ink=0.007), g, (0, 0, h / 2))
    put(lcyl(name + "fill", r * 0.88, 0.03, M(name + "fillM", fill_hex, 0.9)), g, (0, 0, h * fill_h))
    put(lcyl(name + "rim", r * 1.02, 0.025, mat), g, (0, 0, h))
    return g
ING = {}
ING['flour'] = bowl_prop("ingFlour", (-0.8, 0.3, TOP), 0.21, 0.17, M("flourBowlM", "#E8B84A", 0.5), "#FFFFFF")
put(ball("flourmound", 0.15, WHITE), ING['flour'], (0, 0, 0.16), sc=(1, 1, 0.55))
jug = grp("ingWater", (-0.53, 0.32, TOP)); ING['water'] = jug
put(lcyl("jugbody", 0.11, 0.26, M("jugM", "#BFE0EE", 0.25, alpha=0.75), r_top=0.085, ink=0.006), jug, (0, 0, 0.13))
put(lcyl("jugwater", 0.095, 0.19, M("waterM", "#5AA8D8", 0.2, alpha=0.85), r_top=0.075), jug, (0, 0, 0.1))
put(lbox("jughandle", 0.03, 0.03, 0.16, STEELD), jug, (0.13, 0, 0.15))
ING['yeast'] = bowl_prop("ingYeast", (-0.31, 0.34, TOP), 0.1, 0.09, M("yeastBowlM", "#C86A4A", 0.5), "#D8B878")
ING['sugar'] = bowl_prop("ingSugar", (-0.11, 0.34, TOP), 0.12, 0.11, M("sugarBowlM", "#7FB3A8", 0.5), "#FFFFFF")
ING['salt'] = bowl_prop("ingSalt", (0.09, 0.36, TOP), 0.085, 0.08, M("saltBowlM", "#8A84A0", 0.5), "#FFFFFF")
ING['milk'] = bowl_prop("ingMilk", (0.3, 0.34, TOP), 0.12, 0.11, M("milkBowlM", "#E4A0B4", 0.5), "#FFF6E0")
butter = grp("ingButter", (0.52, 0.34, TOP)); ING['butter'] = butter
put(lbox("butterdish", 0.3, 0.18, 0.03, WHITE), butter, (0, 0, 0.015))
put(rbox("butterblock", -0.11, 0.11, -0.06, 0.06, 0.03, 0.13, M("butterM", "#FFD95A", 0.45, emit=0.12), r=0.02, ink=0.006), butter)
egg_g = grp("ingEgg", (0.76, 0.32, TOP)); ING['egg'] = egg_g
put(lcyl("eggcup", 0.07, 0.06, RED, r_top=0.09, ink=0.006), egg_g, (0, 0, 0.03))
egg_ball = put(ball("eggball", 0.075, M("eggM", "#F6E3C2", 0.5), ink=0.006), egg_g, (0, 0, 0.13), sc=(0.85, 0.85, 1.1))
ING_HOME = {k: tuple(v.location) for k, v in ING.items()}

# stand mixer (left of work centre)
mixer = grp("mixer", (-0.52, 0.3, TOP))
put(rbox("mixbase", -0.2, 0.2, -0.16, 0.16, 0, 0.07, RED, r=0.02, ink=0.008), mixer)
put(rbox("mixcol", -0.2, -0.08, -0.12, 0.12, 0.07, 0.52, RED, r=0.02, ink=0.008), mixer)
mix_head = grp("mixHead", (-0.52, 0.3, TOP + 0.52))
put(rbox("mixheadbox", -0.22, 0.24, -0.13, 0.13, -0.02, 0.17, RED, r=0.04, ink=0.008), mix_head)
put(ball("mixknob", 0.045, DARK), mix_head, (0.16, -0.15, 0.08))
mix_bowl = grp("mixBowl", (-0.34, 0.3, TOP + 0.07))
put(lcyl("mixbowlbody", 0.17, 0.24, STEEL, r_top=0.24, ink=0.008), mix_bowl, (0, 0, 0.12))
put(lcyl("mixbowlrim", 0.25, 0.03, STEELD), mix_bowl, (0, 0, 0.24))
mix_contents = put(ball("mixcontents", 0.19, M("mixContM", "#FFFFFF", 0.9)), mix_bowl, (0, 0, 0.2), sc=(1, 1, 0.4))
mix_hook = grp("mixHook", (-0.34, 0.3, TOP + 0.5))
put(lcyl("hookshaft", 0.022, 0.3, STEELD), mix_hook, (0, 0, -0.15))
put(lbox("hookarm", 0.16, 0.035, 0.035, STEELD), mix_hook, (0.06, 0, -0.3))
put(lbox("hooktip", 0.035, 0.035, 0.14, STEELD), mix_hook, (0.13, 0, -0.24))
show(mixer, -45); show(mix_head, -45); show(mix_bowl, -45); show(mix_hook, -45)

# streams / particles
def stream(name, p, hexc, r=0.035):
    o = lcyl(name, r, 0.42, M(name + "M", hexc, 0.3, alpha=0.8), r_top=r * 1.7)
    o.location = p; return o
flour_stream = stream("flourStream", (-0.34, 0.3, TOP + 0.55), "#FFFFFF", 0.05)
water_stream = stream("waterStream", (-0.34, 0.3, TOP + 0.55), "#5AA8D8", 0.028)
sprinkles = []
for i in range(14):
    sp_ = ball(f"sprinkle{i}", 0.016, M(f"sprM{i}", "#D8B878", 0.8))
    sp_.location = (-0.34 + RND.uniform(-0.13, 0.13), 0.3 + RND.uniform(-0.1, 0.1), TOP + 0.62)
    sprinkles.append(sp_)
egg_half_l = ball("eggHalfL", 0.07, M("shellM", "#F6E3C2", 0.5), ink=0.006)
egg_half_r = ball("eggHalfR", 0.07, M("shellM2", "#F6E3C2", 0.5), ink=0.006)
yolk = ball("yolk", 0.045, M("yolkM", "#F2A81E", 0.35, emit=0.25))

# dough states
dough_knead = ball("doughKnead", 0.24, DOUGH, ink=0.008); dough_knead.location = (0.18, 0.12, TOP + 0.13)
window_sheet = rbox("windowSheet", -0.2, 0.2, -0.02, 0.02, -0.16, 0.16,
                    M("windowM", "#F7E8C4", 0.6, alpha=0.82), r=0.015, ink=0.005)
window_sheet.location = (0.18, 0.05, 1.32)
oil_bowl = bowl_prop("oilBowl", (0.18, 0.14, TOP), 0.3, 0.22, M("oilBowlM", "#3E6B62", 0.5), "#E8C86A", 0.35)
dough_ball = ball("doughBall", 0.21, DOUGH, ink=0.008); dough_ball.location = (0.18, 0.14, TOP + 0.24)
cloth1 = ball("cloth1", 0.3, mat_stripes("clothM", "#C8322C", "#FFF3D6", 7.0, 0, 0.3, 0.85), ink=0.008)
cloth1.location = (0.18, 0.14, TOP + 0.3); cloth1.scale = (1, 1, 0.55)
dough_flat = rbox("doughFlat", -0.34, 0.34, -0.24, 0.24, 0, 0.09, DOUGH, r=0.035, ink=0.008)
dough_flat.location = (0.18, 0.1, TOP)
dough_piece = ball("doughPiece", 0.15, DOUGH2, ink=0.008); dough_piece.location = (0.62, 0.28, TOP + 0.1)
scraper = grp("scraper", (0.18, 0.1, TOP + 0.16))
put(lbox("scraperblade", 0.2, 0.02, 0.14, STEEL), scraper, (0, 0, 0))
put(lcyl("scrapergrip", 0.028, 0.2, WOODL), scraper, (0, 0, 0.1), r=(0, 90, 0))
pin = grp("rollingPin", (0.18, 0.1, TOP + 0.16))
put(lcyl("pinbody", 0.055, 0.62, WOODL, ink=0.006), pin, (0, 0, 0), r=(0, 90, 0))
put(lcyl("pinhandleL", 0.025, 0.16, M("pinHM", "#8A5A2E", 0.6)), pin, (-0.39, 0, 0), r=(0, 90, 0))
put(lcyl("pinhandleR", 0.025, 0.16, M("pinHM2", "#8A5A2E", 0.6)), pin, (0.39, 0, 0), r=(0, 90, 0))
roll_cyl = lcyl("doughRoll", 0.11, 0.52, DOUGH, ink=0.008)
roll_cyl.location = (0.18, 0.1, TOP + 0.11); roll_cyl.rotation_euler = (0, math.radians(90), 0)
pan = grp("loafPan", (0.6, 0.08, TOP))
put(rbox("panbody", -0.34, 0.34, -0.19, 0.19, 0, 0.24, STEELD, r=0.025, ink=0.009), pan)
put(lbox("panrim", 0.74, 0.44, 0.035, STEEL), pan, (0, 0, 0.25))
pan_dough = put(rbox("panDough", -0.29, 0.29, -0.15, 0.15, 0, 0.16, DOUGH, r=0.06, ink=0.007), pan, (0, 0, 0.14))
cloth2 = ball("cloth2", 0.34, mat_stripes("clothM2", "#2E7D74", "#FFF3D6", 7.0, 0, 0.3, 0.85), ink=0.008)
cloth2.location = (0.6, 0.08, TOP + 0.34); cloth2.scale = (1.15, 0.75, 0.5)
oven_loaf = put(rbox("ovenLoaf", -0.29, 0.29, -0.15, 0.15, 0, 0.2, M("ovenLoafM", "#EFD3A0", 0.8), r=0.07, ink=0.007), pan, (0, 0, 0.16))
rack = grp("coolRack", (-0.45, 0.05, TOP))
for i in range(6):
    put(lbox(f"rackbar{i}", 0.72, 0.025, 0.025, STEELD), rack, (0, -0.2 + i * 0.08, 0.07))
for i, rx in enumerate((-0.32, 0.32)):
    put(lbox(f"rackleg{i}", 0.04, 0.46, 0.07, STEELD), rack, (rx, 0, 0.035))
board = grp("board", (0.22, -0.02, TOP))
put(rbox("boardtop", -0.55, 0.55, -0.3, 0.3, 0, 0.045, WOODL, r=0.02, ink=0.008), board)
loaf = grp("finalLoaf", (0.18, 0.02, TOP + 0.05))
put(rbox("loafbody", -0.34, 0.34, -0.19, 0.19, 0, 0.34, CRUST, r=0.09, ink=0.01), loaf)
put(rbox("loafscore", -0.26, 0.26, -0.05, 0.05, 0.32, 0.37, M("scoreM", "#E8B878", 0.8), r=0.02), loaf)
slices = []
for i in range(4):
    sg = grp(f"slice{i}", (0.62 + i * 0.02, -0.02, TOP + 0.05))
    put(rbox(f"slicecrust{i}", -0.045, 0.045, -0.19, 0.19, 0, 0.34, CRUST, r=0.05, ink=0.007), sg)
    put(rbox(f"slicecrumb{i}", -0.052, -0.04, -0.165, 0.165, 0.025, 0.315, CRUMB, r=0.04), sg)
    for j in range(7):
        put(ball(f"pore{i}_{j}", 0.016, M(f"poreM{i}{j}", "#E4C898", 0.95)), sg,
            (-0.055, RND.uniform(-0.12, 0.12), RND.uniform(0.07, 0.27)), sc=(0.4, 1, 1))
    slices.append(sg)
knife = grp("knife", (0.55, -0.02, TOP + 0.42))
put(lbox("knifeblade", 0.34, 0.015, 0.07, STEEL), knife, (-0.1, 0, 0))
put(lbox("knifeedge", 0.34, 0.016, 0.02, STEELD), knife, (-0.1, 0, -0.045))
put(lcyl("knifehandle", 0.028, 0.2, DARK), knife, (0.17, 0, 0.01), r=(0, 90, 0))

# visibility defaults: stage props appear when needed
for o, f0, f1 in [
        (flour_stream, 505, 550), (water_stream, 725, 775),
        (egg_half_l, 672, 725), (egg_half_r, 672, 725), (yolk, 678, 715),
        (dough_knead, 900, 1260), (window_sheet, 1145, 1235),
        (oil_bowl, 1260, 1560), (dough_ball, 1230, 1620),
        (cloth1, 1365, 1545), (dough_flat, 1620, 1860), (dough_piece, 1660, 2160),
        (scraper, 1620, 1690), (pin, 1680, 1780), (roll_cyl, 1770, 1920),
        (pan, 1845, 2660), (pan_dough, 1890, 2400), (cloth2, 1920, 2130),
        (oven_loaf, 2385, 2660), (rack, 2560, 3000), (board, 2660, 3000),
        (loaf, 2620, 3000), (knife, 2685, 2840)]:
    show(o, f0, f1)
for sp_ in sprinkles: show(sp_, 618, 658)
for sg in slices: show(sg, 2720, 3000)

look_at(-40, "warm"); look_at(TOTAL, "warm")
jkey(cam, "location", s, Vector((0, 0, 0)))

# ---------------------------------------------------------------- camera
BEATS = [
    (0,    (0.0, -3.05, 1.72), (0.0, 0.3, 1.14), 35),
    (480,  (-0.3, -2.9, 1.7), (-0.28, 0.28, 1.12), 36),
    (900,  (0.18, -2.85, 1.72), (0.14, 0.25, 1.1), 36),
    (1260, (0.12, -2.9, 1.7), (0.12, 0.28, 1.12), 36),
    (1560, (0.22, -2.85, 1.72), (0.2, 0.25, 1.1), 36),
    (1920, (0.4, -2.9, 1.7), (0.38, 0.28, 1.14), 36),
    (2160, (0.8, -3.1, 1.75), (0.82, 0.55, 1.16), 34),
    (2580, (0.05, -2.8, 1.7), (0.05, 0.25, 1.1), 37),
    (2820, (0.12, -2.6, 1.68), (0.12, 0.22, 1.12), 38),
]
cam_keys(s, [(0, BEATS[0][1], BEATS[0][2], 0, "S")], lens=BEATS[0][3])
for i, (f, cp, tp, lens) in enumerate(BEATS):
    endf = BEATS[i + 1][0] - 8 if i + 1 < len(BEATS) else TOTAL
    push = Vector(cp) + (Vector(tp) - Vector(cp)) * 0.055
    if i > 0:
        pf, pcp, ptp, plens = BEATS[i - 1]
        ppush = Vector(pcp) + (Vector(ptp) - Vector(pcp)) * 0.055
        key(rig, "location", G(s, f - 8), ppush); key(tgt, "location", G(s, f - 8), Vector(ptp))
        key(cam_d, "lens", G(s, f - 8), plens); CAM_MODES[G(s, f - 8)] = "SINE"
    key(rig, "location", G(s, f), Vector(cp)); key(tgt, "location", G(s, f), Vector(tp))
    key(cam, "rotation_euler", G(s, f), 0.0, 2); key(cam_d, "lens", G(s, f), lens)
    CAM_MODES[G(s, f)] = "SINE"
    key(rig, "location", G(s, endf), push); key(tgt, "location", G(s, endf), Vector(tp))
    CAM_MODES[G(s, endf)] = "SINE"
    focus_keys(s, [(f, tp), (endf, tp)])

# ---------------------------------------------------------------- chef base
chef.off(s)
chef.place(s, (0, 0.58, 0), facing=1, arms="wave0", face="happy")
chef.legs(s, -45, "stand")
for f in (420, 1080, 1740, 2340, 2880):
    chef.blink(s, f, "happy")

# ================================================================ TAHAP 1 bahan
cycle(0, 72, ["wave0", "wave1"], 9)
chef.face(s, 0, "happy")
order = ['flour', 'water', 'yeast', 'sugar', 'salt', 'milk', 'butter', 'egg']
for i, name in enumerate(order):
    f0 = 75 + i * 48
    g = ING[name]; home = ING_HOME[name]
    side = 1 if i % 2 == 0 else -1
    chef.pose(s, f0, "presentR" if side > 0 else "presentL")
    chef.face(s, f0, "happy" if i % 2 == 0 else "smug")
    chef.lean(s, f0 + 6, 3 * side); chef.lean(s, f0 + 40, 0)
    loc(g, [(f0, home), (f0 + 12, (0.38 * side, -0.05, 1.28)), (f0 + 34, (0.38 * side, -0.08, 1.32)),
            (f0 + 46, home)])
    scl(g, [(f0, 1.0), (f0 + 12, 1.55), (f0 + 34, 1.6), (f0 + 46, 1.0)])
    rot(g, [(f0, (0, 0, 0)), (f0 + 12, (0, 0, -6 * side)), (f0 + 34, (0, 0, 6 * side)), (f0 + 46, (0, 0, 0))])
chef.pose(s, 462, "pointR"); chef.face(s, 462, "happy"); chef.lean(s, 470, 0)

# ================================================================ TAHAP 2 campur
loc(chef.root, [(480, (0, 0.58, 0)), (510, (-0.32, 0.58, 0)), (880, (-0.32, 0.58, 0)), (905, (0, 0.58, 0))])
chef.legs(s, 484, "a"); chef.legs(s, 496, "b"); chef.legs(s, 508, "stand")
chef.legs(s, 884, "a"); chef.legs(s, 896, "b"); chef.legs(s, 905, "stand")
# tepung dituang ke mangkuk mixer
cycle(480, 555, ["pour0", "pour1", "pour2", "pour1"], 8); sway(480, 550, 3, 12)
loc(ING['flour'], [(480, ING_HOME['flour']), (500, (-0.34, 0.28, 1.62)), (545, (-0.34, 0.28, 1.62)),
                   (565, (-0.88, 0.36, TOP))])
rot(ING['flour'], [(480, (0, 0, 0)), (508, (0, 0, -115)), (540, (0, 0, -125)), (560, (0, 0, 0))])
scl(flour_stream, [(500, (0.2, 0.2, 0.2)), (512, (1, 1, 1)), (542, (1, 1, 1)), (552, (0.1, 0.1, 0.1))])
dust(s, 520, (-0.34, 0.25, 1.35), n=3, size=0.4)
scl(mix_contents, [(480, (0.2, 0.2, 0.1)), (545, (1, 1, 0.45))])
# gula + susu bubuk
cycle(555, 615, ["pour0", "pour1", "pour2"], 8)
loc(ING['sugar'], [(555, ING_HOME['sugar']), (572, (-0.34, 0.28, 1.58)), (592, (-0.34, 0.28, 1.58)),
                   (605, (-0.72, 0.38, TOP))])
rot(ING['sugar'], [(555, (0, 0, 0)), (578, (0, 0, -120)), (600, (0, 0, 0))])
loc(ING['milk'], [(580, ING_HOME['milk']), (595, (-0.34, 0.28, 1.58)), (608, (-0.34, 0.28, 1.58)),
                  (618, (-0.55, 0.4, TOP))])
rot(ING['milk'], [(580, (0, 0, 0)), (600, (0, 0, -120)), (614, (0, 0, 0))])
# ragi ditabur
cycle(615, 660, ["sprinkle0", "sprinkle1", "sprinkle2", "sprinkle1"], 6)
loc(ING['yeast'], [(615, ING_HOME['yeast']), (628, (-0.1, 0.1, 1.3)), (652, (-0.1, 0.1, 1.3)),
                   (665, (-0.38, 0.4, TOP))])
for i, sp_ in enumerate(sprinkles):
    x0, y0 = sp_.location.x, sp_.location.y
    loc(sp_, [(618 + i % 5, (x0, y0, TOP + 0.66)), (640 + i % 5, (x0, y0, TOP + 0.34)),
              (642 + i % 5, (x0, y0, TOP + 0.66)), (658, (x0, y0, TOP + 0.36))])
# telur dipecah
chef.pose(s, 660, "crack0"); chef.face(s, 660, "smug")
loc(ING['egg'], [(660, ING_HOME['egg']), (675, (0.68, 0.38, TOP))])
loc(egg_ball, [(660, (0, 0, 0.13)), (672, (0, 0, 0.13))])
show(egg_ball, -45, 672)
loc(egg_half_l, [(672, (-0.36, 0.28, 1.52)), (700, (-0.5, 0.26, 1.56)), (722, (-0.62, 0.3, 1.2))])
loc(egg_half_r, [(672, (-0.32, 0.28, 1.52)), (700, (-0.18, 0.26, 1.56)), (722, (-0.05, 0.3, 1.2))])
scl(egg_half_l, [(672, (0.7, 0.7, 0.9))]); scl(egg_half_r, [(672, (0.7, 0.7, 0.9))])
rot(egg_half_l, [(672, (0, 0, 40)), (700, (0, 0, 75))]); rot(egg_half_r, [(672, (0, 0, -40)), (700, (0, 0, -75))])
cycle(672, 722, ["crack0", "crack1", "crack2"], 9)
loc(yolk, [(678, (-0.34, 0.28, 1.5)), (705, (-0.34, 0.28, 1.28)), (714, (-0.34, 0.28, 1.24))])
# air hangat sedikit-sedikit
cycle(722, 782, ["pour0", "pour1", "pour2", "pour1"], 8)
loc(ING['water'], [(722, ING_HOME['water']), (738, (-0.3, 0.26, 1.66)), (768, (-0.3, 0.26, 1.66)),
                   (785, (-0.9, 0.34, TOP))])
rot(ING['water'], [(722, (0, 0, 0)), (745, (0, 0, -72)), (765, (0, 0, -82)), (782, (0, 0, 0))])
scl(water_stream, [(738, (0.2, 0.2, 0.2)), (748, (1, 1, 1)), (768, (1, 1, 1)), (778, (0.1, 0.1, 0.1))])
# mixer kecepatan rendah
cycle(782, 828, ["mix0", "mix1", "mix2", "mix1"], 8); chef.face(s, 782, "smug")
rot(mix_head, [(782, (0, 0, 0)), (795, (0, 0, 0))])
for f in range(790, 905, 15):
    K(mix_hook, "rotation_euler", f, math.radians((f - 790) * 14), 2)
    K(mix_contents, "rotation_euler", f, math.radians((f - 790) * 7), 2)
scl(mix_contents, [(790, (1, 1, 0.45)), (850, (0.92, 0.92, 0.62)), (900, (0.85, 0.85, 0.78))])
mix_contents.data.materials[0] = M("mixDoughM", "#F3DFB8", 0.85)
# garam + mentega, kecepatan naik
cycle(828, 872, ["sprinkle0", "sprinkle1", "pour1", "pour2"], 8)
loc(ING['salt'], [(828, ING_HOME['salt']), (842, (-0.12, 0.12, 1.32)), (858, (-0.12, 0.12, 1.32)),
                  (870, (-0.2, 0.4, TOP))])
loc(ING['butter'], [(845, ING_HOME['butter']), (860, (-0.34, 0.26, 1.55)), (878, (-0.34, 0.26, 1.5)),
                    (892, (0.45, 0.4, TOP))])
rot(ING['butter'], [(845, (0, 0, 0)), (868, (0, 0, -95)), (888, (0, 0, 0))])
cycle(872, 900, ["mix0", "mix1", "mix2"], 7); chef.face(s, 872, "happy")
loc(mix_bowl, [(895, (-0.34, 0.3, TOP + 0.07)), (915, (-0.85, 0.35, TOP))])
loc(mixer, [(895, (-0.52, 0.3, TOP)), (920, (-0.95, 0.38, TOP))])
loc(mix_head, [(895, (-0.52, 0.3, TOP + 0.52)), (920, (-0.95, 0.38, TOP + 0.52))])
loc(mix_hook, [(895, (-0.34, 0.3, TOP + 0.5)), (920, (-0.77, 0.38, TOP + 0.5))])

# ================================================================ TAHAP 3 uleni
chef.face(s, 900, "happy")
cycle(900, 1140, ["knead0", "knead1", "knead2", "knead3"], 6); sway(900, 1135, 5, 12)
for f in range(900, 1141, 24):
    scl(dough_knead, [(f, (1.0, 1.0, 0.72)), (f + 12, (1.18, 1.1, 0.52)), (f + 24, (1.0, 1.0, 0.72))])
    rot(dough_knead, [(f, (0, 0, f % 90)), (f + 24, (0, 0, (f % 90) + 28))])
dust(s, 960, (0.18, 0.1, 1.15), n=3, size=0.35)
# windowpane
chef.pose(s, 1140, "window0"); chef.face(s, 1140, "sus")
cycle(1145, 1235, ["window0", "window1", "window2", "window1"], 11)
scl(window_sheet, [(1145, (0.55, 1, 0.8)), (1185, (1.0, 1, 1.0)), (1215, (1.25, 1, 1.12)), (1235, (0.7, 1, 0.85))])
loc(window_sheet, [(1145, (0.18, 0.05, 1.26)), (1215, (0.18, 0.02, 1.36)), (1235, (0.18, 0.05, 1.28))])
scl(dough_knead, [(1140, (0.75, 0.75, 0.55)), (1235, (0.75, 0.75, 0.55)), (1255, (0.9, 0.9, 0.8))])
# bulatkan
cycle(1235, 1260, ["round0", "round1", "round2", "round3"], 6); chef.face(s, 1235, "happy")

# ================================================================ TAHAP 4 fermentasi 1
cycle(1260, 1320, ["grease0", "grease1", "grease2", "grease1"], 7); chef.face(s, 1260, "happy")
loc(dough_ball, [(1230, (0.18, 0.12, TOP + 0.16)), (1320, (0.18, 0.12, TOP + 0.16)),
                 (1355, (0.18, 0.14, TOP + 0.26)), (1560, (0.18, 0.14, TOP + 0.3)),
                 (1620, (0.18, 0.1, TOP + 0.14))])
scl(dough_ball, [(1230, (0.9, 0.9, 0.8)), (1425, (0.95, 0.95, 0.85)),
                 (1530, (1.55, 1.55, 1.45)), (1560, (1.6, 1.6, 1.5)), (1620, (1.35, 1.35, 0.7))])
cycle(1320, 1365, ["round0", "round1", "round2", "round3"], 6)
cycle(1365, 1425, ["cloth0", "cloth1", "cloth2", "cloth1"], 9)
loc(cloth1, [(1365, (0.18, -0.15, 1.62)), (1400, (0.18, 0.1, TOP + 0.42)), (1425, (0.18, 0.14, TOP + 0.34)),
             (1530, (0.18, 0.14, TOP + 0.52)), (1545, (0.75, 0.35, TOP + 0.12))])
scl(cloth1, [(1365, (1, 1, 0.4)), (1425, (1, 1, 0.55)), (1530, (1.35, 1.35, 0.85)), (1545, (0.9, 0.9, 0.35))])
chef.pose(s, 1425, "hip"); chef.face(s, 1425, "smug")
cycle(1440, 1530, ["hip", "pointR", "hip", "pointL"], 22)
for f in range(1425, 1531, 15):
    K(clock_m, "rotation_euler", f, math.radians(-(f - 1425) * 6), 1)
    K(clock_h, "rotation_euler", f, math.radians(-(f - 1425) * 0.8), 1)
chef.pose(s, 1530, "cloth1"); chef.face(s, 1535, "shock"); chef.pose(s, 1548, "up"); chef.face(s, 1555, "happy")

# ================================================================ TAHAP 5 bentuk
cycle(1560, 1620, ["flat0", "flat1", "flat2", "flat1"], 8); chef.face(s, 1560, "happy"); sway(1560, 1615, 4, 12)
loc(oil_bowl, [(1560, (0.18, 0.14, TOP)), (1585, (-0.75, 0.42, TOP))])
# bagi adonan pakai scraper
cycle(1620, 1680, ["scrape0", "scrape1", "scrape2", "scrape1"], 7)
loc(scraper, [(1620, (0.18, 0.1, TOP + 0.22)), (1645, (0.18, 0.1, TOP + 0.1)),
              (1665, (0.42, 0.18, TOP + 0.16)), (1685, (0.8, 0.36, TOP + 0.08))])
rot(scraper, [(1620, (0, 0, 0)), (1645, (18, 0, 0)), (1665, (-12, 0, 0))])
loc(dough_piece, [(1660, (0.45, 0.16, TOP + 0.1)), (1690, (0.62, 0.28, TOP + 0.1))])
scl(dough_flat, [(1620, (0.72, 0.8, 1.5)), (1680, (0.85, 0.9, 1.1)), (1770, (1.12, 1.08, 0.62)),
                 (1830, (0.75, 0.8, 0.55)), (1860, (0.3, 0.45, 0.4))])
# pipihkan pakai rolling pin
cycle(1680, 1770, ["flat0", "flat1", "flat2", "flat1"], 7); sway(1680, 1765, 4, 11)
loc(pin, [(1680, (0.18, 0.26, TOP + 0.15)), (1710, (0.18, -0.08, TOP + 0.13)),
          (1740, (0.18, 0.26, TOP + 0.15)), (1770, (0.18, -0.05, TOP + 0.13)),
          (1790, (-0.7, 0.42, TOP + 0.06))])
for f in range(1680, 1771, 15):
    K(pin, "rotation_euler", f, math.radians((f - 1680) * 9), 0)
# gulung rapi
cycle(1770, 1860, ["roll0", "roll1", "roll2", "roll3", "roll2", "roll1"], 8); chef.face(s, 1770, "smug")
scl(roll_cyl, [(1770, (0.45, 0.45, 0.8)), (1820, (0.8, 0.8, 0.95)), (1860, (1, 1, 1)),
               (1895, (1, 1, 1)), (1915, (0.6, 0.6, 0.8))])
loc(roll_cyl, [(1770, (0.18, -0.02, TOP + 0.08)), (1820, (0.18, 0.1, TOP + 0.11)),
               (1860, (0.18, 0.18, TOP + 0.12)), (1895, (0.5, 0.12, TOP + 0.3)),
               (1915, (0.6, 0.08, TOP + 0.3))])
rot(roll_cyl, [(1770, (0, 90, 0)), (1860, (260, 90, 0))])
# oles loyang + masukkan gulungan
cycle(1845, 1895, ["grease0", "grease1", "grease2"], 7)
loc(pan, [(1845, (0.92, 0.28, TOP)), (1870, (0.6, 0.08, TOP))])
chef.pose(s, 1895, "holdWide"); chef.face(s, 1895, "happy")
scl(pan_dough, [(1890, (0.7, 0.7, 0.6)), (1915, (1, 1, 0.75)), (1980, (1, 1, 0.8)),
                (2100, (1.04, 1.05, 1.55)), (2160, (1.05, 1.06, 1.65)), (2385, (1.05, 1.06, 1.8))])

# ================================================================ TAHAP 6 fermentasi 2
loc(chef.root, [(1920, (0, 0.58, 0)), (1950, (0.45, 0.58, 0)), (2130, (0.45, 0.58, 0)), (2160, (0.2, 0.58, 0))])
chef.legs(s, 1924, "a"); chef.legs(s, 1936, "b"); chef.legs(s, 1948, "stand")
cycle(1920, 1980, ["cloth0", "cloth1", "cloth2", "cloth1"], 9); chef.face(s, 1920, "happy")
loc(cloth2, [(1920, (0.6, -0.18, 1.66)), (1955, (0.6, 0.05, TOP + 0.5)), (1980, (0.6, 0.08, TOP + 0.36)),
             (2100, (0.6, 0.08, TOP + 0.55)), (2130, (0.92, 0.34, TOP + 0.12))])
scl(cloth2, [(1920, (1.15, 0.75, 0.4)), (1980, (1.15, 0.75, 0.5)), (2100, (1.22, 0.8, 0.8)),
             (2130, (0.85, 0.6, 0.32))])
chef.pose(s, 1980, "hip"); chef.face(s, 1980, "smug")
cycle(1995, 2100, ["hip", "pointR", "hip", "workA"], 24)
for f in range(1980, 2101, 15):
    K(clock_m, "rotation_euler", f, math.radians(-630 - (f - 1980) * 5), 1)
    K(clock_h, "rotation_euler", f, math.radians(-84 - (f - 1980) * 0.7), 1)
chef.pose(s, 2100, "cloth1"); chef.face(s, 2110, "happy"); chef.pose(s, 2145, "pointR")

# ================================================================ TAHAP 7 panggang
# panaskan oven, putar knob
cycle(2160, 2220, ["mix0", "mix1", "mix2"], 9); chef.face(s, 2160, "smug")
loc(chef.root, [(2160, (0.2, 0.58, 0)), (2190, (0.95, 1.05, 0)), (2220, (0.95, 1.05, 0))])
chef.legs(s, 2164, "a"); chef.legs(s, 2178, "b"); chef.legs(s, 2190, "stand")
rot(oven_knob, [(2185, (90, 0, 0)), (2215, (90, 0, 140))])
glow_mat = oven_glow.data.materials[0].node_tree.nodes["Principled BSDF"]
K(glow_mat.inputs["Emission Strength"], "default_value", 2185, 0.0)
K(glow_mat.inputs["Emission Strength"], "default_value", 2240, 2.6)
K(glow_mat.inputs["Emission Strength"], "default_value", 2560, 2.6)
K(glow_mat.inputs["Emission Strength"], "default_value", 2620, 0.4)
# ambil loyang, bawa ke oven
loc(chef.root, [(2220, (0.95, 1.05, 0)), (2250, (0.45, 0.58, 0)), (2280, (0.45, 0.58, 0)),
                (2330, (1.05, 1.02, 0)), (2400, (1.05, 1.02, 0)), (2460, (0.45, 0.6, 0)),
                (2490, (0.45, 0.6, 0)), (2540, (1.05, 1.02, 0)), (2580, (0.35, 0.58, 0))])
for f, lg in ((2224, "a"), (2238, "b"), (2250, "stand"), (2284, "a"), (2300, "b"), (2316, "a"),
              (2330, "stand"), (2404, "a"), (2424, "b"), (2444, "a"), (2460, "stand"),
              (2494, "a"), (2514, "b"), (2534, "a"), (2545, "stand"), (2562, "a"), (2574, "b"), (2582, "stand")):
    chef.legs(s, f, lg)
chef.pose(s, 2255, "holdWide"); chef.face(s, 2255, "happy")
loc(pan, [(2220, (0.6, 0.08, TOP)), (2275, (0.6, 0.08, TOP)), (2295, (0.6, 0.2, 1.18)),
          (2335, (1.45, 0.85, 1.12)), (2360, (1.62, 1.55, 0.92)), (2385, (1.62, 1.98, 0.9)),
          (2490, (1.62, 1.98, 0.9)), (2525, (1.62, 1.45, 0.98)), (2560, (1.15, 0.55, 1.15)),
          (2590, (0.45, 0.12, TOP)), (2640, (0.45, 0.12, TOP)), (2660, (0.88, 0.36, TOP))])
chef.pose(s, 2290, "holdWide"); cycle(2335, 2385, ["mittReach", "holdWide"], 12)
# pintu oven buka-tutup
rot(oven_door, [(2160, (0, 0, 0)), (2310, (0, 0, 0)), (2345, (78, 0, 0)), (2395, (78, 0, 0)),
                (2425, (0, 0, 0)), (2495, (0, 0, 0)), (2520, (78, 0, 0)), (2575, (78, 0, 0)),
                (2600, (0, 0, 0))])
chef.pose(s, 2340, "mittReach"); chef.face(s, 2340, "sus")
chef.pose(s, 2400, "hip"); chef.face(s, 2400, "smug")
cycle(2425, 2490, ["hip", "pointR", "hip", "workB"], 20)
# adonan di oven mengembang + cokelat keemasan (terlihat lewat kaca)
loaf_mat = oven_loaf.data.materials[0].node_tree.nodes["Principled BSDF"]
for f, hexc in ((2385, "#EFD3A0"), (2440, "#E3AC62"), (2490, "#C47A34")):
    K(loaf_mat.inputs["Base Color"], "default_value", f, (*srgb(hexc), 1))
scl(oven_loaf, [(2385, (1, 1, 0.9)), (2490, (1.05, 1.06, 1.35)), (2660, (1.05, 1.06, 1.35))])
# sarung tangan panas, keluarkan
chef.pose(s, 2490, "mittUp"); chef.face(s, 2490, "happy")
cycle(2510, 2590, ["mittReach", "mittHold", "mittReach", "mittHold"], 10)
dust(s, 2535, (1.62, 1.35, 1.25), n=4, size=0.5)
chef.pose(s, 2590, "mittHold"); chef.face(s, 2590, "happy")

# ================================================================ TAHAP 8 pendinginan + potong
loc(chef.root, [(2580, (0.35, 0.58, 0)), (2620, (-0.1, 0.58, 0)), (2820, (-0.1, 0.58, 0)),
                (2910, (0.1, 0.58, 0)), (3000, (0.1, 0.58, 0))])
chef.legs(s, 2586, "a"); chef.legs(s, 2602, "b"); chef.legs(s, 2618, "stand")
cycle(2590, 2640, ["mittHold", "mittReach"], 12)
loc(rack, [(2560, (-0.45, 0.05, TOP))])
loc(loaf, [(2620, (0.45, 0.12, TOP + 0.28)), (2650, (-0.45, 0.05, TOP + 0.1)),
           (2685, (-0.45, 0.05, TOP + 0.1)), (2710, (0.12, 0.02, TOP + 0.05)),
           (2820, (0.02, 0.02, TOP + 0.05)), (2860, (0.32, -0.22, 1.02)),
           (2910, (0.34, -0.24, 1.06)), (2945, (-0.05, 0.02, TOP + 0.05)), (3000, (-0.05, 0.02, TOP + 0.05))])
rot(loaf, [(2620, (0, 0, 0)), (2650, (0, 0, 180)), (2685, (0, 0, 180)), (2710, (0, 0, 0)),
           (2860, (0, 0, -4)), (2910, (0, 0, 4)), (2945, (0, 0, 0))])
chef.pose(s, 2645, "mittUp"); chef.face(s, 2645, "happy")
cycle(2650, 2685, ["workA", "workB", "workC"], 8)
dust(s, 2660, (-0.45, 0.0, 1.35), n=4, size=0.45)
dust(s, 2695, (0.18, 0.0, 1.4), n=3, size=0.4)
# potong roti, irisan terpisah
chef.face(s, 2685, "smug")
cycle(2685, 2820, ["cut0", "cut1", "cut2", "cut3", "cut2", "cut1"], 6); sway(2685, 2815, 3, 12)
for f in range(2685, 2821, 18):
    loc(knife, [(f, (0.52, -0.02, TOP + 0.46)), (f + 9, (0.62, -0.02, TOP + 0.34)), (f + 18, (0.52, -0.02, TOP + 0.46))])
    rot(knife, [(f, (0, -6, 0)), (f + 9, (0, 8, 0)), (f + 18, (0, -6, 0))])
for i, sg in enumerate(slices):
    f0 = 2720 + i * 24
    loc(sg, [(f0, (0.42 - i * 0.02, 0.02, TOP + 0.05)), (f0 + 18, (0.48 + i * 0.1, -0.04, TOP + 0.05)),
             (2945, (0.48 + i * 0.1, -0.04, TOP + 0.05)), (2975, (0.44 + i * 0.12, -0.1, TOP + 0.05))])
    rot(sg, [(f0, (0, 0, 0)), (f0 + 18, (0, -14 - i * 4, 0)), (2975, (0, -18 - i * 4, 0))])
loc(knife, [(2820, (0.52, -0.02, TOP + 0.46)), (2840, (0.82, 0.3, TOP + 0.06))])

# ================================================================ TAHAP 9 hasil akhir
chef.pose(s, 2825, "liftLoaf"); chef.face(s, 2825, "happy"); chef.lean(s, 2860, 3); chef.lean(s, 2910, -3)
chef.pose(s, 2945, "presentR"); chef.face(s, 2945, "smug")
chef.pose(s, 2972, "thumbs"); chef.face(s, 2972, "happy")
cycle(2982, 3000, ["wave0", "wave1"], 9)
dust(s, 2900, (0.1, -0.25, 1.55), n=3, size=0.4)
log("scene built, total", TOTAL)
