import json, sys
_S = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, _S)
from browser_proxy import guarded_chromium  # noqa
from url_safety import make_safe_playwright_route_handler, new_guarded_context  # noqa
from playwright.sync_api import sync_playwright  # noqa

URL = "https://fau.ai.id/"
route_handler = make_safe_playwright_route_handler()
JS_CONTRAST = r"""
() => {
  const lum = c => { const [r,g,b] = c; const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if(!m) return null;
    const p = m[1].split(',').map(parseFloat); return {rgb:[p[0],p[1],p[2]], a: p.length>3?p[3]:1}; };
  const bgOf = el => { let e = el; while (e) { const c = parse(getComputedStyle(e).backgroundColor);
      if (c && c.a > 0.5) return c.rgb; e = e.parentElement; } return [255,255,255]; };
  const ratio = (f,b) => { const L1 = lum(f), L2 = lum(b); const [hi,lo] = L1>L2?[L1,L2]:[L2,L1]; return (hi+0.05)/(lo+0.05); };
  const out = {fails: [], checked: 0};
  const sel = 'p,span,a,li,h1,h2,h3,h4,button,td,figcaption,small,label';
  for (const el of document.querySelectorAll(sel)) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.opacity === '0') continue;
    const txt = (el.childNodes.length && [...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim())) ? el : null;
    if (!txt) continue;
    const fg = parse(cs.color); if (!fg || fg.a < 0.5) continue;
    const bg = bgOf(el);
    const cr = ratio(fg.rgb, bg);
    const fs = parseFloat(cs.fontSize); const bold = parseInt(cs.fontWeight) >= 700;
    const large = fs >= 24 || (fs >= 18.66 && bold);
    const need = large ? 3 : 4.5;
    out.checked++;
    if (cr < need) out.fails.push({tag: el.tagName.toLowerCase(), text: (el.innerText||'').trim().slice(0,50),
      fs, color: cs.color, bg: 'rgb('+bg.join(',')+')', ratio: Math.round(cr*100)/100, need});
  }
  return out;
}
"""
JS_SHIFT = r"""
() => {
  // crude CLS-ish: elements with fixed position shifting content? just report hero image load state + font metrics
  const imgs = [...document.images].slice(0,5).map(i=>({src:i.currentSrc.split('/').pop(), complete:i.complete, w:i.naturalWidth}));
  const hero = document.querySelector('h1');
  return {imgs, h1Top: hero?Math.round(hero.getBoundingClientRect().top):null,
    navVisible: !!document.querySelector('nav a')};
}
"""
with sync_playwright() as p, guarded_chromium(p.chromium, URL) as b:
    ctx = new_guarded_context(b, route_handler, viewport={"width": 375, "height": 812},
                              device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto(URL, wait_until="networkidle", timeout=20000)
    c = pg.evaluate(JS_CONTRAST)
    s = pg.evaluate(JS_SHIFT)
    print(json.dumps({"contrast": c, "shift": s}, indent=1))