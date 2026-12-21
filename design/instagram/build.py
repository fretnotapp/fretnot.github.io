"""Writes the launch posts (and later one-off posts, like 10-christmas) as HTML (1080x1350). Render them with render.sh.

Every post leads with the problem (headline), then the Fret Not feature that solves it (sub line).
Themes: cream, orange, dark, photo. Visuals: phone screenshot, or a graphic drawn in HTML.
"""
import pathlib

HERE = pathlib.Path(__file__).parent

POSTS = [
    # slug, theme, kicker, headline (the problem, in their words), sub (the fix), visual
    dict(slug="1-songbook", theme="photo", kicker="Meet Fret Not",
         h="Learned a song last month? Your fingers forgot. Fret Not&nbsp;didn&rsquo;t.",
         sub="Learn a song once and save it in Fret Not, so you never have to learn it&nbsp;twice.",
         visual="photo"),
    dict(slug="2-pro", theme="cream", kicker='<span class="badge">PRO</span>Fret Not Pro',
         h="The song you love is full of barre&nbsp;chords.",
         sub="Get easy chords at your level with Fret Not&nbsp;Pro.",
         visual="pro"),
    dict(slug="3-play-along", theme="orange", kicker="Play along",
         h="Press play. Start&nbsp;practicing.",
         sub="Play the song from Spotify in one tap, right next to your&nbsp;chords.",
         pt=440, visual="phone:song_details_chords"),
    dict(slug="4-tuner", theme="orange", kicker="Tuner",
         h="Pick it up. Tune it.&nbsp;Play.",
         sub="The tuner is built in, so tuning never holds up your&nbsp;practice.",
         pt=330, visual="phone:tuner"),
    dict(slug="5-strumming", theme="dark", kicker="Strumming pattern",
         h="How did the strumming go&nbsp;again?",
         sub="Save the strumming pattern once. It&rsquo;s right there every time you open the&nbsp;song.",
         visual="strum"),
    dict(slug="6-diagrams", theme="cream", kicker="Chord diagrams",
         h="You know the chord name. Your fingers&nbsp;don&rsquo;t.",
         sub="Every chord shows you where to put each&nbsp;finger.",
         pt=440, visual="phone:chords_details"),
    dict(slug="7-notes", theme="cream", kicker="Notes and links",
         h="Learned it from a YouTube video? Save it with the&nbsp;song.",
         sub="Add your own notes too, like which chords to play in the&nbsp;verse.",
         visual="notes"),
    dict(slug="8-no-ads", theme="orange", kicker="No ads",
         h="Tired of closing pop&#8209;up ads just to see the&nbsp;chords?",
         sub="Fret Not has no ads. Just your songs and their&nbsp;chords.",
         visual="clutter"),
    dict(slug="9-add-song", theme="dark", kicker="Add a song",
         h="Find any song in&nbsp;seconds.",
         sub="Search Spotify or bring in a whole playlist, and it&rsquo;s ready to&nbsp;practice.",
         pt=420, visual="phone:add_song_search"),
    # After the launch: posted the day after Christmas, for people who just got a guitar.
    dict(slug="10-christmas", theme="dark", kicker="New guitar",
         h="Got a guitar for&nbsp;Christmas?",
         sub="Be the 10% still playing next&nbsp;Christmas.",
         visual="picks"),
]

