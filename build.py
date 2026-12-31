"""videos.json + img/<name>.jpg -> <name>/index.html, a page that opens the video in the YouTube app."""
import html, json, pathlib
BASE = "https://0rigreenberg.github.io/watch"
CHANNEL = "https://www.youtube.com/@OGtradingwyckoff"
PAGE = """<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>@T@ | OG TRADING</title><meta property="og:title" content="@T@"><meta property="og:image" content="@BASE@/img/@N@.jpg">
<style>*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#0F1B2D;color:#FBFAF7;font:18px/1.5 Arial,sans-serif;text-align:center}main{width:100%;max-width:520px;padding:24px 20px}img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border:1px solid #B08A2E}h1{font-size:23px;line-height:1.35;margin:20px 0 22px}.go{display:block;background:#D9B24C;color:#0F1B2D;font-size:21px;font-weight:700;text-decoration:none;padding:17px 20px}.web{display:inline-block;margin-top:14px;padding:10px;color:#CBD3DE}</style></head>
<body><main><a class="app" href="@W@"><img src="../img/@N@.jpg" alt=""></a><h1>@T@</h1><a class="go app" href="@W@">לצפייה באפליקציית יוטיוב</a><a class="web" href="@W@">לצפייה בדפדפן</a></main>
<script>
var id = '@ID@', web = 'https://www.youtube.com/watch?v=' + id, ua = navigator.userAgent, app = null;
if (/Android/i.test(ua)) app = 'intent://www.youtube.com/watch?v=' + id + '#Intent;scheme=https;package=com.google.android.youtube;S.browser_fallback_url=' + encodeURIComponent(web) + ';end';
else if (/iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) app = 'youtube://www.youtube.com/watch?v=' + id;
if (app) { document.querySelectorAll('.app').forEach(function (a) { a.href = app; }); addEventListener('load', function () { location.href = app; }); }
else location.replace(web);
</script></body></html>
"""
for name, v in json.loads(pathlib.Path("videos.json").read_text("utf-8")).items():
    assert pathlib.Path(f"img/{name}.jpg").exists(), name
    p = PAGE
    for k, x in {"BASE": BASE, "N": name, "ID": v["id"], "T": html.escape(v["title"]), "W": "https://www.youtube.com/watch?v=" + v["id"]}.items():
        p = p.replace(f"@{k}@", x)
    pathlib.Path(name).mkdir(exist_ok=True)
    pathlib.Path(name, "index.html").write_text(p, "utf-8", newline="\n")
pathlib.Path("index.html").write_text(f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>OG TRADING</title><meta http-equiv="refresh" content="0;url={CHANNEL}"><a href="{CHANNEL}">OG TRADING</a>\n', "utf-8", newline="\n")
