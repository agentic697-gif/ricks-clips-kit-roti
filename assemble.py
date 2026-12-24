"""Assemble build.py from ricks-clips-kit parts + own scene.py (roti tawar).
Kit parts used as-is; only LEN, render samples and chunk output mode patched."""
import ast, os
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "kit-src")
def rd(p): return open(os.path.join(KIT, p)).read()

head = rd("kit/part_head.py").replace(
    "LEN = {1: 94, 2: 89, 3: 99, 4: 91, 5: 96, 6: 96, 7: 55, 8: 97, 9: 144, 10: 58, 11: 145, 12: 105}",
    "LEN = {1: 3000}")
head = head.replace('tryset(ee, "taa_render_samples", 32)', 'tryset(ee, "taa_render_samples", 4)')
head = head.replace("HEADS = 1.2", "HEADS = 1.02")
tail = rd("kit/part_tail.py").replace('f"tower_{TAG}.blend"', 'f"roti_{TAG}.blend"')
i = tail.index('        for s in (int(x) for x in ARG.split(",")):')
j = tail.index("except Exception:", i)
tail = tail[:i] + '''        for chunk in ARG.split(","):
            a, b = (int(x) for x in chunk.split("-"))
            sc.frame_start, sc.frame_end = G(1, a), G(1, b)
            sc.render.filepath = os.path.join(OUT, f"ch{a:04d}_{TAG}_")
            bpy.ops.render.render(animation=True); log("chunk done", a, b)
            open(os.path.join(OUT, f"ch{a:04d}_{TAG}.done"), "w").write("ok")
''' + tail[j:]
mid = "".join(rd(f) + "\n" for f in [
    "w_mats_sky.py", "w_builders.py", "w_lights.py",
    "kit/part_camcard.py", "c_class.py", "c_fx.py", "c_look.py"])
mid = mid.replace('tryset(ee, "volumetric_samples", 32)', 'tryset(ee, "volumetric_samples", 4)')
mid += open(os.path.join(HERE, "scene.py")).read() + "\n"
mid_ind = "\n".join(("    " + l if l.strip() else l) for l in mid.split("\n"))
src = head + "\ntry:\n" + mid_ind + "\nexcept Exception:\n    log(traceback.format_exc()); raise\n" + tail
ast.parse(src)
open(os.path.join(HERE, "build.py"), "w").write(src)
print("build.py", len(src))
