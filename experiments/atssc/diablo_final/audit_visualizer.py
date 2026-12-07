#!/usr/bin/env python3
"""
Final-audit check of PR #277 (ATSSC D4 observatory).  Automated headless-Chromium run:
 (1) page loads, zero console/page errors, source-embedded assertions pass;
 (2) the page's JavaScript reconstruction (masks, fixed sets, blocks, triality map) is compared
     value-for-value with Val's Python verifier (ctrl004/verify.py) executed here;
 (3) the README's own manual-QA checklist items are driven programmatically;
 (4) screenshots are written for my own inspection.
This is NOT the maintainer's visual/touch QA: headless, software-rendered, emulated touch only.
Usage: python3 audit_visualizer.py <main_checkout_dir> <out_dir>
"""
import sys, json, runpy, io, contextlib, pathlib
from playwright.sync_api import sync_playwright

root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
page_url = (root / "experiments/atssc/visualizer/index.html").resolve().as_uri()

# ---- Python reference (Val's CTRL004 verifier, executed unmodified)
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(root / "experiments/atssc/ctrl004/verify.py"))
C, T, F, S, trial, TF = (ns[k] for k in ("classes", "triples", "F", "S", "trial", "TF"))
blocks_py = [[C[0][a], C[1][b], C[2][a ^ b ^ 3]] for a in range(4) for b in range(4)]
m = []
for s in S:
    v = trial(s); m.append(next(i for i, w in enumerate(S) if v == w or v == tuple(-x for x in w)))