CSS = """
body{background:var(--bg);color:var(--ink)}
.cream{--bg:#FFFBF5;--ink:#2F2318;--h:#2F2318;--sub:#6D5A4A;--kick:#2F2318;--dash:#E57020}
.orange{--bg:#E57020;--ink:#2F2318;--h:#fff;--sub:#2F2318;--kick:#2F2318;--dash:#2F2318}
.dark{--bg:#2F2318;--ink:#FFFBF5;--h:#FFFBF5;--sub:#E9D8C1;--kick:#FFFBF5;--dash:#E57020}
.photo{--bg:#000;--ink:#2F2318;--h:#2F2318;--sub:#3D2E1F;--kick:#2F2318;--dash:#E57020}
.top{position:absolute;left:72px;right:72px;top:68px;z-index:3}
.row{display:flex;justify-content:space-between;align-items:center}
.kicker{display:flex;align-items:center;gap:12px;font-weight:800;font-size:26px;color:var(--kick)}
.kicker::before{content:"";width:26px;height:4px;border-radius:4px;background:var(--dash)}
.badge{background:#E57020;color:#2F2318;font-weight:900;font-size:19px;letter-spacing:.06em;padding:4px 11px;border-radius:8px}
.logo{width:56px;height:56px;border-radius:13px;box-shadow:0 6px 16px rgba(0,0,0,.22)}
h1{margin-top:34px;font-size:82px;color:var(--h);max-width:900px}
.sub{margin:22px 0 0;font-size:32px;font-weight:600;line-height:1.3;color:var(--sub);max-width:860px}
.phone{position:absolute;left:50%;top:var(--pt,500px);width:520px;transform:translateX(-50%) rotate(var(--rot,3deg));filter:drop-shadow(0 34px 44px rgba(20,12,6,.38));z-index:1}
.ring{position:absolute;border-radius:50%;border:52px solid rgba(255,255,255,.12);z-index:0}
.dark .ring{border-color:rgba(229,112,32,.16)}
.cream .ring{border-color:rgba(229,112,32,.12)}
.bigdot{position:absolute;border-radius:50%;z-index:0}
/* photo */
.ph{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}
.fade{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(#FFFBF5 0%,rgba(255,251,245,.94) 45%,rgba(255,251,245,0) 100%);z-index:2}
.inside{position:absolute;left:36px;top:900px;width:300px;box-sizing:border-box;margin:0;padding:24px 26px;list-style:none;background:rgba(255,251,245,.96);border-radius:24px;z-index:4;box-shadow:0 18px 40px rgba(20,12,6,.3);transform:rotate(-2deg)}
.inside li{display:flex;gap:14px;align-items:center;font-size:27px;font-weight:700;line-height:1.2;padding:7px 0;color:#2F2318}
.inside li::before{content:"✓";flex:none;width:30px;height:30px;border-radius:50%;background:#E57020;color:#fff;display:grid;place-items:center;font-size:18px;font-weight:900}
/* pro compare */
.card{position:absolute;left:72px;right:72px;border-radius:28px;padding:28px 36px;z-index:2}
.before{top:400px;padding:22px 30px;background:#F3E9DA;color:#6D5A4A}
.lbl{font-size:24px;font-weight:800;display:flex;justify-content:space-between;align-items:center}
.before .chords{margin-top:6px;font-family:Gabarito;font-weight:800;font-size:58px;letter-spacing:-.02em;color:#8A7564;text-decoration:line-through;text-decoration-thickness:5px;text-decoration-color:rgba(194,65,12,.7)}
.arrow{position:absolute;left:50%;top:742px;transform:translateX(-50%);width:62px;height:62px;border-radius:50%;background:#2F2318;color:#fff;display:grid;place-items:center;font-size:32px;font-weight:900;z-index:3}
.after{top:774px;padding:22px 30px;background:#fff;box-shadow:0 30px 60px rgba(61,46,31,.18);border:3px solid #E57020;color:#2F2318}
.capo{background:#FDEEDB;border:2px solid #E57020;color:#B35A00;font-weight:800;font-size:22px;padding:5px 14px;border-radius:999px}
.diagrams{display:flex;justify-content:space-around;margin-top:8px}
/* strip: says what Fret Not is on every post */
.strip{position:absolute;left:44px;right:44px;bottom:40px;height:108px;border-radius:28px;background:#FFFBF5;display:flex;align-items:center;gap:20px;padding:0 24px;z-index:6;box-shadow:0 16px 40px rgba(20,12,6,.28);color:#2F2318}
.cream .strip{background:#fff}
.strip img{width:66px;height:66px;border-radius:15px}
.strip b{display:block;font-family:Gabarito;font-weight:850;font-size:32px;letter-spacing:-.02em;line-height:1.05}
.strip span{font-size:23px;font-weight:600;color:#6D5A4A}
.strip em{margin-left:auto;font-style:normal;font-weight:800;font-size:23px;background:#E57020;color:#fff;padding:12px 22px;border-radius:999px;white-space:nowrap}
.hard{background:#EADCCB;color:#6D5A4A;font-weight:800;font-size:22px;padding:5px 14px;border-radius:999px}
/* strum */
.strum{position:absolute;left:72px;right:72px;top:580px;background:#FFFBF5;color:#2F2318;border-radius:32px;padding:40px 44px 44px;z-index:2;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.strum .song{display:flex;align-items:center;gap:18px}
.art{width:80px;height:80px;border-radius:14px;background:linear-gradient(135deg,#3D2E1F,#6D5A4A);display:grid;place-items:center;color:#FFFBF5;font-size:40px;flex:none}
.strum .song b{display:block;font-size:32px;font-weight:800}
.strum .song span{font-size:24px;color:#6D5A4A}
.strum .tag{margin:30px 0 14px;font-size:20px;font-weight:800;letter-spacing:.08em;color:#6D5A4A}
.beats{display:flex;justify-content:space-between;align-items:flex-end}
.beat{display:flex;flex-direction:column;align-items:center;gap:8px;width:120px}
.beat svg{width:66px;height:120px}
.beat b{font-family:Gabarito;font-size:44px;font-weight:850}
.beat.u svg{transform:rotate(180deg)}
.beat.rest{opacity:.25}
.strum .hand{margin:26px 0 0;font-size:36px;color:#B35A00;transform:rotate(-1.5deg)}
/* notes */
.ncard{position:absolute;left:96px;right:96px;background:#fff;border-radius:28px;padding:30px 36px;z-index:2;box-shadow:0 24px 50px rgba(61,46,31,.16);color:#2F2318}
.ncard .t{font-size:19px;font-weight:800;letter-spacing:.08em;color:#6D5A4A;margin-bottom:14px}
.ncard p{margin:0;font-size:29px;line-height:1.45}
.link{display:flex;align-items:center;gap:20px}
.yt{width:84px;height:60px;border-radius:14px;background:#FF0033;display:grid;place-items:center;flex:none}
.yt::after{content:"";border-left:22px solid #fff;border-top:13px solid transparent;border-bottom:13px solid transparent;margin-left:5px}
.link b{display:block;font-size:29px}
.link span{font-size:23px;color:#6D5A4A}
.part{display:flex;align-items:center;gap:18px;margin:6px 0 16px}
.part em{font-style:normal;font-weight:800;font-size:26px;width:128px;color:#6D5A4A}
.part .pills{margin:0}
.part strong{font-family:Gabarito;font-weight:850;font-size:38px;color:#B35A00}
.scrib{margin:4px 0 0;font-size:40px;color:#B35A00;transform:rotate(-1.5deg)}
/* picks: 9 in 10 quit, you're the orange one */
.picks{position:absolute;left:72px;right:72px;top:500px;display:grid;grid-template-columns:repeat(5,1fr);row-gap:34px;justify-items:center;z-index:2}
.picks svg{width:132px;height:158px}
.picks .gone path{fill:rgba(255,251,245,.13)}
.picks .you{position:relative;transform:rotate(-10deg) scale(1.12)}
.picks .you path{fill:#E57020}
.picks .you svg{overflow:visible;filter:drop-shadow(0 14px 22px rgba(229,112,32,.45))}
.picks .you b{position:absolute;left:0;right:0;top:52px;text-align:center;font-family:Gabarito;font-weight:850;font-size:34px;color:#2F2318}
.stat{position:absolute;left:72px;right:72px;top:960px;font-size:30px;font-weight:700;line-height:1.35;color:#E9D8C1;z-index:2}
.stat strong{color:#FFFBF5}
/* clutter */
.sheet{position:absolute;left:72px;right:72px;top:500px;z-index:0}
.sheet div{height:22px;border-radius:11px;background:rgba(47,35,24,.14);margin-bottom:26px}
.popup{position:absolute;width:420px;height:250px;border-radius:24px;background:#3D2E1F;color:#FFFBF5;z-index:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-shadow:0 24px 50px rgba(47,35,24,.35)}
.popup b{font-family:Gabarito;font-size:64px;letter-spacing:.08em;opacity:.5}
.popup span{font-size:24px;font-weight:700;opacity:.7}
.popup .x{position:absolute;top:14px;right:16px;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.18);display:grid;place-items:center;font-size:30px;opacity:1}
.mess{position:absolute;left:72px;right:72px;top:520px;z-index:1}
.mess div{background:rgba(255,255,255,.16);border-radius:16px;height:58px;margin-bottom:14px;display:flex;align-items:center;padding:0 24px;font-size:24px;font-weight:700;color:rgba(47,35,24,.45)}
.mess .ad{background:rgba(47,35,24,.22);color:rgba(255,255,255,.75);justify-content:center;letter-spacing:.12em;font-size:20px}
.clean{position:absolute;left:120px;right:120px;top:860px;background:#FFFBF5;border-radius:30px;padding:34px 38px;z-index:2;box-shadow:0 34px 70px rgba(47,35,24,.4);transform:rotate(-2deg);color:#2F2318}
.clean .song{display:flex;align-items:center;gap:20px}
.clean .art{width:92px;height:92px}
.clean b{display:block;font-size:36px;font-weight:800}
.clean span{font-size:25px;color:#6D5A4A}
.pills{display:flex;gap:12px;margin-top:24px}
.pills i{font-style:normal;font-weight:800;font-size:26px;padding:8px 20px;border-radius:999px;background:#F3E9DA}
.pills i.c{background:#FDEEDB;border:2px solid #E57020;color:#B35A00}
"""

