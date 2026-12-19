"""HyperFrames reel 26/12 "Presente para trocar? O cliente procura primeiro no site." (natalnoite theme).

python posts/2026-12-26-trocas-natal/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: a gift box with a "Posso trocar?" tag and a phone search typing "trocas". Then a store's exchanges page
fills in row by row (deadline, what to bring, where, holiday hours); a "Menos filas ao balcão ✓" stamp. Logo to close.
The page is an example of a fictitious shop.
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
    ("Presente para trocar? O cliente procura primeiro no site da loja.", 96, {"trocar?", "site"}),
    ("Diga qual é o prazo para trocas,", 90, {"prazo"}),
    ("o que é preciso levar,", 90, {"levar,"}),
    ("onde pode trocar,", 90, {"onde"}),
    ("e o horário destes dias.", 90, {"horário"}),
    ("Uma página clara poupa telefonemas e filas ao balcão.", 90, {"telefonemas", "filas"}),
    ("O mockup e o orçamento são gratuitos. hivecode.pt", 90, {"gratuitos.", "hivecode.pt"}),
]

NAVY, INK, GOLD, PAPER, RED = "#0E1A33", "#F6F1E7", "#F2C14E", "#F6F1E7", "#ff5a6e"
CSS = f"""
#box{{position:absolute;left:150px;top:600px;width:380px;height:340px;border-radius:24px;background:{RED};box-shadow:0 50px 100px -40px rgba(0,0,0,.8)}}
#box:before{{content:"";position:absolute;left:165px;top:0;width:50px;height:100%;background:{GOLD}}}
#lid{{position:absolute;left:-20px;top:-80px;width:420px;height:100px;border-radius:20px;background:#e0485c}}
#lid:before{{content:"";position:absolute;left:185px;top:0;width:50px;height:100%;background:{GOLD}}}
#bow{{position:absolute;left:140px;top:-150px;font-size:110px;line-height:1}}
#lbl{{position:absolute;left:190px;top:-40px;padding:18px 28px;border-radius:14px;background:{PAPER};color:{NAVY};font-size:42px;font-weight:900;white-space:nowrap;
 transform-origin:0 0;box-shadow:0 20px 40px -20px rgba(0,0,0,.7)}}
#ph{{position:absolute;left:660px;top:470px;width:320px;height:560px;border-radius:48px;background:{PAPER};border:10px solid #2a3550;overflow:hidden;
 box-shadow:0 50px 100px -40px rgba(0,0,0,.8)}}
#q{{position:absolute;left:20px;right:20px;top:50px;height:80px;border-radius:40px;background:#fff;border:3px solid #d8d2c4;display:flex;align-items:center;
 padding:0 24px;font-size:30px;font-weight:700;color:{NAVY};white-space:nowrap;overflow:hidden}}
#q i{{font-style:normal;margin-right:12px}}
#q b{{display:inline-block;width:3px;height:40px;background:{NAVY};margin-left:4px}}
.res{{position:absolute;left:20px;right:20px;height:70px;border-radius:16px;background:#e9e3d6}}
#pg{{position:absolute;left:130px;right:130px;top:400px;padding:40px 46px 20px;border-radius:40px;background:{PAPER};color:{NAVY};box-shadow:0 60px 120px -40px rgba(0,0,0,.8)}}
#pg .t{{font-size:54px;font-weight:900;margin-bottom:14px}}
.rw{{display:flex;align-items:center;gap:26px;height:118px;border-top:3px dashed #d8d2c4;font-size:44px;font-weight:700}}
.rw i{{font-style:normal;font-size:56px;width:70px;text-align:center}}
.rw small{{display:block;font-size:30px;font-weight:600;color:#6a7289}}
#ok{{position:absolute;left:210px;top:560px;padding:26px 44px;border-radius:24px;border:10px solid #7ee0a0;background:{NAVY};color:#7ee0a0;font-size:60px;font-weight:900;
 white-space:nowrap}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {GOLD}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 60px;border-radius:999px;background:{GOLD};color:{NAVY};font-size:56px;font-weight:800}}
"""
ROWS = [("⏳", "Prazo", "até 15 de janeiro"), ("🧾", "O que levar", "talão ou fatura"), ("📍", "Onde trocar", "na loja ou online"),
        ("🕘", "Horário", "26/12 a 2/1: 10h–19h")]


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    st = [s["start"] for s in scenes]
    E = {f"s{i + 1}": t for i, t in enumerate(st)}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    rows = "".join(f'<div class="rw" id="r{n}"><i>{ic}</i><div>{a}<small>{b}</small></div></div>' for n, (ic, a, b) in enumerate(ROWS))
    html = (f'<div {clip("box", 0, E["s2"], 2)}><div id="lid"><span id="bow">🎀</span><span id="lbl">Posso trocar?</span></div></div>'
            f'<div {clip("ph", 0, E["s2"], 3)}><div id="q"><i>🔍</i><span id="qt"></span><b></b></div>'
            '<div class="res" style="top:170px"></div><div class="res" style="top:260px"></div><div class="res" style="top:350px"></div></div>'
            f'<div {clip("pg", E["s2"], E["s6"], 4)}><div class="t">Trocas de Natal</div>{rows}</div>'
            f'<div {clip("ok", E["s6"], E["s7"], 5)}>Menos filas ao balcão ✓</div>'
            f'<div {clip("end", E["s7"], total, 6)}><span id="ring"></span><img id="logo" src="assets/logo_mark_white.svg" alt=""><div id="cta"><span>hivecode.pt</span></div></div>')
    js = """
const Q = "trocas Natal", T = { n: 0 };
tl.fromTo(T, { n: 0 }, { n: Q.length, duration: 1.1, ease: "none", onUpdate: () => { document.querySelector("#qt").textContent = Q.slice(0, Math.round(T.n)); } }, .05);
tl.fromTo("#lbl", { rotate: -14 }, { rotate: 6, duration: .5, yoyo: true, repeat: Math.max(1, Math.floor(E.s2 / .5) - 1), ease: "sine.inOut" }, 0);
tl.fromTo("#box", { y: 0 }, { y: -18, duration: .3, yoyo: true, repeat: 1, ease: "power2.out" }, .1);
tl.fromTo(".res", { scaleX: 0, transformOrigin: "0 50%" }, { scaleX: 1, duration: .3, stagger: .15, ease: "power2.out" }, 1.25);
tl.fromTo("#pg", { y: 400, opacity: 0, rotate: 3 }, { y: 0, opacity: 1, rotate: 0, duration: .5, ease: "back.out(1.6)" }, E.s2);
[E.s2 + .3, E.s3, E.s4, E.s5].forEach((t, i) => tl.fromTo("#r" + i, { x: -80, opacity: 0 }, { x: 0, opacity: 1, duration: .35, ease: "back.out(2)" }, t));
tl.fromTo("#ok", { scale: 2.2, rotate: -20, opacity: 0 }, { scale: 1, rotate: -5, opacity: 1, duration: .25, ease: "power4.in" }, E.s6 + .1);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.s7 + .05);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.s7 + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.s7 + .3);
"""
    hits = ([("click", .05 + .08 * i) for i in range(14)] + [("whoosh", E["s2"]), ("pop", E["s2"] + .3), ("pop", E["s3"]),
            ("pop", E["s4"]), ("pop", E["s5"]), ("thump", E["s6"] + .35), ("pop", E["s7"] + .1)])
    hfkit.build("2026-12-26-trocas-natal", HERE.parent / "hf", theme="natalnoite", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=1.2)


if __name__ == "__main__":
    main()
