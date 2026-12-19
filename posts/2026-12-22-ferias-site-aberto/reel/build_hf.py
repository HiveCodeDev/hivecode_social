"""HyperFrames reel 22/12 "Vai fechar para férias? O site fica aberto." (natalverde theme).

python posts/2026-12-22-ferias-site-aberto/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: a shop door with a "Fechado até 2 de janeiro" sign; a phone beside it buzzes "Nova encomenda ✓".
Then four things the site keeps doing: holiday hours (site + Google), return date, orders and vouchers online,
an automatic reply on the contact form. Logo and site to close.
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
    ("A loja fecha uns dias para férias. O site não precisa de fechar.", 96, {"site", "fechar."}),
    ("Ponha o horário de férias no site e no Google.", 90, {"horário", "férias"}),
    ("Diga, bem à vista, quando volta a abrir.", 90, {"quando", "volta"}),
    ("As encomendas e os vales-oferta continuam a funcionar online.", 90, {"encomendas", "vales-oferta"}),
    ("E o formulário de contacto responde sozinho, com a data de regresso.", 86, {"responde", "sozinho,"}),
    ("Precisa de ajuda? O mockup e o orçamento são gratuitos. hivecode.pt", 90, {"gratuitos.", "hivecode.pt"}),
]

BG, INK, GOLD, CREAM, WOOD = "#0F3A2C", "#F5EEDD", "#E8B84A", "#FBF6EA", "#6B3E26"
CSS = f"""
#door{{position:absolute;left:150px;top:400px;width:440px;height:620px;border-radius:220px 220px 16px 16px;background:{WOOD};
 box-shadow:inset 0 0 0 18px #4f2c1b,0 50px 100px -40px rgba(0,0,0,.7)}}
#door:after{{content:"";position:absolute;right:46px;top:340px;width:30px;height:30px;border-radius:50%;background:{GOLD}}}
#sign{{position:absolute;left:60px;top:190px;width:320px;padding:26px 0;border-radius:16px;background:{CREAM};color:#8E1F35;text-align:center;
 font-size:58px;font-weight:900;line-height:1;transform-origin:50% -60px;box-shadow:0 20px 40px -20px rgba(0,0,0,.6)}}
#sign small{{display:block;margin-top:12px;font-size:30px;font-weight:700;color:#2B1B12}}
#sign:before{{content:"";position:absolute;left:150px;top:-60px;width:20px;height:60px;border-left:4px solid {GOLD};border-right:4px solid {GOLD};box-sizing:border-box}}
#ph{{position:absolute;left:640px;top:470px;width:300px;height:560px;border-radius:48px;background:#11151c;border:10px solid #2a313d;overflow:hidden;
 box-shadow:0 50px 100px -40px rgba(0,0,0,.8)}}
