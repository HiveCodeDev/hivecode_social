"""HyperFrames reel 12/12 "Carta ao Pai Natal" (natalverde theme).

python posts/2026-12-12-carta-pai-natal/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: a handwritten letter "Querido Pai Natal," already being written by a pen. Each of four wishes is
written in and gets a gold tick as the voice says it; the stamp flies off the letter and becomes the logo.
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
    ("Querido Pai Natal: este ano, a minha empresa só quer quatro coisas.", 92, {"quatro", "coisas."}),
    ("Que os clientes me encontrem no Google.", 96, {"Google."}),
    ("Que as faturas se façam sem copiar dados.", 92, {"copiar", "dados."}),
    ("Que o stock bata sempre certo.", 100, {"certo."}),
    ("E um site que venda, mesmo com a loja fechada.", 92, {"loja", "fechada."}),
    ("O Pai Natal não faz sites. A HiveCode faz: mockup e orçamento gratuitos em hivecode.pt.", 84, {"HiveCode", "faz:", "hivecode.pt."}),
]
WISHES = ["Ser encontrada no Google", "Faturas sem copiar dados", "Stock sempre certo", "Vender com a loja fechada"]

PAPER, INK, RED, GOLD, GREEN = "#F6F1E7", "#2B2118", "#C41E3A", "#E8B84A", "#0F3A2C"
CSS = f"""
#lt{{position:absolute;left:130px;top:370px;width:820px;height:660px;border-radius:24px;background:{PAPER};padding:64px 60px 0;box-sizing:border-box;
 box-shadow:0 60px 120px -40px rgba(0,0,0,.65);font-family:'Playfair Display',serif;font-style:italic;color:{INK};transform:rotate(-2deg)}}
#lt:before{{content:"";position:absolute;inset:0;border-radius:24px;background:repeating-linear-gradient(transparent 0 99px,#e3d9c6 99px 102px);background-position:0 128px;opacity:.7}}
#hd{{position:relative;font-size:64px;font-weight:700;line-height:1;margin-bottom:44px}}
.w{{position:relative;display:flex;align-items:center;gap:26px;height:100px;font-size:46px;font-weight:600;white-space:nowrap}}
.w span{{flex:none;width:58px;height:58px;border-radius:14px;border:5px solid {INK};position:relative;box-sizing:border-box}}
.w b{{position:absolute;inset:-5px;border-radius:14px;background:{GOLD};display:grid;place-items:center;font-style:normal;font-size:40px;font-weight:900;color:{INK}}}
#stamp{{position:absolute;right:46px;top:40px;width:120px;height:140px;border-radius:8px;background:{RED};border:6px dashed {PAPER};outline:4px solid {RED};
 display:grid;place-items:center;font-size:70px;transform:rotate(6deg)}}
#pen{{position:absolute;left:150px;top:400px;font-size:110px;z-index:3}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {GOLD}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px;filter:brightness(0) invert(1)}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 60px;border-radius:999px;background:{GOLD};color:{GREEN};font-size:56px;font-weight:800}}
"""


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    at = lambda s, w: reelkit.at(scenes, s, w)  # noqa: E731
    st = [s["start"] for s in scenes]
    E = {"s2": st[1], "goo": at(1, "Google."), "s3": st[2], "dad": at(2, "dados."), "s4": st[3], "cer": at(3, "certo."),
         "s5": st[4], "fec": at(4, "fechada."), "s6": st[5], "sit": at(5, "sites."), "hc": at(5, "HiveCode"), "site": at(5, "hivecode.pt.")}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    wishes = "".join(f'<div class="w" id="w{k}"><span><b id="k{k}">✓</b></span><em id="t{k}" style="font-style:inherit">{w}</em></div>'
                     for k, w in enumerate(WISHES))
    html = (f'<div {clip("lt", 0, E["hc"] + .35, 2)}><div id="hd">Querido Pai Natal,</div>{wishes}<span id="stamp">🎄</span></div>'
            f'<span {clip("pen", 0, E["s6"], 3)}>🖋️</span>'
            f'<div {clip("end", E["hc"], total, 4)}><span id="ring"></span><img id="logo" src="assets/logo_mark.svg" alt=""><div id="cta"><span>hivecode.pt</span></div></div>')
    js = """
tl.fromTo("#hd", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 1.0, ease: "none" }, 0);
tl.fromTo("#pen", { x: 0, y: 0 }, { x: 560, y: 0, duration: 1.0, ease: "none" }, 0);
const S = [E.s2, E.s3, E.s4, E.s5], T = [E.goo, E.dad, E.cer, E.fec];
S.forEach((t, i) => {
  tl.fromTo("#w" + i, { opacity: 0 }, { opacity: 1, duration: .2 }, t - .1);
  tl.fromTo("#t" + i, { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: .8, ease: "none", immediateRender: false }, t);
  tl.fromTo("#pen", { x: 120, y: 180 + i * 100 }, { x: 620, y: 180 + i * 100, duration: .8, ease: "none", immediateRender: false }, t);
  tl.fromTo("#k" + i, { scale: 0, rotate: -30 }, { scale: 1, rotate: 0, duration: .3, ease: "back.out(3)" }, T[i]);
});
tl.fromTo("#pen", { opacity: 1 }, { opacity: 0, duration: .3, immediateRender: false }, E.s6 - .3);
tl.fromTo("#stamp", { scale: 1, rotate: 6 }, { scale: 1.25, rotate: -6, duration: .2, yoyo: true, repeat: 1, ease: "power2.out" }, E.sit);
tl.fromTo("#lt", { opacity: 1, y: 0 }, { opacity: 0, y: -120, scale: .85, duration: .3, ease: "power3.in", immediateRender: false }, E.hc);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.hc + .3);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.hc + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.site);
"""
    hits = [("click", .3), ("click", .7), ("click", E["goo"]), ("click", E["dad"]), ("click", E["cer"]), ("click", E["fec"]),
            ("thump", E["sit"]), ("whoosh", E["hc"]), ("pop", E["hc"] + .1), ("pop", E["site"])]
    hfkit.build("2026-12-12-carta-pai-natal", HERE.parent / "hf", theme="natalverde", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=E["cer"] + .5, snow=True)


if __name__ == "__main__":
    main()
