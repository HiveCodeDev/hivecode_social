"""HyperFrames reel 19/12 "Últimos dias da mega campanha" (kraft theme).

python posts/2026-12-19-ultimos-dias/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: a gift tag on a string already flipping 9 -> 6 days. Two cards ("Sites", "Programas à medida") under a
"Condições especiais" ribbon; a chat bubble "Olá! Quero saber mais" and a "Enviar mensagem" button tap; logo and site.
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
    ("A mega campanha da HiveCode termina a 25 de dezembro.", 96, {"25", "dezembro."}),
    ("Até lá, há condições especiais em sites e programas à medida.", 90, {"condições", "especiais"}),
    ("Envie-nos mensagem: o mockup e o orçamento são gratuitos e sem compromisso.", 86, {"mensagem:", "gratuitos"}),
    ("hivecode.pt", 120, {"hivecode.pt"}),
]

INK, RED, CREAM = "#2B1B12", "#8E1F35", "#FBF3E4"
CSS = f"""
#tag{{position:absolute;left:290px;top:420px;width:500px;height:560px;border-radius:40px 40px 50px 50px;background:{CREAM};text-align:center;
 box-shadow:0 50px 100px -40px rgba(43,27,18,.55);transform-origin:50% -120px}}
#tag:before{{content:"";position:absolute;left:220px;top:36px;width:60px;height:60px;border-radius:50%;border:8px solid {INK};box-sizing:border-box}}
#tag:after{{content:"";position:absolute;left:246px;top:-140px;width:8px;height:180px;background:{RED}}}
#tag small{{position:absolute;left:0;right:0;top:130px;font-size:48px;font-weight:700;color:{INK}}}
#tag b{{position:absolute;left:0;right:0;top:190px;font-size:250px;font-weight:900;line-height:1;color:{RED};font-variant-numeric:tabular-nums}}
#tag em{{position:absolute;left:0;right:0;top:450px;font-style:normal;font-size:64px;font-weight:800;letter-spacing:.08em;color:{INK}}}
#rib{{position:absolute;left:150px;right:150px;top:420px;padding:24px 0;border-radius:20px;background:{RED};color:#fff;text-align:center;font-size:52px;font-weight:800}}
.cd{{position:absolute;top:580px;width:370px;height:380px;border-radius:36px;background:{CREAM};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;
 font-size:46px;font-weight:800;color:{INK};text-align:center;line-height:1.1;box-shadow:0 40px 80px -30px rgba(43,27,18,.5)}}
.cd i{{font-style:normal;font-size:130px}}
#c1{{left:150px}}#c2{{right:150px}}
#ph{{position:absolute;left:190px;top:400px;width:700px;height:620px;border-radius:50px;background:#fff;box-shadow:0 50px 120px -40px rgba(43,27,18,.5);overflow:hidden}}
#ph .hd{{display:flex;align-items:center;gap:22px;padding:26px 34px;background:{INK};color:#fff;font-size:40px;font-weight:800}}
#ph .hd img{{width:70px;height:70px;border-radius:50%;background:#fff;padding:12px;box-sizing:border-box}}
#bb{{position:absolute;right:34px;top:170px;padding:24px 34px;border-radius:36px 36px 8px 36px;background:{RED};color:#fff;font-size:44px;font-weight:700}}
#send{{position:absolute;left:34px;right:34px;bottom:34px;height:110px;border-radius:28px;background:{INK};color:#fff;display:grid;place-items:center;font-size:46px;font-weight:800}}
#tap{{position:absolute;left:480px;top:870px;width:120px;height:120px;border-radius:50%;background:rgba(142,31,53,.55)}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {RED}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 60px;border-radius:999px;background:{INK};color:#fff;font-size:56px;font-weight:800}}
"""


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    at = lambda s, w: reelkit.at(scenes, s, w)  # noqa: E731
    st = [s["start"] for s in scenes]
    E = {"s2": st[1], "sit": at(1, "sites"), "pro": at(1, "programas"), "s3": st[2], "gra": at(2, "gratuitos"), "s4": st[3]}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    html = (f'<div {clip("tag", 0, E["s2"], 2)}><small>Faltam</small><b id="nd">9</b><em>DIAS</em></div>'
            f'<div {clip("rib", E["s2"], E["s3"], 3)}>Condições especiais até 25/12</div>'
            f'<div class="cd" {clip("c1", E["sit"], E["s3"], 4)}><i>🌐</i>Sites</div><div class="cd" {clip("c2", E["pro"], E["s3"], 5)}><i>🧩</i>Programas<br>à medida</div>'
            f'<div {clip("ph", E["s3"], E["s4"], 6)}><div class="hd"><img src="assets/logo_mark.svg" alt="">HiveCode</div>'
            '<div id="bb">Olá! Quero saber mais 👋</div><div id="send">Enviar mensagem</div></div>'
            f'<span {clip("tap", E["gra"], E["gra"] + .7, 7)}></span>'
            f'<div {clip("end", E["s4"], total, 8)}><span id="ring"></span><img id="logo" src="assets/logo_mark.svg" alt=""><div id="cta"><span>hivecode.pt</span></div></div>')
    js = """
tl.fromTo("#tag", { rotate: -10 }, { rotate: 10, duration: .5, yoyo: true, repeat: Math.max(1, Math.floor(E.s2 / .5) - 1), ease: "sine.inOut" }, 0);
const D = { v: 9 };
tl.fromTo(D, { v: 9 }, { v: 6, duration: 1.2, ease: "power2.in", onUpdate: () => { document.querySelector("#nd").textContent = Math.round(D.v); } }, .1);
tl.fromTo("#nd", { scale: 1 }, { scale: 1.2, duration: .15, yoyo: true, repeat: 1, ease: "power2.out" }, 1.3);
tl.fromTo("#rib", { scaleX: 0 }, { scaleX: 1, duration: .45, ease: "expo.out" }, E.s2);
tl.fromTo("#c1", { y: 400, rotate: -8, opacity: 0 }, { y: 0, rotate: -3, opacity: 1, duration: .5, ease: "back.out(1.8)" }, E.sit);
tl.fromTo("#c2", { y: 400, rotate: 8, opacity: 0 }, { y: 0, rotate: 3, opacity: 1, duration: .5, ease: "back.out(1.8)" }, E.pro);
tl.fromTo("#ph", { y: 500, opacity: 0, rotate: 4 }, { y: 0, opacity: 1, rotate: 0, duration: .55, ease: "back.out(1.5)" }, E.s3);
tl.fromTo("#bb", { scale: 0, transformOrigin: "100% 100%" }, { scale: 1, duration: .4, ease: "back.out(2.4)" }, E.s3 + .4);
tl.fromTo("#tap", { scale: .3, opacity: .9 }, { scale: 1.8, opacity: 0, duration: .6, ease: "power2.out" }, E.gra);
tl.fromTo("#send", { backgroundColor: "#2B1B12" }, { backgroundColor: "#1f8a4c", duration: .1, immediateRender: false }, E.gra);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.s4 + .05);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.s4 + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.s4 + .3);
"""
    hits = [("click", .1), ("click", .5), ("click", .9), ("thump", 1.3), ("whoosh", E["s2"]), ("pop", E["sit"]), ("pop", E["pro"]),
            ("whoosh", E["s3"]), ("pop", E["s3"] + .4), ("click", E["gra"]), ("pop", E["s4"] + .1)]
    hfkit.build("2026-12-19-ultimos-dias", HERE.parent / "hf", theme="kraft", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=1.5)


if __name__ == "__main__":
    main()
