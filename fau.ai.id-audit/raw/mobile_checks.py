#!/usr/bin/env python3
"""Mobile 375x812 checks: touch targets (WCAG 2.2 AA 24px / 48px aim),
horizontal scroll, base font, above-fold visibility, contrast-ish text size."""
import json, os, sys
_S = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, _S)
from browser_proxy import guarded_chromium  # noqa
from url_safety import make_safe_playwright_route_handler, new_guarded_context  # noqa
from playwright.sync_api import sync_playwright  # noqa

URL = "https://fau.ai.id/"
JS = r"""
() => {
  const vw = innerWidth, vh = innerHeight;
  const out = {vw, vh, scrollW: document.documentElement.scrollWidth,
    hScroll: document.documentElement.scrollWidth > vw + 1,
    baseFont: getComputedStyle(document.body).fontSize,
    targets: [], h1: null, ctas: [], smallText: [], focusables: 0};
  const els = [...document.querySelectorAll('a,button,input,select,textarea,[role=button],[role=link]')];
  out.focusables = els.length;
  for (const el of els) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const visible = r.top < vh && r.bottom > 0 && r.left < vw && r.right > 0;
    const txt = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').trim().slice(0,60);
    const item = {tag: el.tagName.toLowerCase(), text: txt, w: Math.round(r.width), h: Math.round(r.height),
      top: Math.round(r.top), left: Math.round(r.left), visible,
      inATF: r.top < vh && r.bottom > 0 && r.top >= -1,
      fs: parseFloat(cs.fontSize)};
    if (item.w < 24 || item.h < 24) out.targets.push(item);
  }
  const h1 = document.querySelector('h1');
  if (h1) { const r = h1.getBoundingClientRect();
    out.h1 = {text: h1.innerText.trim().slice(0,120), top: Math.round(r.top), bottom: Math.round(r.bottom),
      visibleATF: r.top >= 0 && r.top < vh, fs: getComputedStyle(h1).fontSize}; }
  // candidate CTAs: primary-looking links/buttons
  for (const el of els) {
    const r = el.getBoundingClientRect();
    if (r.width === 0) continue;
    const t = (el.innerText||'').trim();
    if (!t) continue;
    if (/hire|contact|cv|resume|download|get in touch|view|read more|projects|email/i.test(t)) {
      out.ctas.push({text: t.slice(0,50), top: Math.round(r.top), bottom: Math.round(r.bottom),
        visibleATF: r.top < vh && r.bottom > 0 && r.top >= 0, w: Math.round(r.width), h: Math.round(r.height)});
    }
  }
  // small text nodes in content
  for (const el of document.querySelectorAll('p,span,li,td,a,button,h1,h2,h3,h4')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.top > vh) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 12) out.smallText.push({tag: el.tagName.toLowerCase(), fs, text: (el.innerText||'').trim().slice(0,40)});
  }
  return out;
}
"""

route_handler = make_safe_playwright_route_handler()
with sync_playwright() as p, guarded_chromium(p.chromium, URL) as b:
    ctx = new_guarded_context(b, route_handler, viewport={"width": 375, "height": 812},
                              device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto(URL, wait_until="networkidle", timeout=20000)
    data = pg.evaluate(JS)
    pg.screenshot(path="screenshots/fau_ai_id_mobile_atf.png", clip={"x":0,"y":0,"width":375,"height":812})
    ctx2 = new_guarded_context(b, route_handler, viewport={"width": 1920, "height": 1080})
    pg2 = ctx2.new_page()
    pg2.goto(URL, wait_until="networkidle", timeout=20000)
    d = pg2.evaluate(JS)
    pg2.screenshot(path="screenshots/fau_ai_id_desktop_atf.png", clip={"x":0,"y":0,"width":1920,"height":1080})
    print(json.dumps({"mobile": data, "desktop": d}, indent=1))