bkey = {frozenset(b): i for i, b in enumerate(blocks_py)}
blockmap_py = [bkey[frozenset(m[i] for i in b)] for b in blocks_py]
fixed_masks_py = sorted(TF)

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail)); print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1280, "height": 820})
    pg = ctx.new_page()
    errs = []; netfail = []
    # willReadFrequently warning is triggered by THIS harness's own getImageData pixel check, not by the page
    pg.on("console", lambda msg: errs.append(msg.text) if msg.type in ("error", "warning") and "willReadFrequently" not in msg.text else None)
    pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))
    pg.on("requestfailed", lambda r: netfail.append(r.url))
    reqs = []; pg.on("request", lambda r: reqs.append(r.url))
    pg.goto(page_url); pg.wait_for_timeout(500)
    check("1a page loads with no console/page errors", not errs, "; ".join(errs)[:200])
    check("1b only the file itself was requested (no network, no third-party assets)", all(u.startswith("file://") for u in reqs), str(reqs))
    stats = pg.inner_text("#stats")
    check("1c stats panel populated and shows source checks PASS", "Exact source checks: PASS" in stats, stats.replace("\n", " | ")[:160])

    # ---- (2) JS data vs Python
    js = lambda e: pg.evaluate(e)
    jf = js("F.map(f=>[...f].sort((a,b)=>a-b))")
    check("2a all 12 reflection fixed sets identical to Python (6144 masks)", all(jf[i] == sorted(F[i]) for i in range(12)))
    jb = js("blocks.map(b=>b.lines)")
    check("2b 16 blocks and their indexing 4a+b identical to Python XOR-label convention", jb == blocks_py)
    jbm = js("blocks.map(b=>[...b.masks].sort((x,y)=>x-y))")
    pym = [sorted(set.intersection(*(F[i] for i in b))) for b in blocks_py]
    check("2c each block's 64 masks identical to Python", jbm == pym)
    check("2d triality block permutation identical to Python", js("blockMap") == blockmap_py, str(js("blockMap")))
    check("2e line map identical to Python", js("lineMap") == m)
    jt = js("[...fixed(T)].sort((a,b)=>a-b)")
    check("2f 64 triality-fixed masks identical to Python", jt == fixed_masks_py and len(jt) == 64)
    check("2g coverage histogram {1:3072,3:1024}", js("cover") == {"1": 3072, "3": 1024}, str(js("cover")))
    check("2h shift = i^4 and label-swap are permutations of 16 blocks (JS)", js("new Set(shift).size===16 && new Set(linear).size===16"))

    # ---- (3) README manual-QA items, driven programmatically
    def setv(sel, val):
        pg.evaluate("([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}", [sel, str(val)])
    def stat(label):
        for line in pg.inner_text("#stats").split("\n"):
            if line.startswith(label): return line[len(label):].strip()
    setv("#op", "trial"); fixedblock = js("blockMap.findIndex((j,i)=>j===i)")
    rec_ok = pers_ok = True; detail = []
    for pick in range(16):
        setv("#pick", pick); setv("#time", 3)
        if stat("Return now:") != "yes": rec_ok = False; detail.append(f"pick {pick} no return at 3")
        setv("#time", 1); pm = stat("Persistent masks:")
        want = "64/64" if pick == fixedblock else "0/64"
        if pm != want: pers_ok = False; detail.append(f"pick {pick} persist@1={pm} want {want}")
    check("3a triality recurs after 3 steps for all 16 blocks", rec_ok, "; ".join(detail)[:120])
    check("3b persistence at step 1: 64/64 for the fixed block, 0/64 for the 15 moving blocks", pers_ok)
    persist_info = []
    for op in ("trial", "shift", "linear"):
        setv("#op", op)
        row = []
        for pick in range(16):
            setv("#pick", pick); setv("#time", 1); row.append(stat("Persistent masks:"))
        persist_info.append((op, sorted(set(row))))
    print("   persistence values seen at step 1 per operator:", persist_info)
    check("3c persistence takes only the values 64/64 or 0/64 (it is just 'is this block fixed')",
          all(set(v) <= {"64/64", "0/64"} for _, v in persist_info))
    setv("#time", 0)
    # modes + screenshots + non-blank canvas
    setv("#op", "trial"); setv("#pick", 0)
    nonblank = {}
    for mode in ("incidence", "roots", "blocks"):
        setv("#mode", mode); setv("#time", 2); pg.wait_for_timeout(150)
        px = pg.evaluate("()=>{const c=document.getElementById('view'),x=c.getContext('2d');const d=x.getImageData(0,0,c.width,c.height).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i]+d[i+1]+d[i+2]>60&&d[i+3]>0)n++;return n}")
        nonblank[mode] = px
        pg.screenshot(path=str(out / f"desktop_{mode}.png"))
    check("3d all three scenes render non-blank canvases", all(v > 500 for v in nonblank.values()), str(nonblank))
    check("3e no errors after switching modes/operators", not errs, "; ".join(errs)[:200])
    # orbit / pan / zoom / buttons / reset / focus / follow / play
    setv("#mode", "incidence"); setv("#time", 0)
    box = pg.locator("#view").bounding_box(); cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    y0 = js("yaw"); pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx + 120, cy + 40, steps=6); pg.mouse.up()
    check("3f drag orbits (yaw/pitch change)", js("yaw") != y0 and js("pitch") != .35, f"yaw {y0:.3f}->{js('yaw'):.3f}")
    px0 = js("panX"); pg.keyboard.down("Shift"); pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx + 50, cy + 30, steps=4); pg.mouse.up(); pg.keyboard.up("Shift")
    check("3g shift-drag pans", js("panX") != px0, f"panX {px0}->{js('panX')}")
    z0 = js("+document.getElementById('zoom').value"); pg.mouse.move(cx, cy); pg.mouse.wheel(0, -300)
    check("3h wheel zooms (slider changes)", js("+document.getElementById('zoom').value") > z0)
    px1 = js("panX"); pg.click("#left"); pg.click("#up")
    check("3i pan buttons move the view", js("panX") == px1 - 30 and js("panY") != 0 or js("panX") != px1)
    pg.click("#reset"); check("3j reset restores camera", js("yaw") == .6 and js("pitch") == .35 and js("panX") == 0 and js("panY") == 0 and js("+document.getElementById('zoom').value") == 100)
    pg.click("#focus"); check("3k focus sets follow", js("document.getElementById('follow').checked"))
    setv("#pick", 5); setv("#time", 1); pg.wait_for_timeout(100)
    check("3l follow/focus with a selected moving block raises no errors", not errs)
    setv("#time", 0); pg.click("#play"); pg.wait_for_timeout(2000); t_play = js("+document.getElementById('time').value"); pg.click("#play")
    t_after = js("+document.getElementById('time').value"); pg.wait_for_timeout(900)
    check("3m play advances the offset; pause stops it", t_play >= 2 and js("+document.getElementById('time').value") == t_after, f"time {t_play}, after pause {t_after}")
    for cid in ("trail", "labels", "follow"):
        pg.evaluate("(i)=>{const e=document.getElementById(i);e.checked=!e.checked;e.dispatchEvent(new Event('input',{bubbles:true}))}", cid)
    setv("#four", 200); setv("#zoom", 220); setv("#zoom", 45)
    check("3n toggles, fourth-coordinate slider and zoom extremes raise no errors", not errs, "; ".join(errs)[:200])
    # ---- touch emulation (CDP): single-finger drag
    tctx = br.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True, device_scale_factor=2)
    tp = tctx.new_page(); terr = []
    tp.on("console", lambda msg: terr.append(msg.text) if msg.type in ("error", "warning") else None)
    tp.on("pageerror", lambda e: terr.append(str(e)))
    tp.goto(page_url); tp.wait_for_timeout(400)
    sw = tp.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
    check("4a narrow phone viewport: no horizontal page scroll", sw[0] <= sw[1], str(sw))
    tb = tp.locator("#view").bounding_box(); tx, ty = tb["x"] + tb["width"] / 2, tb["y"] + tb["height"] / 2
    cdp = tctx.new_cdp_session(tp); yaw0 = tp.evaluate("yaw")
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": tx, "y": ty}]})
    for k in range(1, 7): cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": tx + 14 * k, "y": ty + 6 * k}]})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    check("4b emulated one-finger drag orbits the scene (CDP touch, not a real device)", tp.evaluate("yaw") != yaw0, f"yaw {yaw0:.3f}->{tp.evaluate('yaw'):.3f}")
    tp.screenshot(path=str(out / "phone_incidence.png"))
    tp.select_option("#mode", "blocks"); tp.wait_for_timeout(150); tp.screenshot(path=str(out / "phone_blocks.png"))
    check("4c no errors on phone-sized run", not terr, "; ".join(terr)[:200])
    br.close()

bad = [r for r in results if not r[1]]
print(f"\n{len(results)-len(bad)}/{len(results)} automated checks passed; screenshots in {out}")
sys.exit(1 if bad else 0)
