import os
from camoufox.sync_api import Camoufox

BASE = "http://127.0.0.1:8101"
OUTDIR = "/home/hatch/workspace/makefun-agent/household-build-v2/screenshots"
PROFILE = "/home/hatch/workspace/makefun-agent/camoufox-profile-household-v2"

SHOTS = [
    ("1-dashboard.jpg", "#/", 1280, 1040),
    ("2-transactions.jpg", "#/transactions", 1280, 1040),
    ("3-reports.jpg", "#/reports", 1280, 1040),
    ("4-dashboard-phone.jpg", "#/", 390, 844),
]

os.makedirs(OUTDIR, exist_ok=True)
os.makedirs(PROFILE, exist_ok=True)

errors = []
external = []

with Camoufox(
    persistent_context=True,
    user_data_dir=PROFILE,
    headless=True,
    canvas_noise=False,
    i_know_what_im_doing=True,
) as ctx:
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    page.on("console", lambda m: errors.append(f"CONSOLE {m.type}: {m.text[:300]}") if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: errors.append(f"PAGEERROR: {str(e)[:400]}"))
    def on_req(req):
        if not req.url.startswith("http://127.0.0.1:8101") and not req.url.startswith("data:"):
            external.append(req.url[:200])
    page.on("request", on_req)
    for name, path, w, h in SHOTS:
        page.set_viewport_size({"width": w, "height": h})
        page.goto(BASE + "/" + path, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(1500)
        view = page.evaluate("() => { const el = document.querySelector('#view'); return { html_len: el ? el.innerHTML.length : 0, text: el ? el.innerText.slice(0, 120) : 'NO VIEW' }; }")
        print("VIEW", name, view, flush=True)
        out = os.path.join(OUTDIR, name)
        page.screenshot(path=out, type="jpeg", quality=85)
        print("SHOT_SAVED", out, os.path.getsize(out), flush=True)
    # click-through: visit every section at desktop size and check it renders
    for path in ["#/budgets", "#/bills", "#/savings", "#/planner", "#/reports", "#/settings"]:
        page.set_viewport_size({"width": 1280, "height": 1040})
        page.goto(BASE + "/" + path, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(800)
        view = page.evaluate("() => { const el = document.querySelector('#view'); return el ? el.innerText.slice(0, 100) : 'NO VIEW'; }")
        print("SECTION", path, repr(view), flush=True)
    # phone planner + phone transactions
    for path in ["#/planner", "#/transactions"]:
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(BASE + "/" + path, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(800)
        view = page.evaluate("() => { const el = document.querySelector('#view'); return el ? el.innerText.slice(0, 100) : 'NO VIEW'; }")
        print("PHONE SECTION", path, repr(view), flush=True)
    # interaction test: quick-add a transaction on the dashboard, check totals move
    page.set_viewport_size({"width": 1280, "height": 1040})
    page.goto(BASE + "/#/", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(800)
    before = page.evaluate("() => document.querySelector('#view').innerText.match(/Spent\\n\\$[0-9,]+/)?.[0]")
    page.fill('input[name="merchant"]', 'Test Corner Shop')
    page.fill('input[name="amount"]', '10')
    page.click('#quick-add button[type="submit"]')
    page.wait_for_timeout(800)
    after = page.evaluate("() => document.querySelector('#view').innerText.match(/Spent\\n\\$[0-9,]+/)?.[0]")
    msg = page.evaluate("() => document.querySelector('#quick-add-msg')?.textContent")
    print("QUICKADD before:", before, "after:", after, "msg:", msg, flush=True)
    # interaction test: planner extra payment input
    page.goto(BASE + "/#/planner", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(800)
    extra_before = page.evaluate("() => document.querySelector('#extra-result')?.innerText.slice(0, 120)")
    page.fill('input[name="extra"]', '250')
    page.wait_for_timeout(500)
    extra_after = page.evaluate("() => document.querySelector('#extra-result')?.innerText.slice(0, 160)")
    print("PLANNER extra=100:", repr(extra_before), flush=True)
    print("PLANNER extra=250:", repr(extra_after), flush=True)
    # interaction test: theme toggle persists
    page.goto(BASE + "/#/settings", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(800)
    page.click('#theme-toggle')
    page.wait_for_timeout(500)
    theme = page.evaluate("() => document.body.dataset.theme")
    print("THEME after toggle:", theme, flush=True)
    page.click('#theme-toggle')
    page.wait_for_timeout(300)
print("ERRORS:", errors if errors else "none")
print("EXTERNAL REQUESTS:", external if external else "none")
print("DONE")