ARROW = '<svg viewBox="0 0 66 120"><path d="M33 116 L4 72 H22 V6 H44 V72 H62 Z" fill="#E57020"/></svg>'


def visual(p):
    v = p["visual"]
    if v == "photo":
        items = "".join(f"<li>{t}</li>" for t in ["Save your songs", "Easy chords", "Play along", "Built-in tuner"])
        return f'<img class="ph" src="assets/phone_couch.jpg"><div class="fade"></div><ul class="inside">{items}</ul>'
    if v.startswith("phone:"):
        name = v.split(":")[1]
        rings = {"orange": '<div class="ring" style="width:760px;height:760px;right:-300px;top:560px"></div>',
                 "dark": '<div class="ring" style="width:820px;height:820px;left:-360px;top:620px"></div>',
                 "cream": '<div class="bigdot" style="width:680px;height:680px;left:200px;top:760px;background:#F3E9DA"></div>'}
        pt = p.get("pt", 500)
        return rings[p["theme"]] + f'<img class="phone" style="--pt:{pt}px" src="assets/{name}.png">'
    if v == "pro":
        m = "{w:195,ink:'#8A7564',dot:'#8A7564'"
        return ('<div class="card before"><div class="lbl"><span>How it&rsquo;s written</span><span class="hard">Hard</span></div>'
                '<div class="diagrams" id="o"></div></div><div class="arrow">↓</div>'
                '<div class="card after"><div class="lbl"><span>At your level</span><span class="capo">Capo 4</span></div>'
                '<div class="diagrams" id="d"></div></div>'
                "<script>document.getElementById('o').innerHTML="
                f"chord('C#m',[-1,1,3,3,2,1],[0,1,3,4,2,1],{m},base:4,barre:[1,1,5]}})"
                f"+chord('E',[0,2,2,1,0,0],[0,2,3,1,0,0],{m},base:1}})"
                f"+chord('B',[-1,1,3,3,3,1],[0,1,2,3,4,1],{m},base:2,barre:[1,1,5]}});"
                "document.getElementById('d').innerHTML=chord('Am',[-1,0,2,2,1,0],[0,0,2,3,1,0],{w:195,base:1})"
                "+chord('C',[-1,3,2,0,1,0],[0,3,2,0,1,0],{w:195,base:1})+chord('G',[3,2,0,0,0,3],[2,1,0,0,0,3],{w:195,base:1});</script>")
    if v == "strum":
        # Riptide's pattern as written in the app: D-DU-U-DU (D, rest, D, U, rest, U, D, U)
        beats = [("d", "D"), ("rest d", ""), ("d", "D"), ("u", "U"), ("rest u", ""), ("u", "U"), ("d", "D"), ("u", "U")]
        cells = "".join(f'<div class="beat {c}">{ARROW}<b>{t or "&nbsp;"}</b></div>' for c, t in beats)
        return ('<div class="ring" style="width:700px;height:700px;right:-280px;top:-260px"></div>'
                '<div class="strum"><div class="song"><div class="art">♪</div>'
                '<div><b>Riptide</b><span>Vance Joy · Capo 1</span></div></div>'
                f'<div class="tag">STRUMMING</div><div class="beats">{cells}</div>'
                '<p class="hand">Slow down on the chorus</p></div>')
    if v == "notes":
        def line(part, chords, rep=""):
            pills = "".join(f"<i>{c}</i>" for c in chords)
            return f'<div class="part"><em>{part}</em><div class="pills">{pills}</div><strong>{rep}</strong></div>'
        return ('<div class="bigdot" style="width:720px;height:720px;right:-200px;top:640px;background:#F3E9DA"></div>'
                '<div class="ncard" style="top:540px"><div class="t">MY NOTES</div>'
                + line("Verse", ["Am", "C", "D"], "×3") + line("Chorus", ["G", "D", "Em", "C"])
                + '<p class="hand scrib">Slow down on the bridge!</p></div>'
                '<div class="ncard" style="top:880px;left:150px;right:72px;transform:rotate(-1.5deg)"><div class="t">LEARNED FROM</div>'
                '<div class="link"><div class="yt"></div><div><b>Easy guitar lesson for beginners</b><span>youtube.com</span></div></div></div>')
    if v == "clutter":
        sheet = "".join(f'<div style="width:{w}%"></div>' for w in (70, 92, 55, 85, 64, 90, 48, 80, 72, 88))
        return (f'<div class="sheet">{sheet}</div>'
                '<div class="popup" style="left:90px;top:520px;transform:rotate(-4deg)"><span class="x">×</span><b>AD</b><span>Skip in 5</span></div>'
                '<div class="popup" style="left:470px;top:600px;transform:rotate(3deg)"><span class="x">×</span><b>AD</b><span>Watch to continue</span></div>'
                '<div class="clean"><div class="song"><div class="art">♪</div>'
                '<div><b>Riptide</b><span>Vance Joy</span></div></div>'
                '<div class="pills"><i>Am</i><i>G</i><i>C</i><i class="c">Capo 1</i></div></div>')
    if v == "picks":
        pick = '<svg viewBox="0 0 100 120"><path d="M50 4C80 4 96 14 96 34C96 62 66 92 50 116C34 92 4 62 4 34C4 14 20 4 50 4Z"/></svg>'
        cells = "".join(f'<div class="gone">{pick}</div>' for _ in range(9))
        cells = cells[:4 * len(f'<div class="gone">{pick}</div>')] + f'<div class="you">{pick}<b>You</b></div>' + cells[4 * len(f'<div class="gone">{pick}</div>'):]
        return ('<div class="ring" style="width:760px;height:760px;right:-440px;top:-420px"></div>'
                f'<div class="picks">{cells}</div>'
                '<p class="stat"><strong>9 in 10 beginners quit within a year.</strong> Most within the first 90&nbsp;days. '
                'Save the songs you love in Fret&nbsp;Not, and keep&nbsp;practicing.</p>')
    raise ValueError(v)


TEMPLATE = """<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="_shared.css"><script src="chords.js"></script>
<style>{css}</style></head><body class="{theme} grain">
{visual}
<div class="top"><div class="kicker">{kicker}</div>
<h1>{h}</h1><p class="sub">{sub}</p></div>
<div class="strip"><img src="../../fret_not_icon.png"><div><b>Fret Not</b><span>The guitar practice app for beginners</span></div><em>Free on iPhone</em></div>
</body></html>
"""

for p in POSTS:
    (HERE / f"{p['slug']}.html").write_text(
        TEMPLATE.format(css=CSS, theme=p["theme"], visual=visual(p), kicker=p["kicker"], h=p["h"], sub=p["sub"]),
        encoding="utf-8")
print("wrote", len(POSTS), "posts")
