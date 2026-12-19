"""HyperFrames reel 24/12 "Boas Festas da HiveCode" (natal theme, cream).

python posts/2026-12-24-boas-festas/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: a tree of hexagons (the advent tree) lights up all at once, the logo as its star. Thanks for the year,
2026 rolls to 2027, then a "Termina amanhã · 25/12" tag with a chat bubble for the campaign. Logo and site to close.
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
    ("A HiveCode deseja-lhe um Feliz Natal e Boas Festas.", 96, {"Feliz", "Natal"}),
    ("Obrigado a quem nos acompanhou ao longo deste ano.", 90, {"Obrigado"}),
    ("Que 2027 traga bons projetos para o seu negócio.", 90, {"2027", "projetos"}),
    ("A mega campanha termina amanhã, dia 25. Envie-nos mensagem até lá.", 86, {"amanhã,", "mensagem"}),
    ("hivecode.pt", 120, {"hivecode.pt"}),
]

GREEN, RED, GOLD, CREAM = "#0F3B2C", "#C41E3A", "#F2B233", "#F5EEE2"
LIGHTS = [RED, GOLD, "#0F7B4F", "#2C6FD1"]
HW, HH = 116, 132          # hexagon box
ROWS = [1, 2, 3, 4]


def tree():
    cells, n = [], 0
    for r, k in enumerate(ROWS):
        y = 560 + r * 104
        x0 = 540 - k * (HW + 8) / 2
        for c in range(k):
            col = LIGHTS[n % len(LIGHTS)]
            cells.append(f'<i class="hx" style="left:{x0 + c * (HW + 8):.0f}px;top:{y}px" data-c="{col}"></i>')
            n += 1
    return "".join(cells)


CSS = f"""
.hx{{position:absolute;width:{HW}px;height:{HH}px;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:#cfc6b4}}
#trunk{{position:absolute;left:500px;top:{560 + 4 * 104 + 20}px;width:80px;height:70px;border-radius:10px;background:#6B3E26}}
#star{{position:absolute;left:465px;top:410px;width:150px;height:150px}}
#glow{{position:absolute;left:290px;top:380px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle,rgba(242,178,51,.45),rgba(242,178,51,0) 70%)}}
#thx{{position:absolute;left:150px;right:150px;top:470px;padding:70px 0;border-radius:40px;background:{GREEN};color:{CREAM};text-align:center;
 font-family:'Playfair Display',serif;font-style:italic;font-size:130px;font-weight:700;box-shadow:0 60px 120px -40px rgba(15,59,44,.6)}}
#thx small{{display:block;margin-top:10px;font-family:Outfit,sans-serif;font-style:normal;font-size:40px;font-weight:700;opacity:.8}}
#yr{{position:absolute;left:0;right:0;top:470px;height:300px;overflow:hidden;text-align:center;font-weight:900;font-size:260px;line-height:300px;color:{GREEN};
 font-variant-numeric:tabular-nums}}
#yr span{{display:block}}
#yr span+span{{color:{RED}}}
#tag{{position:absolute;left:190px;right:190px;top:430px;padding:40px 0;border-radius:36px;background:{RED};color:#fff;text-align:center;font-size:60px;font-weight:900;
 line-height:1.1;box-shadow:0 50px 100px -40px rgba(196,30,58,.6)}}
#tag small{{display:block;font-size:40px;font-weight:700;opacity:.9}}
#bb{{position:absolute;right:190px;top:760px;padding:26px 36px;border-radius:36px 36px 8px 36px;background:{GREEN};color:#fff;font-size:44px;font-weight:700;
 box-shadow:0 30px 60px -20px rgba(15,59,44,.5)}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {RED}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 60px;border-radius:999px;background:{GREEN};color:#fff;font-size:56px;font-weight:800}}
"""


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    at = lambda s, w: reelkit.at(scenes, s, w)  # noqa: E731
    st = [s["start"] for s in scenes]
    E = {"s2": st[1], "s3": st[2], "yr": at(2, "2027"), "s4": st[3], "msg": at(3, "Envie-nos"), "s5": st[4]}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    html = (f'<div {clip("tree", 0, E["s2"], 2)}><span id="glow"></span>{tree()}<span id="trunk"></span>'
            '<img id="star" src="assets/logo_mark.svg" alt=""></div>'
            f'<div {clip("thx", E["s2"], E["s3"], 3)}>Obrigado<small>por este ano</small></div>'
            f'<div {clip("yr", E["s3"], E["s4"], 4)}><div id="yrs"><span>2026</span><span>2027</span></div></div>'
            f'<div {clip("tag", E["s4"], E["s5"], 5)}><small>Mega campanha</small>Termina amanhã · 25/12</div>'
            f'<div {clip("bb", E["msg"], E["s5"], 6)}>Olá! Quero saber mais 👋</div>'
            f'<div {clip("end", E["s5"], total, 7)}><span id="ring"></span><img id="logo" src="assets/logo_mark.svg" alt=""><div id="cta"><span>hivecode.pt</span></div></div>')
    js = """
document.querySelectorAll(".hx").forEach((h, i) => {
  tl.fromTo(h, { backgroundColor: "#cfc6b4", scale: .85 }, { backgroundColor: h.dataset.c, scale: 1, duration: .2, ease: "back.out(3)" }, .05 + i * .05);
  tl.fromTo(h, { opacity: 1 }, { opacity: .75, duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .8 + (i % 3) * .2);
});
tl.fromTo("#star", { scale: 0, rotate: -120 }, { scale: 1, rotate: 0, duration: .45, ease: "back.out(2.4)" }, .5);
tl.fromTo("#glow", { scale: .3, opacity: 0 }, { scale: 1, opacity: 1, duration: .6, ease: "power2.out" }, .6);
tl.fromTo("#thx", { scale: .5, opacity: 0, rotate: -4 }, { scale: 1, opacity: 1, rotate: 0, duration: .5, ease: "back.out(2)" }, E.s2);
tl.fromTo("#yrs", { y: 0 }, { y: -300, duration: .6, ease: "expo.inOut" }, E.yr - .1);
tl.fromTo("#yr", { scale: .7, opacity: 0 }, { scale: 1, opacity: 1, duration: .4, ease: "back.out(2)" }, E.s3);
tl.fromTo("#tag", { scaleX: 0 }, { scaleX: 1, duration: .45, ease: "expo.out" }, E.s4);
tl.fromTo("#bb", { scale: 0, transformOrigin: "100% 100%" }, { scale: 1, duration: .4, ease: "back.out(2.4)" }, E.msg);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.s5 + .05);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.s5 + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.s5 + .3);
"""
    hits = [("click", .05 + .1 * i) for i in range(5)] + [("pop", .5), ("whoosh", E["s2"]), ("whoosh", E["yr"] - .1),
                                                           ("thump", E["s4"]), ("pop", E["msg"]), ("pop", E["s5"] + .1)]
    hfkit.build("2026-12-24-boas-festas", HERE.parent / "hf", theme="natal", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=1.2)


if __name__ == "__main__":
    main()
