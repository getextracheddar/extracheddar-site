#!/usr/bin/env python3
"""Extra Cheddar site builder. Plain Python 3, no installs.
Run:  python3 build.py      Output goes to public/ (deploy that folder).
Edit content in the CONTENT section below or in src/articles/*.md, then rebuild."""
import re, shutil, html, datetime, json
from answers import A as ANSWERS
from pathlib import Path

ROOT = Path(__file__).parent
SRC, OUT = ROOT / "src", ROOT / "public"
DOMAIN = "https://extracheddar.com"
EMAIL = "hello@extracheddar.com"
HANDLE = "@getextracheddar"
TODAY = datetime.date.today().isoformat()

# ---------------- CONTENT ----------------
PILLARS = {
 "earn": ("Earn", "Side hustles, gig math and the taxes that come with them.",
   ["ten-side-hustles","seasonal-jobs","gig-take-home","what-to-charge","mileage-log","side-hustle-tax-slice","first-return","temp-job-questions"]),
 "keep": ("Keep", "Budgets, subscriptions and the cost of moving out. Keep more of what you make.",
   ["uneven-income-budget","build-your-wheel","subscription-cleanout","move-in-costs","where-to-keep-cash"]),
 "grow": ("Grow", "Credit and retirement basics, minus the lecture.",
   ["credit-score-basics","roth-vs-saving"]),
 "save": ("Save", "Free money, discounts and what cashback is really worth.",
   ["free-money-list","cashback-reality-check"]),
}
TOOLS = {  # slug: (description)
 "ten-side-hustles":"Ten ways to start earning with no money up front, with the catch for each.",
 "seasonal-jobs":"What's hiring this month, and what the seasonal catch is.",
 "gig-take-home":"What a gig app pays after fuel, wear and tax. Often less than it looks.",
 "what-to-charge":"Turn the pay you want into a price you can quote.",
 "mileage-log":"Log business miles for the tax deduction.",
 "side-hustle-tax-slice":"How much of each payment to set aside for tax.",
 "first-return":"Do you have to file? Find out in about a minute.",
 "temp-job-questions":"Questions to ask before you say yes to a temp job.",
 "uneven-income-budget":"A budget that works when every month pays differently.",
 "build-your-wheel":"Plan your emergency fund, The Wheel, one wedge at a time.",
 "subscription-cleanout":"Find the subscriptions you forgot you pay for.",
 "move-in-costs":"What moving out really costs before the first night.",
 "where-to-keep-cash":"Savings, checking or something else? Where your cash earns the most.",
 "credit-score-basics":"What moves your score and what doesn't.",
 "roth-vs-saving":"Roth IRA or plain savings? A quick way to think it through.",
 "free-money-list":"Discounts, credits and freebies you may be missing.",
 "cashback-reality-check":"Is that cashback app worth your time? Do the math.",
}
ABOUT = """<h1>About</h1>
<p class="lede">Money stuff, minus the snooze.</p>
<p>Extra Cheddar is for people in their first stretch of earning: a first real job, a first apartment, a first side hustle. If you're 18 or older and nobody ever walked you through this stuff, you're in the right place.</p>
<p>We explain how money works in plain words, with a joke when it helps and none when it doesn't. We don't tell you what to buy, and we don't promise you'll get rich. We show you the math, say the catch out loud and let you decide.</p>
<h2>What you'll find here</h2>
<ul>
<li><b>Earn:</b> side hustles, gig work, temp and seasonal jobs, and what they really pay after fees and taxes.</li>
<li><b>Keep:</b> budgets that survive an uneven month, an emergency fund, and the costs nobody warns you about.</li>
<li><b>Grow:</b> credit scores and first investing, explained without the jargon.</li>
<li><b>Save:</b> discounts, cashback and the subscriptions you forgot you pay for.</li>
</ul>
<p>Every page has a tool you can use: a calculator, a checklist or a quick game. Whatever you type into them stays on your device.</p>
<h2>How we talk about cheese</h2>
<p>The cheese is seasoning. Cheddar is money. The Rind is the fine print, and we read it so you don't have to guess. A Slice is a small step you can actually do. The Wheel is your emergency fund.</p>
<h2>Who's behind it</h2>
<p>I started Extra Cheddar because money advice for people in their first stretch of earning is either boring or aimed at someone with a bigger paycheck and a better pension. I'm not a financial advisor. I read the sources, run the math, say the catch out loud and link everything so you can check me. If I got something wrong, tell me.</p>
<p>Questions or corrections? Write to <a href="mailto:%(e)s">%(e)s</a>. If we got a number wrong, we want to know.</p>""" % {"e": EMAIL}
AFFILIATES_LIVE = False  # set True once any affiliate link is on the site
AFF = """<h2>Affiliate links</h2>
<p>Some links on Extra Cheddar are affiliate links. If you sign up or buy through one, we may earn a commission at no extra cost to you. We'll say so right where the link is, not only on this page. Affiliate links never change what we say about a product, and we'll tell you the downsides too.</p>
"""
DISCLOSURES = """<h1>Disclosures</h1>
<h2>Not financial, tax or legal advice</h2>
<p>Everything on Extra Cheddar is educational. We're not financial advisors, tax professionals or lawyers, and nothing here is advice for your specific situation. Rules, rates and limits change, and they differ by state. Before a big decision, check the source we link to or talk to a professional. Free help exists: the IRS runs free tax-prep sites (VITA) for people who qualify.</p>
%(aff)s<h2>Where our numbers come from</h2>
<p>We link to the source for every number, such as the IRS, the Department of Labor, the CFPB and the FTC. Each tool shows the date its numbers were last checked. Examples with made-up characters, like Alex, are labeled as made up. Where something is our own suggestion and not a sourced rule, we label it "Our suggestion."</p>
<h2>How this site is made</h2>
<p>Claude, an AI assistant made by Anthropic, helps research and write the tools, articles, quick answers and short videos on this site. The videos are text and simple animation, with no AI-generated people or voices. Every number links to its source so you can check it yourself, and we say when something is our own suggestion and not a sourced rule. If we get something wrong, tell us at hello@extracheddar.com and we'll fix it.</p>
<h2>Your data</h2>
<p>The tools run in your browser and keep what you enter on your own device. We don't ask you for an account, and we don't collect your numbers.</p>
<p>The question box on the home page searches in your browser, and what you type stays on your device until you press "Send question." Then we receive the question, and your email only if you add one, as a plain email. We read it to answer you and to decide what to write next. We don't sell it or share it. If you'd like us to delete yours, email hello@extracheddar.com and say so.</p>
<!-- TODO: if you add a newsletter, analytics or cookies, describe them here in plain words. -->
<h2>Who it's for</h2>
<p>Extra Cheddar is for adults, 18 and older.</p>
<h2>Contact</h2>
<p>Corrections, questions or press: <a href="mailto:%(e)s">%(e)s</a>.</p>""" % {"e": EMAIL, "aff": AFF if AFFILIATES_LIVE else ""}


