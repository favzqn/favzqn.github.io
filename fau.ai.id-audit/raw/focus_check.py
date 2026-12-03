import json, sys
_S = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, _S)
from browser_proxy import guarded_chromium  # noqa
from url_safety import make_safe_playwright_route_handler, new_guarded_context  # noqa
from playwright.sync_api import sync_playwright  # noqa

URL = "https://fau.ai.id/"
JS = r"""
() => {
  const el = document.activeElement;
  if (!el || el === document.body) return {active: 'body'};
  const cs = getComputedStyle(el);
  const r = el.getBoundingClientRect();
  return {active: el.tagName.toLowerCase() + ':' + (el.innerText||'').trim().slice(0,30),
    outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor,
    boxShadow: cs.boxShadow.slice(0,120), w: Math.round(r.width), h: Math.round(r.height),
    visible: r.top < innerHeight && r.bottom > 0};
}
"""
route_handler = make_safe_playwright_route_handler()
out = []
with sync_playwright() as p, guarded_chromium(p.chromium, URL) as b:
    ctx = new_guarded_context(b, route_handler, viewport={"width": 375, "height": 812},
                              device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto(URL, wait_until="networkidle", timeout=20000)
    for i in range(6):
        pg.keyboard.press("Tab")
        out.append(pg.evaluate(JS))
print(json.dumps(out, indent=1))
