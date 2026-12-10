"""Build the review site from the page embeds in the Agita repo.

Each embed in ~/agita-project/pages/vsl-jan-2027/ is wrapped in a full HTML document so it renders
as it will in Kartra. index.html shows the pages in tabs, with a phone/desktop width switch.
Add a later deliverable (emails, thank-you page) by adding a line to PAGES.
"""
import pathlib
import shutil

SRC = pathlib.Path.home() / "agita-project/pages/vsl-jan-2027"
OUT = pathlib.Path(__file__).parent
ADS_URL = "https://haphuongharley-wq.github.io/agita-ads-review/"

EMAILS = pathlib.Path.home() / "agita-project/emails/jan27-registrant-kartra"

# (file in this site, embed in SRC or None if the file is copied as is, tab label, one-line description)
PAGES = [
    ("registrering.html", "registrering-embed.html", "Registreringsside",
     "Siden folk kommer til fra annonsene. Kun gratisvideoen, ingen pris eller workshop."),
    ("vsl.html", "vsl-embed.html", "VSL-side",
     "Etter påmelding. Øverst bare videoen. Tilbudet ligger under og glir inn når man scroller ned."),
    ("email/index.html", None, "E-poster",
     "Til påmeldte som ikke har kjøpt: videoen med en gang, så 6 e-poster fra ti dager før workshopen. Uten datoer, brukes i hver runde. Stopper når noen kjøper."),
    ("epost-kjopere/index.html", None, "Påminnelser kjøpere",
     "Til dem som har kjøpt billett: 21 e-poster fra kjøp til siste kveld 20. januar. Tilpasset fra novembersekvensen, uten Zoom, materialliste og gratis opptak."),
    ("epost-kurs/index.html", None, "Salg av kurset",
     "Etter workshopen: 11 e-poster som selger Kunsten å male, til dørene stenger mandag 25. januar kl. 23:59. Bonusene følger de to salgssidene: kveldsbonus fra pitchen dag 2 til og med siste kveld, så 8 bonuser fra torsdag."),
]
WORKSHOP_EMAILS = pathlib.Path.home() / "agita-project/emails/jan27-workshop-kartra"

HEAD = """<!DOCTYPE html><html lang="no"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>{title}</title></head><body>
"""

if (SRC / "img").exists():
    shutil.copytree(SRC / "img", OUT / "img", dirs_exist_ok=True)
(OUT / "email").mkdir(exist_ok=True)
shutil.copy(EMAILS / "preview-alle.html", OUT / "email/index.html")
shutil.copytree(EMAILS / "banners", OUT / "email/banners", dirs_exist_ok=True)
for series in ("kjopere", "kurs"):
    (OUT / f"epost-{series}").mkdir(exist_ok=True)
    shutil.copy(WORKSHOP_EMAILS / series / "preview-alle.html", OUT / f"epost-{series}/index.html")
    shutil.copytree(WORKSHOP_EMAILS / series / "banners", OUT / f"epost-{series}/banners", dirs_exist_ok=True)
for out, embed, label, _ in PAGES:
    if embed is None:
        continue
    (OUT / out).write_text(HEAD.format(title=f"AB5 · {label}") + (SRC / embed).read_text() + "\n</body></html>\n")

tabs = "".join(
    f'<button role="tab" data-src="{out}" data-desc="{desc}" aria-selected="{str(i == 0).lower()}">{label}</button>'
    for i, (out, _, label, desc) in enumerate(PAGES))
first = PAGES[0]