DECK_FIX = """<style>.deck{align-items:flex-start}</style>
<script>(function(){var d=document.querySelector('.deck');if(!d)return;var cs=d.querySelectorAll('.card');if(!cs.length)return;
function fit(){var g=parseFloat(getComputedStyle(d).columnGap)||12;var i=Math.round(d.scrollLeft/(d.clientWidth+g));i=Math.min(Math.max(i,0),cs.length-1);d.style.height=(cs[i].offsetHeight+6)+'px';}
d.addEventListener('scroll',fit,{passive:true});window.addEventListener('resize',fit);window.addEventListener('load',fit);
if(window.ResizeObserver){var ro=new ResizeObserver(fit);cs.forEach(function(c){ro.observe(c)});}fit();})();</script>"""

# ---------------- HELPERS ----------------
warnings = []
def esc(s): return html.escape(s, quote=True)

def inline(t):
    t = esc(t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: '<a href="%s">%s</a>' % (m.group(2), m.group(1)), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(.+?)\*(?![\w*])", r"<i>\1</i>", t)
    return t

def md(text):
    out, para, lst, rows = [], [], None, []
    def tbl():
        nonlocal rows
        if not rows: return
        cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|[\s|:-]+\|$", r)]
        h = "<thead><tr>%s</tr></thead>" % "".join("<th>%s</th>" % inline(c) for c in cells[0])
        b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in cells[1:])
        out.append('<div class="tbl"><table>%s<tbody>%s</tbody></table></div>' % (h, b)); rows = []
    def flush():
        nonlocal para
        if para: out.append("<p>%s</p>" % inline(" ".join(para))); para = []
    def endlist():
        nonlocal lst
        if lst: out.append("</%s>" % lst); lst = None
    for line in text.split("\n"):
        s = line.rstrip()
        if rows and not s.startswith("|"): tbl()
        if not s.strip(): flush(); endlist(); continue
        m = re.match(r"(#{2,3}) (.+)", s)
        if m: flush(); endlist(); n = len(m.group(1)); out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n)); continue
        m = re.match(r"(?:- (\[[ x]\] )?|\d+\. )(.+)", s)
        if m:
            flush(); kind = "ol" if re.match(r"\d+\.", s) else "ul"
            if lst != kind: endlist(); out.append("<%s>" % kind); lst = kind
            box = m.group(1)
            if box: out.append('<li class="task">%s %s</li>' % ("☑" if "x" in box else "☐", inline(m.group(2))))
            else: out.append("<li>%s</li>" % inline(m.group(2)))
            continue
        if s.startswith("|"):
            flush(); endlist(); rows.append(s); continue
        endlist(); para.append(s)
    flush(); endlist(); tbl()
    return "\n".join(out)

