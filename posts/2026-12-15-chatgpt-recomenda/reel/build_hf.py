"""HyperFrames reel 15/12 "O ChatGPT recomenda a sua empresa?" (neve theme).

python posts/2026-12-15-chatgpt-recomenda/reel/build_hf.py   -> reel-hf.mp4, cover-hf.jpg
Frame 0: a chat already asks for a trusted company nearby. Three answer cards pop in; a four-item checklist
(what, where, hours, contact) ticks; "your site" card stays grey with a red X while the others glow; logo and site.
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
    ("Recomende-me uma empresa de confiança aqui perto.", 92, {"confiança"}),
    ("Cada vez mais clientes perguntam ao ChatGPT ou ao Google, e recebem uma resposta pronta.", 82, {"ChatGPT", "Google,"}),
    ("Essa resposta vem de sites com informação clara: o que faz, onde fica, o horário e o contacto.", 80, {"informação", "clara:"}),
    ("Se o seu site não diz isto, a recomendação vai para outro.", 90, {"outro."}),
    ("Mockup e orçamento gratuitos em hivecode.pt.", 104, {"hivecode.pt."}),
]

INK, RED, GOLD = "#10233F", "#C41E3A", "#FFD84D"
CSS = f"""
#chat{{position:absolute;left:150px;top:380px;width:780px;padding:30px;border-radius:40px;background:#fff;box-shadow:0 50px 100px -40px rgba(16,35,63,.45)}}
#q{{margin-left:auto;width:max-content;max-width:600px;padding:24px 32px;border-radius:32px 32px 8px 32px;background:{INK};color:#fff;font-size:40px;font-weight:700;line-height:1.2}}
.a{{display:flex;align-items:center;gap:22px;margin-top:22px;padding:20px 26px;border-radius:24px;background:#eef3f8;color:{INK};font-size:38px;font-weight:800}}
.a i{{width:64px;height:64px;border-radius:18px;background:#dbe5ef;display:grid;place-items:center;font-style:normal;font-size:36px}}
.a b{{margin-left:auto;color:#1f8a4c;font-size:44px}}
#you{{position:absolute;left:150px;top:830px;width:780px;padding:20px 26px;border-radius:24px;border:5px dashed #9aa9bd;background:#f6f8fb;color:#6c7f9c;
 font-size:38px;font-weight:800;display:flex;align-items:center;gap:22px;box-sizing:border-box}}
#you i{{width:64px;height:64px;border-radius:18px;background:#e3e8ef;display:grid;place-items:center;font-style:normal;font-size:36px}}
#x{{margin-left:auto;width:70px;height:70px;border-radius:50%;background:{RED};color:#fff;display:grid;place-items:center;font-size:44px;font-weight:900}}
#ck{{position:absolute;left:230px;top:430px;width:620px;padding:24px 40px;border-radius:36px;background:#fff;box-shadow:0 50px 100px -40px rgba(16,35,63,.45)}}
.ci{{display:flex;justify-content:space-between;align-items:center;height:108px;border-bottom:3px dashed #d6e0ea;font-size:46px;font-weight:700;color:{INK}}}
.ci:last-child{{border-bottom:0}}.ci span{{width:64px;height:64px;border-radius:16px;border:6px solid {INK};position:relative}}
.ci b{{position:absolute;inset:-6px;border-radius:16px;background:{GOLD};display:grid;place-items:center;font-size:40px;font-weight:900}}
#ring{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;border:8px solid {RED}}}
#logo{{position:absolute;left:420px;top:500px;width:240px;height:240px}}
#cta{{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center}}
#cta span{{padding:30px 60px;border-radius:999px;background:{INK};color:#fff;font-size:56px;font-weight:800}}
"""
ANSWERS = [("🏪", "Empresa A"), ("🛠️", "Empresa B"), ("📍", "Empresa C")]
CHECKS = ["O que faz", "Onde fica", "Horário", "Contacto"]


def main():
    total, scenes = reelkit.voice(SCENES, WORK / "voz.mp3")
    at = lambda s, w: reelkit.at(scenes, s, w)  # noqa: E731
    st = [s["start"] for s in scenes]
    E = {"s2": st[1], "res": at(1, "resposta"), "s3": st[2], "faz": at(2, "faz,"), "fica": at(2, "fica,"), "hor": at(2, "horário"),
         "con": at(2, "contacto."), "s4": st[3], "out": at(3, "outro."), "s5": st[4], "site": at(4, "hivecode.pt.")}
    clip = lambda i, a, b, n: f'id="{i}" class="clip" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{n}"'  # noqa: E731
    answers = "".join(f'<div class="a" id="a{k}"><i>{e}</i>{n}<b>✓</b></div>' for k, (e, n) in enumerate(ANSWERS))
    html = (f'<div {clip("chat", 0, E["s3"], 2)}><div id="q">Recomende-me uma empresa de confiança aqui perto.</div>{answers}</div>'
            f'<div {clip("ck", E["s3"], E["s4"], 3)}>' + "".join(f'<div class="ci">{c}<span><b id="k{k}">✓</b></span></div>' for k, c in enumerate(CHECKS)) + '</div>'
            f'<div {clip("chat2", E["s4"], E["s5"], 4)} style="position:absolute;inset:0"><div id="chatb" style="position:absolute;left:150px;top:380px;width:780px;padding:30px;'
            'border-radius:40px;background:#fff;box-shadow:0 50px 100px -40px rgba(16,35,63,.45)">'
            + answers.replace('id="a', 'id="b') + '</div><div id="you"><i>🏢</i>O seu site<span id="x">✕</span></div></div>'
            f'<div {clip("end", E["s5"], total, 5)}><span id="ring"></span><img id="logo" src="assets/logo_mark.svg" alt=""><div id="cta"><span>hivecode.pt</span></div></div>')
    js = """
tl.fromTo("#q", { scale: 1 }, { scale: 1.04, duration: .3, yoyo: true, repeat: 1, ease: "sine.inOut" }, .1);
tl.fromTo(".a[id^=a]", { x: -300, opacity: 0 }, { x: 0, opacity: 1, duration: .4, stagger: .25, ease: "back.out(1.8)" }, E.res - .3);
tl.fromTo("#ck", { y: 500, opacity: 0, rotate: 3 }, { y: 0, opacity: 1, rotate: 0, duration: .5, ease: "back.out(1.6)" }, E.s3);
[E.faz, E.fica, E.hor, E.con].forEach((t, i) => tl.fromTo("#k" + i, { scale: 0, rotate: -30 }, { scale: 1, rotate: 0, duration: .3, ease: "back.out(3)" }, t));
tl.fromTo("#chatb", { opacity: .4 }, { opacity: 1, duration: .3 }, E.s4);
tl.fromTo("#you", { y: 200, opacity: 0 }, { y: 0, opacity: 1, duration: .45, ease: "back.out(1.8)" }, E.s4 + .1);
tl.fromTo("#x", { scale: 3, opacity: 0, rotate: -40 }, { scale: 1, opacity: 1, rotate: 0, duration: .25, ease: "power4.in" }, E.out - .2);
tl.fromTo("#you", { x: 0 }, { x: 12, duration: .05, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, E.out + .05);
tl.fromTo("#logo", { scale: 2.2, rotate: -90, opacity: 0 }, { scale: 1, rotate: 0, opacity: 1, duration: .55, ease: "expo.out" }, E.s5 + .05);
tl.fromTo("#ring", { scale: .4, opacity: .95 }, { scale: 2.2, opacity: 0, duration: .7, ease: "power3.out" }, E.s5 + .4);
tl.fromTo("#cta", { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: "back.out(2.4)" }, E.site);
"""
    hits = [("pop", .1), ("pop", E["res"] - .3), ("pop", E["res"] - .05), ("pop", E["res"] + .2), ("whoosh", E["s3"]),
            ("click", E["faz"]), ("click", E["fica"]), ("click", E["hor"]), ("click", E["con"]), ("whoosh", E["s4"]),
            ("thump", E["out"] - .05), ("pop", E["s5"] + .1), ("pop", E["site"])]
    hfkit.build("2026-12-15-chatgpt-recomenda", HERE.parent / "hf", theme="neve", total=total, html=html, css=CSS, js=js, ev=E,
                scenes=scenes, voice=WORK / "voz.mp3", hits=hits, out_mp4=HERE / "reel-hf.mp4", cover=E["res"] + .9)


if __name__ == "__main__":
    main()
