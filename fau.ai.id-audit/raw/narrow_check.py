import json, sys
_S = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, _S)
from browser_proxy import guarded_chromium  # noqa
from url_safety import make_safe_playwright_route_handler, new_guarded_context  # noqa
from playwright.sync_api import sync_playwright  # noqa

URL = "https://fau.ai.id/"
JS_NARROW = r"""
() => {
  const nav = document.querySelector('nav');
  const links = nav ? [...nav.querySelectorAll('a')].map(a=>{const r=a.getBoundingClientRect();
    return {t:(a.innerText||'').trim().slice(0,20), l:Math.round(r.left), r:Math.round(r.right), h:Math.round(r.height), w:Math.round(r.width)};}) : [];
  const overflowers = [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();
    return r.right > innerWidth + 1 && r.width > 0 && getComputedStyle(e).position !== 'fixed';})
    .slice(0,8).map(e=>({tag:e.tagName.toLowerCase(), cls:(e.className+'').slice(0,40), right:Math.round(e.getBoundingClientRect().right)}));
  // focus ring check
  const a = document.querySelector('nav a');
  let focusStyle = null;
  if (a) { a.focus(); const cs = getComputedStyle(a);
    focusStyle = {outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor, boxShadow: cs.boxShadow.slice(0,80)}; }
  return {vw: innerWidth, scrollW: document.documentElement.scrollWidth,
    hScroll: document.documentElement.scrollWidth > innerWidth + 1,
    navLinks: links, overflowers, focusStyle,
    baseFont: getComputedStyle(document.body).fontSize};
}
"""
res = {}
route_handler = make_safe_playwright_route_handler()
with sync_playwright() as p, guarded_chromium(p.chromium, URL) as b:
    for w, h, name in [(320, 568, "w320"), (768, 1024, "w768")]:
        ctx = new_guarded_context(b, route_handler, viewport={"width": w, "height": h},
                                  device_scale_factor=2, is_mobile=(w < 500), has_touch=(w < 500))
        pg = ctx.new_page()
        pg.goto(URL, wait_until="networkidle", timeout=20000)
        res[name] = pg.evaluate(JS_NARROW)
        if w == 320:
            pg.screenshot(path="screenshots/fau_ai_id_320_atf.png", clip={"x":0,"y":0,"width":320,"height":568})
        ctx.close()
print(json.dumps(res, indent=1))