def nav(path_prefix="/"):
    return ('<header class="top"><div class="wrap wide"><a class="logo" href="/"><svg class="wheel" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28" fill="#FFB400" stroke="currentColor" stroke-width="4"/><circle cx="32" cy="32" r="21" fill="none" stroke="#E39A00" stroke-width="2.5"/><circle cx="23" cy="25" r="5" fill="currentColor"/><circle cx="41" cy="37" r="6" fill="currentColor"/><circle cx="27" cy="44" r="3" fill="currentColor"/><circle cx="43" cy="22" r="2.5" fill="currentColor"/></svg>Extra Cheddar</a><nav>'
            '<a href="/earn/">Earn</a><a href="/keep/">Keep</a><a href="/grow/">Grow</a><a href="/save/">Save</a>'
            '<a href="/answers/">Answers</a><a href="/tools/">Tools</a><a href="/articles/">Articles</a></nav></div></header>')

FOOT = ('<footer><div class="wrap wide"><p>Extra Cheddar is educational, not tax, legal or financial advice. For ages 18+.</p>'
        '<p><a href="/about/">About</a> · <a href="/disclosures/">Disclosures</a> · <a href="mailto:%s">%s</a> · %s</p></div></footer>' % (EMAIL, EMAIL, HANDLE))

HEAD_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=DM+Sans:wght@400;500;700&display=swap">')

def page(path, title, desc, body, wide=False, jsonld="", noindex=False, bare=False):
    full_title = title if title == "Extra Cheddar" else title + " | Extra Cheddar"
    canon = DOMAIN + path
    h = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
         '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
         '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:type" content="website">'
         '%s<link rel="stylesheet" href="/site.css">%s</head><body>%s<main%s>%s</main>%s</body></html>') % (
         esc(full_title), esc(desc), canon, esc(full_title), esc(desc), canon, HEAD_FONTS, "<meta name=robots content=noindex>" if noindex else "", nav(), "" if bare else ' class="wrap%s"' % (" wide" if wide else ""), body, FOOT)
    write(path, h)

SITEMAP = []
def write(path, content, sitemap=True):
    p = OUT / path.lstrip("/")
    if path.endswith("/"): p = p / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    if sitemap and p.name == "index.html": SITEMAP.append(path)

def tool_title(slug):
    t = re.search(r"<title>([^<]*)</title>", (SRC/"tools"/(slug+".html")).read_text(encoding="utf-8"))
    return html.unescape(t.group(1)).strip()

def tiles(slugs):
    return '<div class="grid">' + "".join('<a class="tile" href="/tools/%s/"><b>%s</b><span>%s</span></a>' % (s, esc(tool_title(s)), esc(TOOLS[s])) for s in slugs) + "</div>"