index = f"""<!DOCTYPE html><html lang="no"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>AB5 januar 2027: sider og e-poster til godkjenning</title>
<style>
:root{{--bg:#F7F3EA;--ink:#2C3550;--muted:#5A5F6E;--accent:#C8664A;color-scheme:light}}
*{{box-sizing:border-box}}
html,body{{height:100%}}
body{{margin:0;display:flex;flex-direction:column;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,'Helvetica Neue',Arial,sans-serif}}
header{{background:var(--ink);color:#fff;padding:20px 16px 0}}
.wrap{{max-width:1200px;margin:0 auto}}
h1{{font-family:Georgia,serif;font-size:26px;margin:0 0 4px}}
header p{{margin:0;color:#D5D9E4;font-size:15px}}
nav{{display:flex;flex-wrap:wrap;gap:4px;margin-top:16px}}
nav button,nav a{{font:600 15px/1 -apple-system,'Helvetica Neue',Arial,sans-serif;color:#fff;background:none;border:0;border-radius:8px 8px 0 0;padding:12px 16px;cursor:pointer;text-decoration:none;min-height:44px}}
nav button[aria-selected=true]{{background:var(--bg);color:var(--ink)}}
nav button:hover,nav a:hover{{background:rgba(255,255,255,.12)}}
nav button[aria-selected=true]:hover{{background:var(--bg)}}
nav a{{margin-left:auto;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:12px 16px;margin-bottom:6px}}
:focus-visible{{outline:3px solid var(--accent);outline-offset:2px}}
.bar{{display:flex;flex-wrap:wrap;align-items:center;gap:12px;padding:12px 16px}}
.bar p{{margin:0;color:var(--muted);flex:1 1 320px}}
.bar .seg{{display:flex;border:1px solid #D5CDBB;border-radius:999px;overflow:hidden}}
.bar .seg button{{font:600 14px/1 -apple-system,'Helvetica Neue',Arial,sans-serif;border:0;background:#fff;color:var(--ink);padding:10px 14px;min-height:40px;cursor:pointer}}
.bar .seg button[aria-pressed=true]{{background:var(--ink);color:#fff}}
.bar > a{{color:var(--ink);font-weight:600;font-size:14px;padding:12px 0}}
.stage{{flex:1;display:flex;justify-content:center;padding:0 16px 16px;min-height:0}}
iframe{{width:100%;height:100%;min-height:70vh;border:1px solid #D5CDBB;border-radius:10px;background:#fff;box-shadow:0 10px 30px -18px rgba(44,53,80,.5);transition:max-width .25s}}
.phone iframe{{max-width:390px}}
@media (prefers-reduced-motion:reduce){{iframe{{transition:none}}}}
</style></head><body>
<header><div class="wrap">
<h1>Sider og e-poster, januar 2027</h1>
<p>AB5 Kunstskole. Sidene og e-postene i den nye trakten, til godkjenning. Video, betalingslenker og skjema kobles til i Kartra.</p>
<nav role="tablist">{tabs}<a href="{ADS_URL}" target="_blank" rel="noopener">Annonser ↗</a></nav>
</div></header>
<div class="wrap bar"><p id="desc">{first[3]}</p>
<div class="seg" role="group" aria-label="Skjermstørrelse"><button data-w="phone" aria-pressed="true">Mobil</button><button data-w="desktop" aria-pressed="false">PC</button></div>
<a id="open" href="{first[0]}" target="_blank" rel="noopener">Åpne i ny fane ↗</a></div>
<div class="stage phone" id="stage"><iframe id="view" src="{first[0]}" title="Forhåndsvisning"></iframe></div>
<script>
var view=document.getElementById('view'),open=document.getElementById('open'),desc=document.getElementById('desc'),stage=document.getElementById('stage');
function show(btn){{
  document.querySelectorAll('[role=tab]').forEach(function(b){{b.setAttribute('aria-selected',b===btn)}});
  view.src=btn.dataset.src;open.href=btn.dataset.src;desc.textContent=btn.dataset.desc;
  history.replaceState(null,'','#'+btn.dataset.src.replace('.html','').replace('/index',''));
}}
document.querySelectorAll('[role=tab]').forEach(function(b){{b.addEventListener('click',function(){{show(b)}})}});
document.querySelectorAll('[data-w]').forEach(function(b){{b.addEventListener('click',function(){{
  document.querySelectorAll('[data-w]').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});
  stage.classList.toggle('phone',b.dataset.w==='phone');
}})}});
var h=location.hash.slice(1),start=document.querySelector('[data-src="'+h+'.html"],[data-src="'+h+'/index.html"]');if(start)show(start);
</script>
</body></html>
"""
(OUT / "index.html").write_text(index)
print("ok:", ", ".join(p[0] for p in PAGES))
