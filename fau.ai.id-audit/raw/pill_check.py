import json, sys
_S = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, _S)
from browser_proxy import guarded_chromium  # noqa
from url_safety import make_safe_playwright_route_handler, new_guarded_context  # noqa
from playwright.sync_api import sync_playwright  # noqa

URL = "https://fau.ai.id/"
JS = r"""
() => {
  const out = {};
  const pill = document.querySelector('.status-pill');
  if (pill) { const r = pill.getBoundingClientRect();
    out.pill = {text: pill.innerText.trim().slice(0,60), w: Math.round(r.width), h: Math.round(r.height),
      top: Math.round(r.top), href: pill.getAttribute('href'),
      visibleATF: r.top < innerHeight && r.bottom > 0 && r.top >= 0,
      fs: getComputedStyle(pill).fontSize, role: pill.getAttribute('role')}; }
  const heroBtns = [...document.querySelectorAll('main a, main button')].filter(e=>/hire me|resume/i.test(e.innerText||''))
    .map(e=>{const r=e.getBoundingClientRect(); return {t:e.innerText.trim().slice(0,30), top:Math.round(r.top), h:Math.round(r.height)};});
  out.heroBtns = heroBtns;
  out.vh = innerHeight;
  return out;
}
"""
res = {}
route_handler = make_safe_playwright_route_handler()
with sync_playwright() as p, guarded_chromium(p.chromium, URL) as b:
    for w, h, name in [(375, 812, "mobile"), (1920, 1080, "desktop")]:
        ctx = new_guarded_context(b, route_handler, viewport={"width": w, "height": h},
                                  device_scale_factor=2, is_mobile=(w < 500), has_touch=(w < 500))
        pg = ctx.new_page()
        pg.goto(URL, wait_until="networkidle", timeout=20000)
        res[name] = pg.evaluate(JS)
        ctx.close()
print(json.dumps(res, indent=1))