# ---------------- BUILD ----------------
def build():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copy(ROOT/"site.css", OUT/"site.css")
    write("/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="28" fill="#FFB400" stroke="#1C1B33" stroke-width="4"/><circle cx="32" cy="32" r="21" fill="none" stroke="#E39A00" stroke-width="2.5"/><circle cx="23" cy="25" r="5" fill="#1C1B33"/><circle cx="41" cy="37" r="6" fill="#1C1B33"/><circle cx="27" cy="44" r="3" fill="#1C1B33"/><circle cx="43" cy="22" r="2.5" fill="#1C1B33"/></svg>', False)

    pillar_of = {s: k for k, v in PILLARS.items() for s in v[2]}
    # tools
    for slug in TOOLS:
        raw = (SRC/"tools"/(slug+".html")).read_text(encoding="utf-8")
        head, _, rest = raw.partition('<div class="shell">')
        if not rest: warnings.append("No shell marker in " + slug); continue
        title = tool_title(slug)
        pk = pillar_of[slug]; pname = PILLARS[pk][0]
        head = head.replace("<title>%s</title>" % html.escape(title, quote=False), "<title>%s | Extra Cheddar</title>" % esc(title), 1)
        head = head.replace("<title>%s</title>" % title, "<title>%s | Extra Cheddar</title>" % esc(title), 1)
        meta = ('<meta name="description" content="%s"><link rel="canonical" href="%s/tools/%s/"><link rel="icon" href="/favicon.svg" type="image/svg+xml">' % (esc(TOOLS[slug]), DOMAIN, slug))
        pre = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
               '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}[hidden]{display:none!important}img{max-width:100%}</style>' + meta)
        bar = ('<div class="xc-bar"><a href="/">Extra Cheddar</a><a href="/%s/">%s</a><a href="/tools/">All tools</a></div>'
               '<style>.xc-bar{background:#fff;color:#1C1B33;border-bottom:1.5px solid #1C1B33;font:700 14px system-ui,sans-serif;padding:8px 16px;display:flex;gap:16px;flex-wrap:wrap}.xc-bar a{color:#1C1B33;text-decoration:none}.xc-bar a:hover{text-decoration:underline}</style>') % (pk, pname)
        write("/tools/%s/" % slug, pre + head + "</head><body>" + bar + '<div class="shell">' + rest.replace("</body>","").replace("</html>","") + DECK_FIX + FOOT.replace("<footer>", '<footer style="background:#fff;color:#5A5974;border-top:1.5px solid #1C1B33;margin-top:0;padding:16px;font:14px system-ui,sans-serif">', 1) + "</body></html>")
        if "</head>" in rest or "<body" in rest: warnings.append("Tool %s has stray html/body tags" % slug)

    # articles
    arts = []
    for f in sorted((SRC/"articles").glob("*.md")):
        txt = f.read_text(encoding="utf-8"); meta, _, body = txt.partition("\n\n")
        m = dict(l.split(": ", 1) for l in meta.split("\n") if ": " in l)
        m["slug"] = f.stem; arts.append((m, body))
    for m, body in arts:
        sl = m["slug"]; tl = m.get("tool")
        extra = ('<div class="note"><b>Try the tool:</b> <a href="/tools/%s/">%s</a></div>' % (tl, esc(tool_title(tl)))) if tl else ""
        d = m.get("date", TODAY)
        b = '<article><p class="tag">%s</p><h1>%s</h1><p class="meta">Updated %s · Educational, not advice</p>%s%s</article>' % (esc(m.get("pillar","")), esc(m["title"]), d, extra, md(body))
        ld = ""
        page("/articles/%s/" % sl, m["title"], m["description"], b)
    cards = '<div class="grid">' + "".join('<a class="tile" href="/articles/%s/"><span class="tag">%s</span><b>%s</b><span>%s</span></a>' % (m["slug"], esc(m.get("pillar","")), esc(m["title"]), esc(m["description"])) for m, _ in arts) + "</div>"
    page("/articles/", "Articles", "Short, honest money articles for first earners and side hustlers.", '<h1>Articles</h1><p class="lede">Short, honest and a little funny.</p>' + (cards if arts else "<p>Coming soon.</p>"))

    # pillars
    for k, (name, blurb, slugs) in PILLARS.items():
        rel = [(m, b) for m, b in arts if m.get("pillar","").lower().startswith(name.lower()) or (m.get("tool") in slugs)]
        a = ('<h2>Articles</h2><div class="grid">' + "".join('<a class="tile" href="/articles/%s/"><b>%s</b><span>%s</span></a>' % (m["slug"], esc(m["title"]), esc(m["description"])) for m, _ in rel) + "</div>") if rel else ""
        qa = [x for x in ANSWERS if x["pillar"] == k]
        qa_html = ('<h2>Quick answers</h2><ul class="fl alist">' + "".join('<li><a href="/answers/%s/">%s</a></li>' % (x["id"], esc(x["q"])) for x in qa) + '</ul><p><a class="more" href="/answers/">All quick answers &rarr;</a></p>') if qa else ""
        page("/%s/" % k, name, blurb, '<div class="hero"><h1>%s</h1><p class="lede">%s</p></div><h2>Tools</h2>%s%s%s' % (name, esc(blurb), tiles(slugs), qa_html, a), wide=True)

    # tools index
    sections = "".join('<h2>%s</h2>%s' % (v[0], tiles(v[2])) for v in PILLARS.values())
    page("/tools/", "Tools", "Seventeen free tools for side hustles, saving and first-earner money. They run in your browser.", '<div class="hero"><h1>Tools</h1><p class="lede">Seventeen free tools. They run in your browser and keep what you type on your device.</p></div>' + sections, wide=True)

    # quick answers
    ids = [a["id"] for a in ANSWERS]
    assert len(ids) == len(set(ids)), "duplicate answer id"
    def ask_us(q=""):
        return "mailto:%s?subject=%s" % (EMAIL, "A%20question%20for%20Extra%20Cheddar") + ("&body=" + q if q else "")
    for a in ANSWERS:
        rel = [b for b in ANSWERS if b["pillar"] == a["pillar"] and b["id"] != a["id"]][:4]
        relhtml = ('<h2>More %s answers</h2><ul class="fl">' % PILLARS[a["pillar"]][0] + "".join('<li><a href="/answers/%s/">%s</a></li>' % (b["id"], esc(b["q"])) for b in rel) + '</ul>') if rel else ""
        body = ('<article class="answer"><p class="tag">%s</p><h1>%s</h1><p class="meta">Quick answer · Educational, not advice</p>'
                '<p class="ans">%s</p><div class="rind"><b>The Rind (the catch):</b> %s</div>'
                '<p><a class="btn big" href="%s">%s &rarr;</a></p>%s'
                '<div class="note">Not what you meant? <a href="%s">Send us your question</a> and we will add it, or <a href="/answers/">browse all quick answers</a>.</div></article>') % (
                PILLARS[a["pillar"]][0], esc(a["q"]), esc(a["a"]), esc(a["catch"]), a["link"][0], esc(a["link"][1]), relhtml, ask_us())
        page("/answers/%s/" % a["id"], a["q"], a["a"][:155].rstrip(), body)
    groups = "".join('<h2>%s</h2><ul class="fl alist">%s</ul>' % (v[0], "".join('<li><a href="/answers/%s/">%s</a></li>' % (a["id"], esc(a["q"])) for a in ANSWERS if a["pillar"] == k)) for k, v in PILLARS.items())
    page("/answers/", "Quick Answers", "Short, honest answers to common money questions for first earners and side hustlers, with the catch said out loud.",
         '<div class="hero"><h1>Quick answers</h1><p class="lede">%d short answers to the questions people actually ask. Each one says the catch out loud. Educational, not advice.</p></div>%s'
         '<div class="note">Do not see yours? <a href="/#start">Type it on the home page</a> or <a href="%s">send it to us</a> and we will write the answer.</div>' % (len(ANSWERS), groups, ask_us()), wide=True)

    # home
    STICKER = ('<svg class="wedge" viewBox="0 0 220 180" role="img" aria-label="A wedge of cheddar"><path d="M12 150 L208 120 L208 150 Q208 164 194 166 L26 172 Q12 172 12 158Z" fill="#E59A00" stroke="#1C1B33" stroke-width="5" stroke-linejoin="round"/>'
               '<path d="M12 150 L208 120 L150 22 Q142 10 130 16Z" fill="#FFC21F" stroke="#1C1B33" stroke-width="5" stroke-linejoin="round"/>'
               '<circle cx="128" cy="78" r="11" fill="#1C1B33"/><circle cx="92" cy="112" r="15" fill="#1C1B33"/><circle cx="162" cy="108" r="8" fill="#1C1B33"/><circle cx="60" cy="136" r="7" fill="#E59A00" stroke="#1C1B33" stroke-width="4"/></svg>')
    # (question, url, tag, pillar, kind, keywords)
    ASKS = [
     ("Which side hustle fits me?","/tools/ten-side-hustles/","Earning","earn","tool","side hustle gig job lane pick match idea ideas extra money"),
     ("I have a car. What can I do with it?","/articles/8-more-side-hustles/","Earning","earn","article","car vehicle drive driving grocery instacart hauling moving"),
     ("I have no money. How do I start earning?","/articles/ten-side-hustles/","Earning","earn","article","broke start begin free no money zero cash startup"),
     ("What does delivery really pay?","/tools/gig-take-home/","Earning","earn","tool","doordash uber lyft instacart grubhub delivery rideshare gig app driver pay take-home gas"),
     ("How much should I charge?","/tools/what-to-charge/","Earning","earn","tool","price rate quote freelance hourly charge clients"),
     ("What is hiring this season?","/tools/seasonal-jobs/","Earning","earn","tool","seasonal holiday summer winter job hiring temp work"),
     ("What should I ask about a temp job?","/tools/temp-job-questions/","Earning","earn","tool","temp agency staffing interview questions offer contract"),
     ("Do I have to file taxes?","/tools/first-return/","Taxes","earn","tool","file filing taxes return required first income owe w-2 threshold"),
     ("How much of my hustle money goes to tax?","/tools/side-hustle-tax-slice/","Taxes","earn","tool","tax 1099 self-employment set aside percent slice quarterly owe"),
     ("Do I owe tax on my side hustle?","/articles/taxes-for-side-hustlers/","Taxes","earn","article","1099 self-employed taxes side hustle owe deduction write-off business income"),
     ("How do I file my first tax return?","/articles/first-tax-return/","Taxes","earn","article","first tax return file how w-2 refund form 1040 deadline"),
     ("Should I track my miles?","/tools/mileage-log/","Taxes","earn","tool","mileage miles driving deduction log irs odometer"),
     ("How do I budget when my pay changes?","/tools/uneven-income-budget/","Budgeting","keep","tool","budget irregular uneven variable income paycheck plan tips"),
     ("What is an emergency fund, and how do I start one?","/tools/build-your-wheel/","Saving","keep","tool","emergency fund wheel rainy day cushion safety net savings goal"),
     ("Which subscriptions should I cancel?","/tools/subscription-cleanout/","Budgeting","keep","tool","subscription subscriptions netflix spotify cancel recurring streaming membership"),
     ("What does moving out really cost?","/tools/move-in-costs/","Budgeting","keep","tool","move moving out apartment rent deposit first month cost lease roommate"),
     ("Where should my cash live?","/tools/where-to-keep-cash/","Saving","keep","tool","bank account savings checking high-yield hysa where keep cash interest"),
     ("How does a credit score work?","/tools/credit-score-basics/","Credit","grow","tool","credit score card debt fico history building loan"),
     ("Roth IRA, or just save?","/tools/roth-vs-saving/","Investing","grow","tool","roth ira retirement invest investing 401k save long-term"),
     ("Am I missing free money?","/tools/free-money-list/","Saving","save","tool","free money benefits discount student deals rebate refund unclaimed grants"),
     ("Is cashback worth it?","/tools/cashback-reality-check/","Saving","save","tool","cashback rewards points credit card cash back miles worth"),
    ]
    SHOWN = 9
    def ask_card(n, q, u, tg, pl, kind):
        return '<a class="ask c%d" data-p="%s" href="%s"><span class="tag">%s</span><b>%s</b><i>%s &rarr;</i></a>' % (n % 4, pl, u, tg, esc(q), "1-minute tool" if kind == "tool" else "Read the article")
    def ans_card(n, a):
        return '<a class="ask c%d" data-p="%s" data-a="1" href="/answers/%s/"><span class="tag">Quick answer</span><b>%s</b><i>Read the answer &rarr;</i></a>' % (n % 4, a["pillar"], a["id"], esc(a["q"]))
    askhtml = ('<div class="qfilter" role="group" aria-label="Filter questions"><button type="button" class="qf on" data-f="all" aria-pressed="true">All</button>'
               + "".join('<button type="button" class="qf" data-f="%s" aria-pressed="false">%s</button>' % (k, PILLARS[k][0]) for k in PILLARS) + '</div>'
               + '<div class="asks" id="asks">' + "".join(ask_card(n, q, u, tg, pl, kd) for n, (q, u, tg, pl, kd, kw) in enumerate(ASKS)) + "".join(ans_card(n, a) for n, a in enumerate(ANSWERS)) + '</div>'
               + '<p class="more-row"><button type="button" class="btn" id="showall" hidden>Show all %d questions</button></p>' % len(ASKS))
    finder = ('<div class="finder"><h3>Don\'t see yours? Type it.</h3><p class="fhint">Ask in your own words. We have %d quick answers, 17 tools and a growing pile of articles.</p><form id="finder" role="search"><label class="vh" for="fq">Your question</label>'
              '<div class="frow"><input id="fq" type="search" placeholder="e.g. should I pay off my card or save?" autocomplete="off" maxlength="120">'
              '<button class="btn big" type="submit">Find it</button></div></form><div id="fres" aria-live="polite"></div><p class="fask"><a href="/answers/">Browse all %d quick answers</a></p></div>') % (len(ANSWERS), len(ANSWERS))
    FINDER_TPL = r"""<script>(function(){var D=__D__,SHOWN=__SHOWN__,EMAIL="__EMAIL__";function $(s){return document.querySelector(s)}
var ALLTXT=($("#showall")||{}).textContent,asks=$("#asks"),cards=[].slice.call(asks.children),btn=$("#showall"),mode="all",expanded=false;
function paint(){var shown=0,total=0;cards.forEach(function(c,i){var isA=c.getAttribute("data-a")==="1",ok;
if(mode==="all"){ok=!isA&&(expanded||i<SHOWN)}else if(c.getAttribute("data-p")===mode){total++;ok=expanded||shown<12;if(ok)shown++}else ok=false;c.hidden=!ok});
var more=mode==="all"?!expanded:(total>12&&!expanded);btn.hidden=!more;if(more)btn.textContent=mode==="all"?ALLTXT:"Show all "+total}
btn.addEventListener("click",function(){expanded=true;paint()});
[].forEach.call(document.querySelectorAll(".qf"),function(b){b.addEventListener("click",function(){mode=b.getAttribute("data-f");expanded=false;
[].forEach.call(document.querySelectorAll(".qf"),function(x){var on=x===b;x.classList.toggle("on",on);x.setAttribute("aria-pressed",String(on))});paint()})});paint();
var STOP="the a an and or of to for in on is are do does did how what why when where which who should can could would my me i it this that with about from have has be get your you our we there any".split(" ");
function stem(w){if(/(x|s|ch|sh|z)es$/.test(w))return w.slice(0,-2);if(w.length>3&&/s$/.test(w)&&!/ss$/.test(w))return w.slice(0,-1);return w}
function toks(t){return t.toLowerCase().replace(/[^a-z0-9 -]/g," ").split(/\s+/).filter(function(w){return w.length>2&&STOP.indexOf(w)<0}).map(stem)}
function hit(a,b){return a===b||(a.length>3&&b.length>3&&a.slice(0,4)===b.slice(0,4))}
function has(list,w){return list.some(function(x){return hit(w,x)})}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt)e.textContent=txt;return e}
function link(href,txt){var a=el("a","",txt);a.href=href;return a}
function askUs(q){return "mailto:"+EMAIL+"?subject="+encodeURIComponent("A question for Extra Cheddar")+"&body="+encodeURIComponent(q)}
$("#finder").addEventListener("submit",function(e){e.preventDefault();var q=$("#fq").value.trim(),out=$("#fres");out.textContent="";if(!q)return;
var qt=toks(q),seen={};qt=qt.filter(function(w){return seen[w]?false:(seen[w]=1)});
var GEN=["tax","money","pay","income","work","need","make","much","cost","free","help","start","best","good","new"];
function wt(w){return GEN.indexOf(w)>=0?0.5:1}
var tot=0;qt.forEach(function(w){tot+=wt(w)});
var sc=D.map(function(d){var qs=toks(d[0]),ks=toks(d[3]),s=0,m=0,ng=0;qt.forEach(function(w){var a=has(qs,w),b=!a&&has(ks,w);if(a||b){s+=(a?2:1)*wt(w);m+=wt(w);if(wt(w)===1)ng++}});return {d:d,s:s,cov:tot?m/tot:0,ng:ng}})
.filter(function(x){return x.ng>=1&&x.cov>=0.5}).sort(function(a,b){return b.s-a.s||(b.d[4]?1:0)-(a.d[4]?1:0)}).slice(0,3);
var strong=sc.length&&sc[0].cov>=0.6&&sc[0].d[4]&&(sc[0].ng>=2||qt.length<=2||sc[0].cov>=0.9);
if(!strong&&sc.length){sc=sc.map(function(x){x.d=x.d.slice(0,4).concat(["",""]);return x})}
if(sc.length){var top=sc[0].d;
if(top[4]){var box=el("div","fans");box.appendChild(el("p","fh","Here is our answer:"));var h=el("h4");h.appendChild(link(top[1],top[0]));box.appendChild(h);
box.appendChild(el("p","fa",top[4]));var r=el("p","fr");r.appendChild(el("b","","The Rind: "));r.appendChild(document.createTextNode(top[5]));box.appendChild(r);
box.appendChild(link(top[1],"Read the full answer \u2192"));out.appendChild(box);sc=sc.slice(1)}
if(sc.length){out.appendChild(el("p","fh",top[4]?"Also try:":"Try one of these:"));var ul=el("ul","fl");sc.forEach(function(x){var li=el("li");li.appendChild(link(x.d[1],x.d[0]));ul.appendChild(li)});out.appendChild(ul)}
}else{out.appendChild(el("p","fh","We do not have that one yet. Here is where to look, and you can ask us."));var ul2=el("ul","fl");
[["Browse all quick answers","/answers/"],["Browse all 17 tools","/tools/"],["Read the articles","/articles/"]].forEach(function(x){var li=el("li");li.appendChild(link(x[1],x[0]));ul2.appendChild(li)});out.appendChild(ul2)}
var matched=!!out.querySelector(".fans")||sc.length>0;
var box2=el("div","fsend");box2.appendChild(el("p","fh",matched?"Not what you meant? Send us your question and we will answer it.":"Want us to answer this one? Send it to us."));
var row=el("div","frow");
var em=el("input");em.type="email";em.placeholder="Your email (optional, only if you want a reply)";em.maxLength=120;em.autocomplete="email";em.setAttribute("aria-label","Your email, optional");
var hp=el("input","vh");hp.type="text";hp.name="website";hp.tabIndex=-1;hp.autocomplete="off";hp.setAttribute("aria-hidden","true");
var sendBtn=el("button","btn","Send question");sendBtn.type="button";
row.appendChild(em);row.appendChild(hp);row.appendChild(sendBtn);box2.appendChild(row);
var st=el("p","fstatus");st.setAttribute("role","status");box2.appendChild(st);
sendBtn.addEventListener("click",function(){sendBtn.disabled=true;st.textContent="Sending...";
fetch("/api/ask",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({q:q,email:em.value.trim(),website:hp.value})})
.then(function(r){if(!r.ok)throw new Error("bad");return r.json()})
.then(function(){st.textContent="Got it. Thank you! We read every question and add answers to the site.";sendBtn.hidden=true;em.hidden=true})
.catch(function(){sendBtn.disabled=false;st.textContent="That did not go through. ";st.appendChild(link(askUs(q),"Email it to us instead"));st.appendChild(document.createTextNode("."))})});
out.appendChild(box2)})})()</script>"""
    FINDER_JS = (FINDER_TPL.replace("__D__", json.dumps([[q, u, tg, kw, "", ""] for (q, u, tg, pl, kd, kw) in ASKS] + [[a["q"], "/answers/%s/" % a["id"], "Quick answer", a["q"] + " " + a["kw"], a["a"], a["catch"]] for a in ANSWERS]).replace("</", "<\\/"))
                 .replace("__SHOWN__", str(SHOWN)).replace("__EMAIL__", EMAIL))
    pcls = {"earn":"p-earn","keep":"p-keep","grow":"p-grow","save":"p-save"}
    pil = '<div class="pills">' + "".join('<a class="pill %s" href="/%s/"><b>%s</b><span>%s</span><i>&rarr;</i></a>' % (pcls[k], k, v[0], esc(v[1])) for k, v in PILLARS.items()) + '</div>'
    latest = sorted(arts, key=lambda a: a[0].get("date",""), reverse=True)[:3]
    arthtml = '<div class="grid">' + "".join('<a class="tile" href="/articles/%s/"><span class="tag">%s</span><b>%s</b><span>%s</span></a>' % (m["slug"], esc(m.get("pillar","")), esc(m["title"]), esc(m["description"])) for m, _ in latest) + '</div>'
    home = ('<section class="h-hero"><div class="wrap wide h-hero-in"><div><p class="chip">For your first real paycheck and your side hustle</p>'
            '<h1>Money stuff, <span class="hl">minus the snooze.</span></h1>'
            '<p class="h-sub">Free tools and short, honest articles on side hustles, saving and your first taxes. We say the catch out loud, and we make it fun.</p>'
            '<p class="h-btns"><a class="btn big" href="#start">What do you want to know?</a><a class="btn big ghost" href="/tools/">Browse all 17 tools</a></p></div>' + STICKER + '</div></section>'
            '<section class="wrap wide sec" id="start"><h2 class="big">Start with your question</h2><p class="lede">Pick the one that sounds like you. Each takes about a minute and keeps what you type on your device.</p>' + askhtml + finder + '</section>'
            '<section class="alex"><div class="wrap wide alex-in"><p class="chip dark">Meet Alex (made up)</p><h2>Alex cleared $5,000 delivering on weekends.</h2>'
            '<p class="alex-p">The tax bill lands somewhere between <b>$1,260 and $1,730</b>. Nobody withholds anything on 1099 money, so Alex has to set it aside. Here is where the cheddar goes.</p>'
            '<p><a class="btn big" href="/articles/taxes-for-side-hustlers/">Read Alex\'s story</a></p></div></section>'
            '<section class="wrap wide sec"><h2 class="big">Four ways in</h2>' + pil + '</section>'
            '<section class="wrap wide sec"><h2 class="big">Fresh from the kitchen</h2>' + arthtml + '<p><a class="more" href="/articles/">All articles &rarr;</a></p></section>'
            '<section class="rindband"><div class="wrap wide"><h2>The Rind</h2><p>The fine print. The catch. The part everybody hides at the bottom. <b>We put it up top.</b> Every tool and article says where the catch is, and says when something is only our suggestion.</p></div></section>'
            '<section class="wrap wide sec"><h2 class="big">Follow along</h2><p>Short videos and posts at <b>%s</b>.</p>'
            '<!-- NEWSLETTER: paste the newsletter signup embed here once the tool is chosen --></section>') % HANDLE
    home += FINDER_JS
    page("/", "Extra Cheddar", "Money stuff, minus the snooze. Free tools and short articles on side hustles, saving and first-earner money for adults 18+.", home, bare=True)
    page("/about/", "About", "What Extra Cheddar is and who it's for.", ABOUT)
    page("/disclosures/", "Disclosures", "Educational-only notice, where our numbers come from and how we handle your data.", DISCLOSURES)
    for blk, nm in ((ABOUT,"About"),(DISCLOSURES,"Disclosures")):
        for t in re.findall(r"<!-- TODO: ([^>]*?) -->", blk): warnings.append("%s page: %s" % (nm, t))
    write("/404.html", '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Not found | Extra Cheddar</title>%s<link rel="stylesheet" href="/site.css"></head><body>%s<main class="wrap"><h1>That page got eaten.</h1><p class="lede">Try the <a href="/tools/">tools</a> or go <a href="/">home</a>.</p></main>%s</body></html>' % (HEAD_FONTS, nav(), FOOT), False)
    write("/robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % DOMAIN, False)
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (DOMAIN, p, TODAY) for p in SITEMAP) + "</urlset>\n", False)
    # placeholder scan
    for p in OUT.rglob("*.html"):
        if "claude.ai/artifact" in p.read_text(encoding="utf-8"): warnings.append("claude.ai link in " + str(p.relative_to(OUT)))
    print("Built %d pages into %s" % (len(SITEMAP), OUT))
    for w in warnings: print("WARNING:", w)

if __name__ == "__main__": build()