#ph .sc{{position:absolute;inset:0;background:linear-gradient(160deg,#1e5a45,#0f3a2c)}}
#nt{{position:absolute;left:14px;right:14px;top:40px;padding:20px 18px;border-radius:22px;background:{CREAM};color:#0F3A2C;font-size:26px;font-weight:700;line-height:1.25}}
#nt b{{display:block;font-size:30px;font-weight:900}}
.card{{position:absolute;left:150px;right:150px;top:420px;border-radius:40px;background:{CREAM};color:#0F3A2C;box-shadow:0 60px 120px -40px rgba(0,0,0,.7)}}
#hr{{padding:40px 50px}}
#hr .t{{display:flex;align-items:center;gap:18px;font-size:46px;font-weight:900;margin-bottom:18px}}
#hr .t i{{font-style:normal;font-size:34px;padding:8px 16px;border-radius:12px;background:#0F3A2C;color:{CREAM}}}
.row{{display:flex;justify-content:space-between;height:96px;align-items:center;border-top:3px dashed #d8d0bd;font-size:44px;font-weight:700}}
.row b{{color:#8E1F35}}
#back{{position:absolute;left:130px;right:130px;top:560px;padding:60px 0;border-radius:40px;background:{GOLD};color:#0F3A2C;text-align:center;
 font-size:84px;font-weight:900;line-height:1.05;box-shadow:0 60px 120px -40px rgba(0,0,0,.7)}}
#back small{{display:block;font-size:44px;font-weight:700;margin-bottom:14px}}
.ch{{position:absolute;top:520px;width:370px;height:420px;border-radius:40px;background:{CREAM};color:#0F3A2C;display:flex;flex-direction:column;align-items:center;
 justify-content:center;gap:20px;font-size:50px;font-weight:900;box-shadow:0 50px 100px -40px rgba(0,0,0,.7)}}
.ch i{{font-style:normal;font-size:130px}}
.ch u{{text-decoration:none;font-size:34px;padding:10px 22px;border-radius:999px;background:#1f8a4c;color:#fff}}
#o1{{left:150px}}#o2{{right:150px}}
#fm{{padding:40px 46px}}
#fm .f{{height:80px;border-radius:16px;background:#ece5d5;margin-bottom:20px;padding:0 24px;display:flex;align-items:center;font-size:34px;color:#7a7466}}
#fm .s{{height:96px;border-radius:20px;background:#0F3A2C;color:{CREAM};display:grid;place-items:center;font-size:42px;font-weight:900}}
#re{{position:absolute;left:190px;right:130px;top:820px;padding:28px 34px;border-radius:30px 30px 30px 8px;background:{GOLD};color:#0F3A2C;font-size:38px;font-weight:800;line-height:1.25;
 box-shadow:0 30px 60px -20px rgba(0,0,0,.6)}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {GOLD}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 60px;border-radius:999px;background:{GOLD};color:#0F3A2C;font-size:56px;font-weight:800}}
"""


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    at = lambda s, w: reelkit.at(scenes, s, w)  # noqa: E731
    st = [s["start"] for s in scenes]
    E = {"s2": st[1], "goo": at(1, "Google."), "s3": st[2], "s4": st[3], "val": at(3, "vales-oferta"), "s5": st[4],
         "res": at(4, "responde"), "s6": st[5]}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    html = (f'<div {clip("door", 0, E["s2"], 2)}><div id="sign">FECHADO<small>até 2 de janeiro</small></div></div>'
            f'<div {clip("ph", 0, E["s2"], 3)}><div class="sc"></div><div id="nt"><b>Nova encomenda ✓</b>Pago online · 23:14</div></div>'
            f'<div class="card" {clip("hr", E["s2"], E["s3"], 4)}><div class="t">Horário de férias <i>Site</i><i id="gg">Google</i></div>'
            '<div class="row">24 dez<b>até às 13h</b></div><div class="row">25 dez a 1 jan<b>Fechado</b></div><div class="row">2 jan<b>Aberto</b></div></div>'
            f'<div {clip("back", E["s3"], E["s4"], 5)}><small>Voltamos a</small>2 de janeiro 👋</div>'
            f'<div class="ch" {clip("o1", E["s4"], E["s5"], 6)}><i>🛍️</i>Encomendas<u>Online ✓</u></div>'
            f'<div class="ch" {clip("o2", E["val"], E["s5"], 7)}><i>🎁</i>Vales-oferta<u>Online ✓</u></div>'
            f'<div class="card" {clip("fm", E["s5"], E["s6"], 8)}><div class="f">Email</div><div class="f">Mensagem…</div><div class="s">Enviar</div></div>'
            f'<div {clip("re", E["res"], E["s6"], 9)}>Recebemos o seu pedido. Respondemos a 2 de janeiro. Boas Festas! 🎄</div>'
            f'<div {clip("end", E["s6"], total, 10)}><span id="ring"></span><img id="logo" src="assets/logo_mark_white.svg" alt=""><div id="cta"><span>hivecode.pt</span></div></div>')
    js = """
tl.fromTo("#sign", { rotate: -9 }, { rotate: 9, duration: .55, yoyo: true, repeat: Math.max(1, Math.floor(E.s2 / .55) - 1), ease: "sine.inOut" }, 0);
tl.fromTo("#nt", { y: -160, opacity: 0 }, { y: 0, opacity: 1, duration: .3, ease: "back.out(2)" }, .1);
tl.fromTo("#ph", { x: 0 }, { x: 8, duration: .05, yoyo: true, repeat: 7, immediateRender: false }, .1);
tl.fromTo("#hr", { y: 400, opacity: 0, rotate: 3 }, { y: 0, opacity: 1, rotate: 0, duration: .5, ease: "back.out(1.6)" }, E.s2);
tl.fromTo("#hr .row", { x: -60, opacity: 0 }, { x: 0, opacity: 1, duration: .3, stagger: .25, ease: "power2.out" }, E.s2 + .35);
tl.fromTo("#gg", { scale: 1 }, { scale: 1.25, duration: .15, yoyo: true, repeat: 1, ease: "power2.out" }, E.goo);
tl.fromTo("#back", { scale: .4, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.2)" }, E.s3);
tl.fromTo("#o1", { y: 400, rotate: -8, opacity: 0 }, { y: 0, rotate: -3, opacity: 1, duration: .5, ease: "back.out(1.8)" }, E.s4);
tl.fromTo("#o2", { y: 400, rotate: 8, opacity: 0 }, { y: 0, rotate: 3, opacity: 1, duration: .5, ease: "back.out(1.8)" }, E.val);
tl.fromTo(".ch u", { scale: 0 }, { scale: 1, duration: .3, stagger: E.val - E.s4, ease: "back.out(3)" }, E.s4 + .45);
tl.fromTo("#fm", { y: 400, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: "back.out(1.6)" }, E.s5);
tl.fromTo("#re", { scale: 0, transformOrigin: "0% 100%" }, { scale: 1, duration: .4, ease: "back.out(2.4)" }, E.res);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.s6 + .05);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.s6 + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.s6 + .3);
"""
    hits = [("pop", .1), ("click", .15), ("click", .35), ("whoosh", E["s2"]), ("click", E["s2"] + .35), ("click", E["s2"] + .6),
            ("click", E["s2"] + .85), ("pop", E["s3"]), ("whoosh", E["s4"]), ("pop", E["val"]), ("whoosh", E["s5"]),
            ("pop", E["res"]), ("pop", E["s6"] + .1)]
    hfkit.build("2026-12-22-ferias-site-aberto", HERE.parent / "hf", theme="natalverde", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=1.2)


if __name__ == "__main__":
    main()
