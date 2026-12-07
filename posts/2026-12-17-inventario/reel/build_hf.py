"""HyperFrames reel Business 17/12 "Inventário de 31 de dezembro" (natalnoite theme).

python posts/2026-12-17-inventario/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: stacked boxes and a clipboard tally with "37?" already shaking. A "31 JAN" calendar page gets a
"Finanças" stamp; a spreadsheet shows two totals that do not match; a stock panel updates live (sale -1,
delivery +12); an "Inventário pronto ✓" stamp lands; logo and site.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import hfkit  # noqa: E402
import reelkit  # noqa: E402

WORK = ROOT / "reels" / HERE.parent.name
WORK.mkdir(parents=True, exist_ok=True)

SCENES = [
    ("31 de dezembro: vai contar o stock à mão?", 100, {"stock", "mão?"}),
    ("Na maioria das empresas com stock, o inventário tem de ser comunicado às Finanças até 31 de janeiro.", 80, {"31", "janeiro."}),
    ("Com folhas de cálculo, as contas raramente batem certo.", 90, {"raramente"}),
    ("Com o HiveCode Business, cada venda e cada entrada atualizam o stock no momento.", 84, {"no", "momento."}),
    ("No fim do ano, o inventário está pronto. Saiba mais em hivecode.pt/business.", 84, {"pronto.", "hivecode.pt/business."}),
]

GOLD, PAPER, INK, RED, GREEN = "#F2C14E", "#F6F1E7", "#0E1A33", "#ff5a6e", "#7ee0a0"
CSS = f"""
.bx{{position:absolute;width:230px;height:190px;border-radius:18px;background:#c9965a;box-shadow:inset 0 -14px 0 rgba(0,0,0,.12)}}
.bx:before{{content:"";position:absolute;left:95px;top:0;width:40px;height:100%;background:#e2b67a}}
#clip{{position:absolute;left:560px;top:420px;width:380px;height:520px;border-radius:26px;background:{PAPER};padding:70px 36px 0;box-sizing:border-box;
 font-family:'Playfair Display',serif;font-style:italic;font-size:48px;line-height:72px;color:#3b3226;transform-origin:50% 0}}
#clip:before{{content:"";position:absolute;left:120px;top:-20px;width:140px;height:50px;border-radius:12px;background:#8a8f99}}
#clip b{{font-family:inherit;color:#C41E3A}}
#cal{{position:absolute;left:290px;top:420px;width:500px;border-radius:36px;background:{PAPER};overflow:hidden;text-align:center;box-shadow:0 50px 100px -40px rgba(0,0,0,.6)}}
#cal .m{{padding:24px 0;background:#C41E3A;color:#fff;font-size:44px;font-weight:800;letter-spacing:.12em}}
#cal .d{{padding:30px 0 50px;font-size:240px;font-weight:900;line-height:1;color:{INK}}}
#stp{{position:absolute;z-index:5;left:520px;top:860px;padding:18px 36px;border-radius:16px;border:8px solid #C41E3A;color:#C41E3A;font-size:52px;font-weight:900;background:rgba(246,241,231,.95)}}
#sh{{position:absolute;left:170px;top:440px;width:740px;border-radius:24px;background:#fff;overflow:hidden;box-shadow:0 50px 100px -40px rgba(0,0,0,.6)}}
#sh .r{{display:grid;grid-template-columns:1.4fr 1fr 1fr;border-bottom:2px solid #dde2ea;font-size:38px;color:#1d2433}}
#sh .r span{{padding:18px 22px;border-right:2px solid #dde2ea}}
#sh .h{{background:#e9edf3;font-weight:800}}
#sh .t{{font-weight:900}}#sh .bad{{background:#ffe3e7;color:#C41E3A}}
#neq{{position:absolute;left:470px;top:900px;width:140px;height:140px;border-radius:50%;background:#C41E3A;color:#fff;display:grid;place-items:center;font-size:96px;font-weight:900}}
#pn{{position:absolute;left:170px;top:420px;width:740px;padding:30px 36px;border-radius:36px;background:#16244a;border:4px solid #3a4a70;box-shadow:0 50px 100px -40px rgba(0,0,0,.6)}}
#pn .h{{display:flex;align-items:center;gap:16px;font-size:34px;font-weight:800;color:#c9d3e6}}
#pn .h img{{width:50px;height:50px}}
#pn .row{{display:flex;justify-content:space-between;align-items:center;margin-top:26px;padding:22px 28px;border-radius:22px;background:#0E1A33;font-size:42px;font-weight:700;color:{PAPER}}}
#pn .row b{{font-size:64px;font-variant-numeric:tabular-nums;color:{GOLD}}}
.ev{{position:absolute;right:120px;padding:14px 26px;border-radius:999px;font-size:40px;font-weight:900;white-space:nowrap}}
#e1{{top:780px;background:{RED};color:#fff}}#e2{{top:780px;background:{GREEN};color:{INK}}}
#ok{{position:absolute;left:220px;top:800px;padding:26px 46px;border-radius:22px;border:10px solid {GREEN};background:{INK};color:{GREEN};font-size:64px;font-weight:900;white-space:nowrap}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {GOLD}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 50px;border-radius:999px;background:{GOLD};color:{INK};font-size:50px;font-weight:800}}
"""


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    at = lambda s, w: reelkit.at(scenes, s, w)  # noqa: E731
    st = [s["start"] for s in scenes]
    E = {"s2": st[1], "fin": at(1, "Finanças"), "s3": st[2], "cer": at(2, "certo."), "s4": st[3], "ven": at(3, "venda"),
         "ent": at(3, "entrada"), "s5": st[4], "pro": at(4, "pronto."), "sai": at(4, "Saiba"), "site": at(4, "hivecode.pt/business.")}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    boxes = "".join(f'<span class="bx" style="left:{x}px;top:{y}px"></span>' for x, y in [(140, 750), (380, 750), (260, 560), (140, 560)])
    rows = [("Produto", "Folha A", "Folha B", "h"), ("Caixas", "120", "118", ""), ("Fitas", "64", "71", ""), ("Total", "184", "189", "t bad")]
    sheet = "".join(f'<div class="r {c}"><span>{a}</span><span>{b}</span><span>{d}</span></div>' for a, b, d, c in rows)
    html = (f'<div {clip("s1", 0, E["s2"], 2)} style="position:absolute;inset:0">{boxes}<div id="clip">Caixas: 1111<br>Fitas: 11<br>Total: <b>37?</b></div></div>'
            f'<div {clip("cal", E["s2"], E["s3"], 3)}><div class="m">JANEIRO</div><div class="d">31</div></div><span {clip("stp", E["fin"], E["s3"], 4)}>Finanças</span>'
            f'<div {clip("sh", E["s3"], E["s4"], 5)}>{sheet}</div><span {clip("neq", E["cer"] - .3, E["s4"], 6)}>≠</span>'
            f'<div {clip("pn", E["s4"], E["sai"], 7)}><div class="h"><img src="assets/logo_mark_white.svg" alt="">HiveCode Business · Stock</div>'
            '<div class="row">Caixas de oferta<b id="n1">120</b></div><div class="row">Fitas<b id="n2">64</b></div></div>'
            f'<span class="ev" {clip("e1", E["ven"], E["ent"], 8)}>Venda −1</span><span class="ev" {clip("e2", E["ent"], E["s5"], 9)}>Entrada +12</span>'
            f'<span {clip("ok", E["pro"] - .2, E["sai"], 10)}>Inventário pronto ✓</span>'
            f'<div {clip("end", E["sai"], total, 11)}><span id="ring"></span><img id="logo" src="assets/logo_mark.svg" alt=""><div id="cta"><span>hivecode.pt/business</span></div></div>')
    js = """
tl.fromTo("#clip", { rotate: -3 }, { rotate: 3, duration: .12, yoyo: true, repeat: Math.floor((E.s2 - .2) / .12), ease: "sine.inOut" }, .05);
tl.fromTo(".bx", { y: 0 }, { y: -10, duration: .15, stagger: .08, yoyo: true, repeat: 3, ease: "power2.out" }, .1);
tl.fromTo("#cal", { rotateX: -90, transformPerspective: 1200, transformOrigin: "50% 0" }, { rotateX: 0, duration: .6, ease: "back.out(1.6)" }, E.s2);
tl.fromTo("#stp", { scale: 2.6, rotate: -20, opacity: 0 }, { scale: 1, rotate: -8, opacity: 1, duration: .25, ease: "power4.in" }, E.fin);
tl.fromTo("#sh", { y: 500, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: "back.out(1.6)" }, E.s3);
tl.fromTo("#neq", { scale: 3, opacity: 0, rotate: -40 }, { scale: 1, opacity: 1, rotate: 0, duration: .25, ease: "power4.in" }, E.cer - .3);
tl.fromTo("#pn", { scale: .7, opacity: 0 }, { scale: 1, opacity: 1, duration: .5, ease: "back.out(1.8)" }, E.s4);
const A = { v: 120 }, B = { v: 64 };
tl.fromTo(A, { v: 120 }, { v: 119, duration: .25, onUpdate: () => { document.querySelector("#n1").textContent = Math.round(A.v); } }, E.ven);
tl.fromTo(B, { v: 64 }, { v: 76, duration: .6, onUpdate: () => { document.querySelector("#n2").textContent = Math.round(B.v); } }, E.ent);
tl.fromTo(".ev", { scale: .3, opacity: 0 }, { scale: 1, opacity: 1, duration: .3, ease: "back.out(2.6)" }, E.ven);
tl.fromTo("#e2", { scale: .3, opacity: 0 }, { scale: 1, opacity: 1, duration: .3, ease: "back.out(2.6)" }, E.ent);
tl.fromTo("#ok", { scale: 2.4, rotate: -16, opacity: 0 }, { scale: 1, rotate: -4, opacity: 1, duration: .28, ease: "power4.in" }, E.pro - .2);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.sai + .05);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.sai + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.site);
"""
    hits = [("click", .2), ("click", .5), ("click", .8), ("whoosh", E["s2"]), ("thump", E["fin"] + .2), ("whoosh", E["s3"]),
            ("thump", E["cer"] - .05), ("pop", E["s4"]), ("click", E["ven"]), ("pop", E["ent"]), ("thump", E["pro"] + .05),
            ("pop", E["sai"] + .1), ("pop", E["site"])]
    hfkit.build("2026-12-17-inventario", HERE.parent / "hf", theme="natalnoite", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=E["s4"] + 1.0)


if __name__ == "__main__":
    main()
