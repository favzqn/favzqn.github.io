import json, sys
_S = "/Users/fauzanfathurrahman/.claude/plugins/cache/agricidaniel-claude-seo/claude-seo/2.7.1/scripts"
sys.path.insert(0, _S)
from browser_proxy import guarded_chromium
from url_safety import make_safe_playwright_route_handler, new_guarded_context
from playwright.sync_api import sync_playwright
JS = r"""() => ({body: getComputedStyle(document.body).backgroundColor,
  html: getComputedStyle(document.documentElement).backgroundColor,
  header: (()=>{const h=document.querySelector('header');return h?getComputedStyle(h).backgroundColor:null})(),
  nav: (()=>{const n=document.querySelector('nav');return n?getComputedStyle(n).backgroundColor:null})(),
  pill: (()=>{const p=document.querySelector('.status-pill');return p?{bg:getComputedStyle(p).backgroundColor,color:getComputedStyle(p).color}:null})()})"""
rh = make_safe_playwright_route_handler()
with sync_playwright() as p, guarded_chromium(p.chromium, "https://fau.ai.id/") as b:
    ctx = new_guarded_context(b, rh, viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.goto("https://fau.ai.id/", wait_until="networkidle", timeout=20000)
    print(json.dumps(pg.evaluate(JS), indent=1))
