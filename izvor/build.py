#!/usr/bin/env python3
"""Builds the static pages for studio23k.eu (English, EU market). Run: python3 izvor/build.py .

Studio23k is the EU / international studio, in English. Croatian small businesses and larger
Croatian projects are on tmbingo.com (TMBingo by Studio23k, /projekti-po-mjeri/).
Old Croatian URLs are redirected in _redirects.
"""
import json, os, re, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
ADRESA = "Jakova Gotovca 18"
MAIL = "tonci@studio23k.eu"
W3F_KEY = "4082dd29-6008-4e96-a629-a279cee98721"  # Web3Forms (public key, sends enquiries to tonci@studio23k.eu)
TEL = "+385 92 405 0600"
TMB = "https://tmbingo.com"
SITE = "https://www.studio23k.eu"
UPIT = f"mailto:{MAIL}?subject=Project%20enquiry"

# Playful text emoticons across the site
EMO = {"web-platforms": ":)", "web-stores": ":D", "eu-ready-stores": "EU", "web-apps": "B)", "brand-identity": "<3", "photo-video": ":O", "campaigns-print": "xD", "seo-ai-visibility": ";)", "maintenance": "^^"}
EMO_KARTICE = [":)", "xD", "^^", ";)", ":O", "B)"]
EMO_KORACI = [":)", ";)", ":P", ":D"]
# Service illustrations still use the original file names
IMG = {"web-platforms": "web-platforme", "web-stores": "web-trgovine", "eu-ready-stores": "web-trgovine", "web-apps": "web-aplikacije", "brand-identity": "brend-identitet",
       "photo-video": "foto-video", "campaigns-print": "kampanje-tisak", "seo-ai-visibility": "seo-ai-vidljivost", "maintenance": "odrzavanje"}


def emo(t, cls=""):
    t = t.replace("<", "&lt;")
    return f'<span class="emo{(" " + cls) if cls else ""}" aria-hidden="true">{t}</span>'


NAV = [("/services/", "Services"), ("/work/", "Work"), ("/#studio", "Studio"), ("/services/eu-ready-stores/", "EU stores")]

SCHEMA_ORG = {
    "@context": "https://schema.org", "@type": "ProfessionalService", "@id": f"{SITE}/#studio",
    "name": "Studio23k", "slogan": "We sell ideas. Services are just tools.",
    "description": "Creative and digital studio in Croatia (EU) for larger projects across Europe: custom web platforms, web stores on Shopify and Medusa.js, web apps, brand identity, photo and video, and EU-ready stores for brands from outside the EU.",
    "url": f"{SITE}/", "logo": f"{SITE}/assets/apple-touch-icon.png", "image": f"{SITE}/assets/og-image.jpg",
    "email": MAIL, "telephone": TEL, "taxID": "13393375189", "inLanguage": "en",
    "address": {"@type": "PostalAddress", "streetAddress": ADRESA, "postalCode": "23000", "addressLocality": "Zadar", "addressCountry": "HR"},
    "areaServed": [{"@type": "Place", "name": "European Union"}, {"@type": "Place", "name": "Worldwide"}],
    "founder": {"@type": "Person", "name": "Tonći Morić", "jobTitle": "Designer and developer"},
    "subOrganization": {"@type": "ProfessionalService", "@id": "https://tmbingo.com/#posao", "name": "TMBingo", "url": "https://tmbingo.com/"},
    "knowsAbout": ["web design", "web development", "Shopify", "Medusa.js", "e-commerce", "EU e-commerce compliance", "GPSR", "web applications", "brand identity", "SEO", "website maintenance"],
}


def head(title, desc, path, extra=None, noindex=False):
    url = SITE + path
    sc = [SCHEMA_ORG] + (extra or [])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">{'\n<meta name="robots" content="noindex">' if noindex else ""}
<meta name="theme-color" content="#f4efe4">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:site_name" content="Studio23k">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<link rel="stylesheet" href="/assets/studio.css?v=13">
<script>(function(){{var d=document.documentElement;try{{var s=localStorage.getItem('s23k-tema');if(s)d.dataset.theme=s;if(sessionStorage.getItem('s23k-pre'))d.classList.add('no-pre');sessionStorage.setItem('s23k-pre','1')}}catch(e){{}}}})();</script>
<script type="application/ld+json">
{json.dumps(sc if len(sc) > 1 else sc[0], ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<div class="pre" id="pre" aria-hidden="true"><i></i><b><span class="lg"></span></b><i></i></div>
<div class="cur" aria-hidden="true"></div>
"""


def nav(cur):
    lis = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a></li>' for h, t in NAV)
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<header class="nav">
  <a class="logo" href="/" aria-label="Studio23k, home"><span class="lg"></span></a>
  <nav aria-label="Main navigation"><ul>{lis}</ul></nav>
  <div class="end">
    <button class="theme" type="button" id="theme" aria-label="Light or dark theme" title="Light / dark theme"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg></button>
    <a class="pill" href="/enquiry/">Describe your project <span class="ar">→</span></a>
    <button class="burger open-menu" type="button" aria-label="Open menu"><span><i></i><i></i></span></button>
  </div>
</header>
<div class="menu" id="menu" aria-hidden="true">
  <div class="row"><a class="logo" href="/" aria-label="Studio23k, home"><span class="lg"></span></a><button class="close" type="button" id="closeMenu">Close</button></div>
  <nav class="links" aria-label="Menu">{links}<a href="/enquiry/">Enquiry</a></nav>
  <div class="row tag"><span>{MAIL}</span><span class="dim">Zadar, Croatia, EU</span></div>
</div>
"""


def round_sticker(text, big, cls, rot=-12):
    return f'<div class="stk round {cls}" style="rotate:{rot}deg" aria-hidden="true"><svg viewBox="0 0 128 128"><defs><path id="c{cls}" d="M64,64 m-48,0 a48,48 0 1,1 96,0 a48,48 0 1,1 -96,0"/></defs><text><textPath href="#c{cls}" textLength="301" lengthAdjust="spacing">{text}</textPath></text></svg><b>{big}</b></div>'


def marquee(words, cls="", href=None, n=6):
    one = "".join(f"<span>{w}<i>✦</i></span>" for w in words)
    inner = f'<div class="tr">{one * n}</div>'
    if href:
        return f'<a class="mq {cls}" href="{href}" aria-label="{words[0]}" data-cur="Click">{inner}</a>'
    return f'<div class="mq {cls}" aria-hidden="true">{inner}</div>'


def footer(cta=True):
    return (f"""<section class="cta" id="contact">
  {round_sticker("no meetings · no meetings · ", "✍", "s9", 10)}
  <h2 class="rv">Got an idea?<br>Write <span class="o">it down ;)</span></h2>
  <p class="lead rv">No coffee, calls or meetings. Describe your project in your own words and get a written quote by email. Time zones don't matter.</p>
  <div class="row rv">
    <a class="mail" href="{UPIT}" data-cur="Write">{MAIL}</a>
    <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="pill o" href="/enquiry/">Describe your project <span class="ar">→</span></a></div>
  </div>
</section>
""" if cta else "") + f"""<footer class="ft">
  <div><span class="tag">Studio</span><p>Studio23k (sole proprietorship)<br>Owner: Tonći Morić<br>{ADRESA}<br>23000 Zadar, Croatia (EU)</p></div>
  <div><span class="tag">Contact</span><p><a href="mailto:{MAIL}">{MAIL}</a><br><a href="/enquiry/">Enquiry form</a></p></div>
  <div><span class="tag">Pages</span><ul><li><a href="/services/">Services</a></li><li><a href="/services/eu-ready-stores/">EU-ready stores</a></li><li><a href="/work/">Work</a></li><li><a href="/#studio">Studio</a></li></ul></div>
  <div><span class="tag">In Croatia?</span><p lang="hr">Male firme i projekti po mjeri na hrvatskom.<br><a class="g" href="{TMB}/" target="_blank" rel="noopener">tmbingo.com ↗</a></p></div>
  <p class="big" aria-hidden="true"><span class="lg"></span></p>
  <div class="bottom"><span>© 2026 Studio23k · Croatian tax ID (OIB) 13393375189 · not registered for VAT</span><span>Boring but important :| <a href="{TMB}/privatnost.html" lang="hr">Privacy (HR)</a></span></div>
</footer>

<div class="chat" id="chat">
  <div class="win" role="dialog" aria-label="Message from Studio23k">
    <div class="top"><i></i><b>Studio23k</b><span class="dim">· Zadar, EU</span></div>
    <div class="msgs"><p class="msg">Hi! :)</p><p class="msg">Got a project in mind or need your store ready for EU customers? Write to us, we reply in writing.</p></div>
    <div class="opts"><a href="/enquiry/">I'll describe my project</a><a class="g" href="/services/eu-ready-stores/">My store sells into the EU</a><a href="{UPIT}">I'll send an email</a></div>
  </div>
  <button class="btn" type="button" aria-label="Open messages" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg></button>
</div>

<script src="/assets/js/lenis.min.js"></script>
<script src="/assets/js/studio.js?v=7" defer></script>
</body>
</html>
"""


RADOVI = [
    ("antuntun", "Antuntun", "https://antuntun-zadar.com/", ["Identity", "Web"]),
    ("frida", "Frida", "https://frida-zadar.hr/", ["Web", "Property management"]),
    ("focx", "Focx", "https://focx.store/", ["Web store"]),
    ("dalmatica", "Dalmatica Mobility", "https://dalmaticamobility.com/", ["Web", "Relocation"]),
    ("goveer", "Goveer", "https://goveer.com/", ["Web store"]),
    ("ldesign", "L-Design", "https://l-design.hr/en/", ["Web", "Yachting"]),
    ("protex", "Protex", "https://protexzadar.hr/", ["Web", "Security"]),
    ("dizajnpro", "DizajnPro", "https://dizajnpro.net/", ["Web store"]),
]
KLIJENTI = ["Frida", "Antuntun", "Riva Rafting Centar", "Zrmanja Adventures", "Mićanovi Dvori", "DizajnPro", "LanaMar", "ZadarSub", "Goveer", "Focx", "Skroće", "Malta", "Lastavica", "Protex", "SolHome", "L-Design", "Dalmatica Mobility", "Calimero Sport", "Rildo", "Marco Polo's", "Manhatta", "Zadar Region Guide", "Mile"]
KAT = {"Web": "web", "Web store": "trgovina", "Identity": "identitet"}


def work_item(r):
    f, n, u, tags = r
    chips = "".join(f"<span>{t}</span>" for t in tags)
    cats = " ".join(sorted({KAT[t] for t in tags if t in KAT}))
    return f'<li class="rv" data-cat="{cats}"><a href="{u}" target="_blank" rel="noopener" data-cur="View"><span class="thumb"><img src="/assets/radovi/{f}.jpg" alt="{n} website on a laptop and phone" width="1200" height="900" loading="lazy"><span class="go">↗</span></span><span class="cap"><h3>{n}</h3><span class="chips">{chips}</span></span></a></li>'


RAD = {r[0]: r for r in RADOVI}

USLUGE = [
    ("web-platforms", "Custom web platforms", "Multilingual websites, bookings, sign-ups and integrations with the tools you already use."),
    ("web-stores", "Web stores: Shopify and Medusa.js", "Shopify when it fits, a custom Medusa.js store when it doesn't. Catalogue, checkout, shipping and integrations."),
    ("eu-ready-stores", "EU-ready stores for non-EU brands", "For brands from China, Asia and beyond: EU legal pages, GPSR, euro prices with VAT and human translation."),
    ("web-apps", "Web apps and systems", "CRMs, client portals, ordering systems and automation of work that is still done by hand."),
    ("brand-identity", "Brand identity", "Name, mark, colours and typography. One system for web, print and social."),
    ("photo-video", "Photo and video", "Products, spaces and events, shot for web, campaigns and social media."),
    ("campaigns-print", "Campaigns and print", "Billboards, catalogues, menus and ads, ready for print and publishing."),
    ("seo-ai-visibility", "SEO and AI visibility", "So Google, maps and AI assistants find you when someone asks for what you do."),
    ("maintenance", "Maintenance and support", "Hosting, security and updates, with one person who knows your project."),
]

KARTICE = [
    ("20+", "years", "Of design and code. We built our first website when the internet still squeaked through a modem."),
    ("100+", "projects", "From local businesses to web stores and tourism brands."),
    ("1", "person", "From the first message to launch you write to the same person. No handing over."),
    ("0", "templates", "Everything is designed from scratch, in Figma first. Code starts only when you say it's right."),
    ("7 Bf", "bora wind", "We work even when the Adriatic wind blows. A deadline is a deadline, even holding the laptop with both hands."),
    ("0", "meetings", "Enquiry, quote, design and changes all happen in writing. You do your job, we do ours, and everything stays on record."),
]

FAQ = [
    ("Where are you based, and do you work outside Croatia?", "We are in Zadar, Croatia, inside the EU, and work with clients across Europe and beyond. Everything happens online and in writing, so distance and time zones don't matter."),
    ("How much does a project cost?", "It depends on scope. When you describe your project in the <a href=\"/enquiry/\">form</a> or by email, you get a written quote with the price, timeline and a list of what is included. EU-ready store services have <a href=\"/services/eu-ready-stores/#pricing\">public base prices</a>."),
    ("Which e-commerce platforms do you use?", "Shopify when its standard features fit, and Medusa.js for custom stores that need their own checkout, integrations or multi-market setup. You get our recommendation and the reasoning in the quote."),
    ("How long does it take?", "We put the timeline in the quote, based on scope. You see the design in Figma first, and development starts only after you approve it."),
    ("Do we need to meet or have calls?", "No. Enquiry, quote, design and feedback all happen in writing: the form, email and comments directly in Figma. Nobody loses time scheduling, and every decision stays on record."),
    ("Who works on the project?", "Every project is led by Tonći Morić, a designer and developer with 20 years of experience. For larger projects we bring in collaborators for photography, video and content."),
]


def faq_html(items):
    return "\n    ".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items, 1)]}


# Client reviews: real quotes, translated from Croatian. (quote, name, company, link or "")
_SNAAP = ("The strong platform architecture and clear concept Studio23k set up were decisive in securing investment in our first round. Now we are ready to scale and take the market. They didn't just do the technical work, they were our true strategic partners.", "Tonći", "Snaap", "")
_FRIDA = ("Before working together, we thought social media was a side item with no real reach. Studio23k completely changed our perspective. They showed us how real digital presence is built and where our most valuable clients actually are.", "Šime", "Frida", "https://frida-zadar.hr/")
_INES = ("We always believed the quality of our service was enough. Studio23k taught us that top work deserves an equally strong visual experience. Now our concept and design clearly communicate our value before a client even walks through the door.", "Matea", "Hair salon Ines", "")
_FOCX = ("The redesign of our web shop didn't just bring a new look, it brought tangible results. Customers contact us to praise the seamless, intuitive shopping experience. Studio23k turned our website into our best salesperson.", "Serkan", "Focx", "https://focx.store/")
SVE_RECENZIJE = [_SNAAP, _FOCX, _INES, _FRIDA]
RECENZIJE = {"web-platforms": [_SNAAP], "web-stores": [_FOCX], "web-apps": [_SNAAP], "brand-identity": [_INES], "seo-ai-visibility": [_FRIDA]}


def recenzije_html(slug, rs=None):
    rs = rs if rs is not None else (RECENZIJE.get(slug) or [])
    if not rs:
        return ""
    cards = "".join(f'<figure class="rev rv"><span class="q" aria-hidden="true">“</span>{emo(":)")}<blockquote><p>{q}</p></blockquote><figcaption><b>{n}</b>{(" · " + (f'<a href="{u}" target="_blank" rel="noopener">{f}</a>' if u else f)) if f else ""}</figcaption></figure>' for q, n, f, u in rs)
    return f"""<section class="revs">
  <div class="sec-h"><h2 class="rv">What clients<br>say<span class="o">.</span></h2><p class="rv">Translated from Croatian.</p></div>
  <div class="rg">{cards}</div>
</section>"""


PROCES = [
    ("You describe the project", "In the form or by email, write what you need, for whom and by when. If something is missing, we ask in writing."),
    ("You get a written quote", "Price, timeline and a list of what is included. In black and white, no surprises."),
    ("You comment in Figma", "Review designs when it suits you and leave comments right on them. No scheduling."),
    ("Build and handover", "We report progress in writing. When you approve everything, the project goes live, and we stay with it."),
]


def steps_html(h="How we work.<br>No meetings."):
    li = "".join(f'<li class="rv"><span class="tag">{i:02d}</span>{emo(EMO_KORACI[i - 1], "big")}<h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(PROCES, 1))
    return f"""<section class="steps" id="process">
  <div class="sec-h"><h2 class="rv">{h}</h2><p class="rv">Everything happens online and in writing. Less coffee and calls, more time for the project itself.</p></div>
  <ol>{li}</ol>
</section>"""


def index():
    svc = "\n      ".join(f'<li class="rv"><span class="tag">{i:02d}</span><h3><a href="/services/{slug}/" data-cur="More">{n}</a></h3><p>{d}</p><span class="ic" aria-hidden="true">{EMO[slug].replace("<", "&lt;")}</span></li>' for i, (slug, n, d) in enumerate(USLUGE, 1))
    cards = "\n      ".join(f'<article class="card"><div class="n tag"><span>{i:02d} / {len(KARTICE):02d}</span>{emo(EMO_KARTICE[i - 1])}</div><b>{big}<small>{small}</small></b><p>{p}</p></article>' for i, (big, small, p) in enumerate(KARTICE, 1))
    work = "\n      ".join(work_item(r) for r in RADOVI[:4])
    cloud = "".join(f"<span>{k}</span>" for k in KLIJENTI)
    return head("Studio23k · EU web studio: web stores, platforms, brand",
                "Studio23k is a creative and digital studio in Croatia (EU): custom web platforms, web stores on Shopify and Medusa.js, web apps, brand identity, and EU-ready stores for brands from outside the EU.",
                "/", [faq_schema(FAQ)]) + nav("/") + f"""
<main>
<section class="hero" id="top">
  <figure class="float f1" data-float="-0.12"><img src="/assets/radovi/antuntun.jpg" alt="" width="1200" height="900"></figure>
  <figure class="float f2" data-float="-0.22"><img src="/assets/radovi/focx.jpg" alt="" width="1200" height="900"></figure>
  <figure class="float f3" data-float="-0.06"><img src="/assets/radovi/frida.jpg" alt="" width="1200" height="900"></figure>
  {round_sticker("from the adriatic with love · ", "23k", "s1")}
  <div class="stk tape s2" aria-hidden="true">Figma before code :P</div>
  <p class="kick rv">A digital concept partner for <i>visionaries</i> across Europe :)</p>
  <h1><span class="l"><span>We sell <em>ideas</em><span class="o">.</span></span></span><span class="l"><span class="b2">Services are just tools.</span></span></h1>
  <div class="sub">
    <p>We give you strategy, experience and the courage to grow. Web, stores, brand, apps, photo and video are just the tools we use to turn your idea into something real.</p>
    <div class="acts"><a class="pill o" href="#work">See our work <span class="ar">↓</span></a><a class="pill line" href="/services/eu-ready-stores/">Selling into the EU?</a></div>
  </div>
</section>

{marquee(["Web platforms", "Shopify", "Medusa.js", "Web apps", "Brand identity", "EU-ready stores"], "o")}

<section class="stmt" id="studio">
  <span class="tag rv">( Studio )</span>
  <h2 class="rv">We bring strategy, design and code together in <span class="hl">one team</span>. We take projects seriously, and your time even more so.</h2>
  <div class="ps rv">
    <p>Studio23k is run by Tonći Morić, a designer and developer with twenty years of experience, based in Zadar, Croatia, inside the EU. For larger projects we bring in collaborators for photography, video and content, but you always write to the same person.</p>
    <p>You see and approve every design in Figma first. Only then do we write code, test on every device and prepare for Google and AI assistants. And we stay with the project after launch.</p>
  </div>
</section>

<section class="deck">
  <div class="hd"><h2 class="rv">A few things<br>about us</h2><p class="rv">Drag the cards. The numbers are real, so is the wind.</p></div>
  <div class="cards" data-cur="Drag">
      {cards}
  </div>
</section>

<section class="svc" id="services">
  <div class="sec-h"><h2 class="rv">What<br>we do<span class="o">.</span></h2><p class="rv">For companies, tourism, stores and brands across Europe that need a solution made to measure.</p></div>
  <ol class="svl">
      {svc}
  </ol>
  <div class="more"><a class="pill" href="/services/">All services <span class="ar">→</span></a></div>
</section>

{steps_html()}

<div class="reel rv"><figure><video data-lazyplay muted loop playsinline preload="none" poster="/assets/img/team-2.jpg"><source src="/assets/img/studio.mp4" type="video/mp4"></video><figcaption class="tag">Behind the scenes ✦ Zadar</figcaption></figure></div>

<section class="work" id="work">
  <div class="sec-h"><h2 class="rv">Selected<br>work<span class="o">.</span></h2><p class="rv">Each link opens the live site. Let them speak for themselves.</p></div>
  <ul class="grid2">
      {work}
  </ul>
  <div class="more"><a class="pill" href="/work/">All work <span class="ar">→</span></a></div>
</section>

{marquee(["We worked with", "We worked with"], "s rev", n=4)}
<section class="cl"><span class="tag" style="padding-top:60px">( Clients )</span><div class="cloud rv">{cloud}</div></section>

{recenzije_html("", SVE_RECENZIJE)}

<section class="faq" id="faq">
  <h2 class="rv">Questions<br>we often<br>hear</h2>
  <div class="rv">
    {faq_html(FAQ)}
  </div>
</section>
</main>

{marquee(["Describe your project", "No meetings"], "", href="/enquiry/")}
""" + footer()


def work_page():
    work = "\n      ".join(work_item(r) for r in RADOVI)
    cloud = "".join(f"<span>{k}</span>" for k in KLIJENTI)
    return head("Work · Studio23k, EU web studio",
                "Selected work by Studio23k: websites, web stores and visual identities for companies and tourism brands.",
                "/work/", [crumbs([("Studio23k", "/"), ("Work", "/work/")])]) + nav("/work/") + f"""
<main>
<section class="phead">
  {round_sticker("links open the live site · ", "↗", "s6", 8)}
  <h1>Work<span class="o">.</span></h1>
  <p>Websites, web stores and identities for companies, tourism and local brands.</p>
</section>
<section class="work" style="padding-top:20px">
  <div class="filt" role="group" aria-label="Filter work">
    <button type="button" data-f="" aria-pressed="true">All<span>{len(RADOVI)}</span></button>
    <button type="button" data-f="web" aria-pressed="false">Websites<span>{sum(1 for r in RADOVI if "Web" in r[3])}</span></button>
    <button type="button" data-f="trgovina" aria-pressed="false">Web stores<span>{sum(1 for r in RADOVI if "Web store" in r[3])}</span></button>
    <button type="button" data-f="identitet" aria-pressed="false">Identity<span>{sum(1 for r in RADOVI if "Identity" in r[3])}</span></button>
  </div>
  <ul class="grid2" id="radoviGrid">
      {work}
  </ul>
</section>
{marquee(["We worked with", "We worked with"], "s rev", n=4)}
<section class="cl"><span class="tag" style="padding-top:60px">( Clients and projects )</span><div class="cloud rv">{cloud}</div></section>
</main>
""" + footer()


def nf():
    return head("Page not found · Studio23k", "This page doesn't exist.", "/404.html") + nav("") + """
<main><section class="phead"><h1>Oops <span class="o">:(</span></h1><p>This page has wandered off. <a class="pill" href="/" style="margin-top:20px">Back to the home page →</a></p></section></main>
""" + footer(False)


# Service pages
USLUGE_DETALJI = {
    "web-platforms": dict(
        title="Custom web platforms · Studio23k, EU web studio",
        desc="Multilingual websites and custom platforms: bookings, sign-ups and integrations with the tools you already use. Designed in Figma first, by an EU studio in Croatia.",
        lead="For companies a template can't serve: several languages, bookings, sign-ups and connections to the tools you already use. We design from scratch, and you approve everything in Figma first.",
        stk="made to measure · ",
        dob=["Design from scratch, in Figma first", "Several languages (EN, DE, IT, HR and more)", "Bookings, enquiries and sign-ups", "Integrations with CRM, calendar or ERP", "Fast, ready for Google and AI assistants", "Tested on phone, tablet and desktop"],
        za="Tourism, real estate, services and companies with several languages or a process that ready-made templates don't cover.",
        radovi=["frida", "ldesign", "dalmatica", "protex"],
        faq=[("How long does a web platform take?", "It depends on scope. We put the timeline in the quote after you describe the project, and development starts once you approve the design."),
             ("Can you connect the website to tools we already use?", "Usually yes. List the tools you use in your enquiry, and the quote explains how and what's included."),
             ("Do we need a platform, or is a smaller website enough?", "Tell us what you want to achieve. If a simpler site does the job, we will say so in the quote.")]),
    "web-stores": dict(
        title="Web stores on Shopify and Medusa.js · Studio23k, EU web studio",
        desc="Web stores on Shopify or custom on Medusa.js: catalogue, card payments, shipping, multi-market setup and integrations with stock or accounting. EU studio in Croatia.",
        lead="A store that sells while you sleep: a clear catalogue, a simple checkout, card payments and shipping. We build on Shopify when its standard features fit, and custom on Medusa.js when you need your own checkout, integrations or several markets in one system.",
        stk="+1 order · +1 order · ",
        dob=["Shopify, or a custom store on Medusa.js", "Catalogue with filters and variants", "Checkout, card payments and EU payment methods", "Shipping, coupons and customer notifications", "Several languages, currencies and markets", "Integrations with stock, ERP or accounting"],
        za="Retailers selling online or just starting, from a few dozen to thousands of products, in one country or across the EU.",
        radovi=["goveer", "focx", "dizajnpro"],
        faq=[("Shopify or Medusa.js?", "Shopify is quick to launch and easy to run when its standard features fit. Medusa.js is an open-source commerce engine we build on when you need a custom checkout, complex pricing, B2B, several markets or deep integrations, and want to own the code. You get our recommendation and the reasoning in the quote."),
             ("Can you migrate an existing store?", "Yes. Include your store's address and the approximate number of products in your enquiry, and the quote explains how the migration works."),
             ("Do you also photograph products?", "We can. <a href=\"/services/photo-video/\">Product photo and video</a> can be added to the quote if you need it.")]),
    "web-apps": dict(
        title="Custom web apps and business systems · Studio23k",
        desc="CRMs, client portals, ordering systems and automation of manual work. Custom web apps by an EU studio in Croatia.",
        lead="When the business runs on ten spreadsheets and a hundred emails, it's time for a system. We build CRMs, client and ordering portals, and automate what is still done by hand.",
        stk="less manual work · ",
        dob=["A written analysis of the work you want to simplify", "CRM, client portal or ordering system", "Roles and access rights", "Automatic notifications and reports", "Integrations with existing tools", "Maintenance and upgrades after launch"],
        za="Companies growing faster than their spreadsheets that want less copying by hand.",
        radovi=[],
        faq=[("Which is better: an off-the-shelf tool or a custom app?", "If an existing tool does what you need, we'll recommend it. A custom app makes sense when ready-made solutions need too many workarounds."),
             ("How do I describe what I need?", "Write how the work happens today, step by step, and where you lose time. That's enough for a first written proposal."),
             ("Can we start with a smaller version?", "Yes, and we recommend it. The most important part comes first, and we extend it based on real use.")]),
    "brand-identity": dict(
        title="Brand identity and logo design · Studio23k",
        desc="Logo, colours, typography and brand guidelines: a brand identity that works the same on the web, in print and on social media. Studio23k, EU studio in Croatia.",
        lead="A name, mark, colours and typography that hold together on the website, packaging, billboard and Instagram. In the end you get a system, not just a logo.",
        stk="brand guidelines · ",
        dob=["Logo and its variants", "Colour palette and typography", "Brand guidelines (PDF)", "Business cards, letterhead and templates", "Social media templates", "All files for print and web"],
        za="New brands, companies before a redesign, and anyone whose logo looks different everywhere.",
        radovi=["antuntun"],
        faq=[("Do you redesign existing logos?", "Yes. Sometimes it's enough to refresh the mark and set the rules, sometimes it's better to start over. We say which in the quote."),
             ("How many concepts do I get?", "The number of concepts and rounds of changes is in the quote, so you know in advance what's included."),
             ("How do I comment on concepts?", "Directly in Figma or by email, whenever it suits you. Everything stays on record.")]),
    "photo-video": dict(
        title="Product photography and video production · Studio23k",
        desc="Photo and video of products, spaces and events for the web, campaigns and social media. Studio23k, based in Croatia.",
        lead="Products, spaces and events, shot to work on your website, in campaigns and on social. We agree the shoot plan in writing, so there are no surprises on the day.",
        stk="action! · action! · ",
        dob=["Written shoot plan (shot list)", "Product and space photography", "Short videos for social and web", "Editing and format adaptation", "Files ready for web and print"],
        za="Stores, tourism, hospitality and brands that need their own photos instead of stock images. Shoots take place in Croatia or on location by agreement, with collaborators for larger productions.",
        radovi=[],
        faq=[("Where do you shoot?", "In Croatia, at your premises, on location or in a space we agree. Details go into the written shoot plan."),
             ("Which formats do I get?", "Formats suited to where you'll use them: web, print, Instagram, TikTok or ads."),
             ("Can you shoot products for a web store?", "Yes, and it's often part of a <a href=\"/services/web-stores/\">web store</a> project.")]),
    "campaigns-print": dict(
        title="Campaign, billboard and print design · Studio23k",
        desc="Billboards, catalogues, menus, flyers and ads: campaign design ready for print and publishing. Studio23k, EU studio in Croatia.",
        lead="Billboards, catalogues, menus and ads that look like part of the same brand. We prepare them for the printer and for publishing, in every format you need.",
        stk="ready for print · ",
        dob=["Campaign idea and key visual", "Billboards and outdoor ads", "Catalogues, menus and flyers", "Ads for social and web", "Print preparation (CMYK, bleed)", "Contact with the printer, by agreement"],
        za="Hospitality, retail, real estate and brands before a season, an opening or a new offer.",
        radovi=[],
        faq=[("Is printing included?", "Design and preparation are in the quote; printing is usually paid separately. If you like, we send a printer's quote with ours."),
             ("How many formats do I get?", "Every format you list in the enquiry, from billboard to Instagram story. The list is in the quote."),
             ("Can you work with our existing brand?", "Of course. Send your brand guidelines or existing materials and we'll follow them.")]),
    "seo-ai-visibility": dict(
        title="SEO and AI visibility · Studio23k",
        desc="SEO, Google Business Profile and visibility in AI assistants like ChatGPT, Gemini and Claude. Technical SEO, structured data and content, in several EU languages.",
        lead="So people find you when they search for what you do: on Google, on maps and in AI assistants, which increasingly answer instead of the search engine.",
        stk="google · maps · AI · ",
        dob=["Technical review and fixes", "Structured data (schema.org)", "Google Business Profile", "Content for pages and services, in several languages", "llms.txt and access for AI crawlers", "Written progress report, by agreement"],
        za="Companies with a good website that people don't find when they search for what they do.",
        radovi=[],
        faq=[("Do you guarantee first place on Google?", "No, and nobody honest can. What we're responsible for is getting the technical side, content and data right."),
             ("What is AI visibility?", "More and more people ask ChatGPT, Gemini or Claude for recommendations. AI visibility means those tools can read accurate, clear information about you."),
             ("When will we see results?", "Technical fixes act faster; content and reputation build over months. The quote says what we'll do and how we track progress.")]),
    "maintenance": dict(
        title="Website maintenance and support · Studio23k",
        desc="Hosting, backups, updates and content changes. Website and store maintenance with one person who knows your project and requests handled in writing.",
        lead="A website isn't finished on launch day. We take care of hosting, security, backups and changes, and you send requests in writing and track them without phone calls.",
        stk="sleep well · sleep well · ",
        dob=["Hosting and domain", "Regular backups", "Updates and security", "Content changes on request", "Uptime monitoring", "Every request in writing and on record"],
        za="Companies whose website or store has to work, without the time or will to deal with it.",
        radovi=[],
        faq=[("Do you maintain websites you didn't build?", "Yes, after a review. Send the address in your enquiry and we'll tell you in writing what state it's in and what we suggest."),
             ("How do I send changes?", "By email or through the form. Every request stays on record, with a deadline and confirmation when done."),
             ("Do you maintain Shopify and Medusa.js stores?", "Yes, both. For stores selling into the EU from outside, see our <a href=\"/services/eu-ready-stores/\">monthly store care</a>.")]),
}
USLUGE_ALT = {
    "web-platforms": "Illustration: Frida and L-Design websites on a computer and phone, with labels for languages and bookings",
    "web-stores": "Illustration: Goveer web store with cart and payment cards",
    "web-apps": "Illustration: CRM dashboard with enquiries, tasks and a chart",
    "brand-identity": "Illustration: the 23k mark, colour palette and typography from brand guidelines",
    "photo-video": "Illustration: a camera viewfinder over a craftsman in a workshop",
    "campaigns-print": "Illustration: a billboard and an A5 menu",
    "seo-ai-visibility": "Illustration: a search engine with Studio23k as the first result",
    "maintenance": "Illustration: an All good card, a backup and a price list update",
}


def usluga(i, slug, name, short):
    d = USLUGE_DETALJI[slug]
    path = f"/services/{slug}/"
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name, "description": d["desc"],
                  "url": SITE + path, "image": f"{SITE}/assets/usluge/{IMG[slug]}.jpg",
                  "provider": {"@id": f"{SITE}/#studio"}, "areaServed": [{"@type": "Place", "name": "European Union"}]}
    dob = "".join(f"<li>{emo(EMO[slug])}<span>{x}</span></li>" for x in d["dob"])
    rad = ""
    if d["radovi"]:
        rad = f"""<section class="work" style="padding-top:0">
  <div class="sec-h"><h2 class="rv">From our<br>work<span class="o">.</span></h2><p class="rv">Each link opens the live site.</p></div>
  <ul class="grid2">{"".join(work_item(RAD[k]) for k in d["radovi"])}</ul>
</section>"""
    ostale = "".join(f'<a class="pill line" href="/services/{s}/">{n}</a>' for s, n, _ in USLUGE if s != slug)
    return head(d["title"], d["desc"], path, [svc_schema, faq_schema(d["faq"]), crumbs([("Studio23k", "/"), ("Services", "/services/"), (name, path)])]) + nav("/services/") + f"""
<main>
<section class="phead uhead">
  {round_sticker(d["stk"], EMO[slug].replace("<", "&lt;"), "s8", 8)}
  <p class="crumb tag"><a href="/services/">Services</a> / {i:02d}</p>
  <h1>{name}<span class="o">.</span></h1>
  <p>{d["lead"]}</p>
  <div class="acts"><a class="pill o" href="/enquiry/?service={slug}">Describe your project <span class="ar">→</span></a><a class="pill line" href="#process">How we work</a></div>
</section>
<figure class="uimg rv"><img src="/assets/usluge/{IMG[slug]}.jpg" alt="{USLUGE_ALT[slug]}" width="1600" height="1000" fetchpriority="high"></figure>
<section class="ugrid">
  <div class="rv"><span class="tag">( What you get )</span><ul class="dob">{dob}</ul></div>
  <aside class="za rv"><span class="tag">Who it's for</span><p>{d["za"]}</p><span class="tag" style="margin-top:22px">Price</span><p>A written quote per project, after you describe what you need.</p></aside>
</section>
{recenzije_html(slug)}
{steps_html("How it goes.<br>No meetings.")}
{rad}
<section class="faq">
  <h2 class="rv">Questions</h2>
  <div class="rv">
    {faq_html(d["faq"])}
  </div>
</section>
<section class="ost"><span class="tag">( Other services )</span><div>{ostale}</div></section>
</main>
""" + footer()


# ---------- EU-ready stores for brands from outside the EU (China, Asia) ----------
EN_PROBLEMS = [
    ("USD prices, surprise fees", "EU shoppers expect euro prices with VAT included. A dollar price plus VAT and customs at the door means abandoned carts and refused parcels."),
    ("Missing EU legal pages", "Since 13 December 2024 the EU General Product Safety Regulation (GPSR) requires a named EU responsible person for consumer products. Shops also need a legal notice and the 14-day right of withdrawal."),
    ("Machine translation", "German or Croatian buyers notice translated-by-software copy in seconds. It costs trust and invites complaints."),
    ("Small markets left out", "Big agencies cover Germany and France. Croatia, Slovenia, Hungary and the rest of Central Europe are usually skipped, along with their buyers."),
]
EN_SERVICES = [
    ("EU store audit", "A written report on what stops EU customers from buying: prices and VAT display, legal notice, GPSR information, returns and withdrawal, cookies, translation quality and speed.", ":)"),
    ("EU compliance on Shopify", "We fix the gaps: EU legal notice, GPSR data on product pages, 14-day withdrawal and returns, GDPR cookie consent, euro checkout.", ";)"),
    ("Localisation for Europe", "Your store in German, Croatian, Slovenian, Italian and more, written for people, not by a machine. Euro pricing and local SEO per market.", ":D"),
    ("New EU web store", "A complete store for Europe on Shopify or custom on Medusa.js, designed from scratch for your brand. Ready for EU customers, Google and AI assistants.", "B)"),
    ("Monthly store care", "New products, promotions, translations of new copy and regular checks that your store stays compliant as EU rules change.", "^^"),
]
EN_PRICES = [
    ("EU store audit", "€290", "one-off · written report", ["Full EU-readiness check of your store", "Priority list of fixes", "Delivered by email, in English"]),
    ("EU compliance", "from €690", "one-off · Shopify", ["Legal notice, returns, withdrawal", "GPSR information on products", "Cookie consent and euro checkout"]),
    ("Language pack", "from €490", "per language", ["Store copy written by people", "Euro prices and local details", "Local SEO for that market"]),
    ("New EU store", "from €2,490", "one-off · Shopify or Medusa.js", ["Design from scratch, approved first", "EU compliance and one extra language", "Tested on phone, tablet and desktop"]),
    ("Store care", "from €290", "per month", ["New products and promotions", "Translations of new copy", "Compliance checks as rules change"]),
]
EN_PROCES = [
    ("You write to us", "Send your store link and the markets you want. Use the form or email, in English."),
    ("Free short review", "Within a few working days you receive a short written list of the biggest issues, free of charge."),
    ("Written quote", "Price, scope and timeline in writing. Work starts after a 50% advance payment in EUR."),
    ("We build, you comment", "You review designs and texts when it suits you and leave comments in writing. The rest is paid before launch."),
]
EN_FAQ = [
    ("Why work with a studio inside the EU?", "We know the EU rules from the inside and work with EU shoppers every day. Your store is checked against the rules that apply where your customers live, and our invoices come from an EU business in Croatia."),
    ("Can you be our EU responsible person under GPSR?", "No. The responsible person must be an EU-based economic operator such as an importer, authorised representative or fulfilment provider. We make sure your store shows that information correctly on every product, and we can point you to the types of providers who offer the service."),
    ("Do you handle warehousing or shipping?", "No, we focus on the store itself. We do make sure your delivery times, costs, VAT and customs information are shown clearly, so EU buyers are not surprised."),
    ("Do we need to be on Shopify?", "No. Most brands already use Shopify, so compliance and localisation start there. For a new store we also build custom on Medusa.js. If your store runs on another platform, send us the link and we will tell you in writing what is possible."),
    ("How do we communicate?", "In English, by email and written comments. We never need calls or meetings, so the time difference between Asia and Europe is not a problem. Every decision stays in writing."),
    ("How do payments work?", "Prices are in EUR. We work with a 50% advance before the start and the rest before launch, paid by bank transfer. Monthly care is billed monthly in advance."),
]


def eu_stores():
    path = "/services/eu-ready-stores/"
    probs = "\n      ".join(f'<li class="rv"><span class="tag">{i:02d}</span><h3>{t}</h3><p>{d}</p><span class="ic" aria-hidden="true">!</span></li>' for i, (t, d) in enumerate(EN_PROBLEMS, 1))
    svc = "\n      ".join(f'<li class="rv"><span class="tag">{i:02d}</span><h3>{n}</h3><p>{d}</p><span class="ic" aria-hidden="true">{e}</span></li>' for i, (n, d, e) in enumerate(EN_SERVICES, 1))
    prices = "\n    ".join(f'<article class="pk rv{" hot" if i == 3 else ""}"><span class="tag">{n}</span><p class="pr">{p}<small>{sm}</small></p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></article>' for i, (n, p, sm, li) in enumerate(EN_PRICES))
    steps = "".join(f'<li class="rv"><span class="tag">{i:02d}</span>{emo(EMO_KORACI[i - 1], "big")}<h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(EN_PROCES, 1))
    work = "\n      ".join(work_item(RAD[k]) for k in ["goveer", "focx", "dizajnpro", "frida"])
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": "EU-ready web stores for brands from outside the EU",
                  "serviceType": "E-commerce localisation and EU compliance", "url": SITE + path,
                  "provider": {"@id": f"{SITE}/#studio"}, "areaServed": [{"@type": "Place", "name": "European Union"}, {"@type": "Country", "name": "China"}],
                  "offers": [{"@type": "Offer", "name": n, "price": p.replace("from ", "").replace("€", "").replace(",", ""), "priceCurrency": "EUR"} for n, p, _, _ in EN_PRICES]}
    return head("EU-ready web stores for Chinese and Asian brands · Studio23k",
                "Studio23k is a web studio in Croatia (EU) that makes Shopify and Medusa.js stores ready for European customers: EU legal pages, GPSR, euro prices with VAT and human translation into German, Croatian and other EU languages.",
                path, [svc_schema, faq_schema(EN_FAQ), crumbs([("Studio23k", "/"), ("Services", "/services/"), ("EU-ready stores", path)])]) + nav(path) + f"""
<main>
<section class="hero" id="top">
  <figure class="float f1" data-float="-0.12"><img src="/assets/radovi/goveer.jpg" alt="" width="1200" height="900"></figure>
  <figure class="float f2" data-float="-0.22"><img src="/assets/radovi/focx.jpg" alt="" width="1200" height="900"></figure>
  <figure class="float f3" data-float="-0.06"><img src="/assets/radovi/dizajnpro.jpg" alt="" width="1200" height="900"></figure>
  {round_sticker("made in the eu · made in the eu · ", "EU", "s1")}
  <div class="stk tape s2" aria-hidden="true">no meetings, just results :P</div>
  <p class="kick rv">For brands from China and Asia selling to <i>Europe</i> :)</p>
  <h1><span class="l"><span>Your store, <em>ready</em><span class="o">.</span></span></span><span class="l"><span class="b2">For EU customers.</span></span></h1>
  <div class="sub">
    <p>We are a web studio inside the EU, in Croatia. We make your store feel local to European shoppers: euro prices with VAT, proper EU legal pages, GPSR information and translations written by people.</p>
    <div class="acts"><a class="pill o" href="/enquiry/?service=eu-ready-stores">Get a free review <span class="ar">→</span></a><a class="pill line" href="#pricing">See pricing</a></div>
  </div>
</section>

{marquee(["EU compliance", "GPSR", "Euro prices", "Human translation", "Shopify", "Medusa.js"], "o")}

<section class="svc" id="problems">
  <div class="sec-h"><h2 class="rv">Why EU<br>buyers leave<span class="o">.</span></h2><p class="rv">We see the same four problems on most stores that sell into Europe from outside the EU.</p></div>
  <ol class="svl">
      {probs}
  </ol>
</section>

<section class="svc" id="what">
  <div class="sec-h"><h2 class="rv">What<br>we do<span class="o">.</span></h2><p class="rv">Start with a single audit or hand us the whole store. Every service is quoted in writing first.</p></div>
  <ol class="svl">
      {svc}
  </ol>
</section>

<section class="pks" id="pricing">
  <div class="sec-h"><h2 class="rv">Clear<br>pricing<span class="o">.</span></h2><p class="rv">Base prices in EUR. The exact price for your store is in the written quote, before any work starts.</p></div>
  <div class="pkg">
    {prices}
  </div>
</section>

<section class="steps" id="process">
  <div class="sec-h"><h2 class="rv">How it works.<br>No meetings.</h2><p class="rv">Everything happens online and in writing, so the time difference between Asia and Europe doesn't slow anything down.</p></div>
  <ol>{steps}</ol>
</section>

<section class="work" id="work">
  <div class="sec-h"><h2 class="rv">Stores<br>we built<span class="o">.</span></h2><p class="rv">Web stores and websites for European businesses. Click to see them live.</p></div>
  <ul class="grid2">
      {work}
  </ul>
</section>

<section class="faq" id="faq">
  <h2 class="rv">Questions<br>we often<br>get</h2>
  <div class="rv">
    {faq_html(EN_FAQ)}
  </div>
</section>
</main>

{marquee(["Get a free review", "No meetings"], "", href="/enquiry/?service=eu-ready-stores")}
""" + footer()


def usluge_index():
    li = "\n  ".join(f'<li class="rv"><a href="/services/{s}/" data-cur="More"><span class="im"><img src="/assets/usluge/{IMG[s]}.jpg" alt="" width="1600" height="1000" loading="lazy">{emo(EMO[s], "on")}</span><span class="tag">{i:02d}</span><h2>{n}</h2><p>{dsc}</p></a></li>' for i, (s, n, dsc) in enumerate(USLUGE, 1))
    lst = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "url": f"{SITE}/services/{s}/"} for i, (s, n, _) in enumerate(USLUGE, 1)]}
    return head("Services · Studio23k: web platforms, stores, apps, brand",
                "Studio23k services: custom web platforms, web stores on Shopify and Medusa.js, EU-ready stores for non-EU brands, web apps, brand identity, photo and video, campaigns, SEO and maintenance.",
                "/services/", [lst, crumbs([("Studio23k", "/"), ("Services", "/services/")])]) + nav("/services/") + f"""
<main>
<section class="phead">
  {round_sticker("nine ways · one team · ", "9", "s6", 8)}
  <h1>Services<span class="o">.</span></h1>
  <p>From website and store to brand, campaign and maintenance. Pick what you need or describe your project, and we'll put together the right mix.</p>
</section>
<ul class="ulist">
  {li}
</ul>
{steps_html()}
</main>
""" + footer()


BUDZET = ["Up to €2,000", "€2,000 to €5,000", "€5,000 to €10,000", "Over €10,000", "Not sure yet"]
ROK = ["As soon as possible", "In the next 1 to 3 months", "Not urgent"]


def upit():
    chk = "".join(f'<label class="chip"><input type="checkbox" name="Service: {n}" value="yes" data-slug="{s}"><span>{n}</span></label>' for s, n, _ in USLUGE)
    bud = "".join(f'<label class="chip"><input type="radio" name="budget" value="{b}"><span>{b}</span></label>' for b in BUDZET)
    rok = "".join(f'<label class="chip"><input type="radio" name="timeline" value="{b}"><span>{b}</span></label>' for b in ROK)
    return head("Describe your project · Studio23k",
                "Send Studio23k a written enquiry: describe your project in your own words and get a written quote with price and timeline. No meetings or calls.",
                "/enquiry/", [crumbs([("Studio23k", "/"), ("Enquiry", "/enquiry/")])]) + nav("/enquiry/") + f"""
<main>
<section class="phead">
  {round_sticker("no meetings · no meetings · ", "✍", "s6", 8)}
  <h1>Describe your<br>project<span class="o">.</span></h1>
  <p>In your own words, as short or long as you like. We reply in writing, and once we have enough information we send a written quote with price and timeline. Selling into the EU from outside? Add your store link and we'll start with a free short review.</p>
</section>
<section class="upit">
  <form class="fm rv" name="enquiry" method="POST" action="https://api.web3forms.com/submit">
    <input type="hidden" name="access_key" value="{W3F_KEY}">
    <input type="hidden" name="subject" value="New enquiry from studio23k.eu">
    <input type="hidden" name="from_name" value="Studio23k web">
    <input type="hidden" name="redirect" value="{SITE}/enquiry/thanks/">
    <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="two">
      <label class="f"><span>Your name *</span><input name="name" required autocomplete="name"></label>
      <label class="f"><span>Email *</span><input type="email" name="email" required autocomplete="email"></label>
      <label class="f"><span>Company / brand</span><input name="company" autocomplete="organization"></label>
      <label class="f"><span>Current website or store (if any)</span><input name="website" inputmode="url" placeholder="https://"></label>
    </div>
    <fieldset><legend>What do you need?</legend><div class="chips">{chk}</div></fieldset>
    <label class="f"><span>Describe your project *</span><textarea name="message" rows="7" required placeholder="What you do, what you want to achieve and what bothers you today. Markets you sell in, examples and links are welcome."></textarea></label>
    <fieldset><legend>Rough budget</legend><div class="chips">{bud}</div></fieldset>
    <fieldset><legend>Timeline</legend><div class="chips">{rok}</div></fieldset>
    <div class="send"><button class="pill o" type="submit">Send enquiry <span class="ar">→</span></button><p class="dim">We use your details only to reply to your enquiry.</p></div>
  </form>
  <aside class="za rv">
    <span class="tag">Prefer email?</span><p><a class="u" href="{UPIT}">{MAIL}</a></p>
    <span class="tag" style="margin-top:22px">What happens next</span>
    <ol class="nx"><li>We read your enquiry and, if something is missing, ask in writing.</li><li>We send a written quote with price, timeline and a list of what's included.</li><li>Once you accept, we start. You comment on the design in Figma.</li></ol>
    <span class="tag" style="margin-top:22px">In Croatia?</span><p lang="hr">Za male firme i projekte po mjeri na hrvatskom pogledajte <a class="u" href="{TMB}/projekti-po-mjeri/">tmbingo.com</a>.</p>
  </aside>
</section>
</main>
""" + footer(False)


def hvala():
    return head("Thank you · Studio23k", "Your enquiry has been sent.", "/enquiry/thanks/", noindex=True) + nav("") + f"""
<main><section class="phead">
  {round_sticker("thank you · thank you · ", "✓", "s6", 8)}
  <h1>Thank you <span class="o">:)</span></h1>
  <p>Your enquiry has arrived. We'll read it and reply in writing to your email. If you think of anything else, just reply to our email or write to <a class="u" href="mailto:{MAIL}">{MAIL}</a>.</p>
  <div class="acts" style="margin-top:30px"><a class="pill" href="/work/">See our work <span class="ar">→</span></a></div>
</section></main>
""" + footer(False)


def w(p, s):
    p = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)


w("index.html", index())
w("work/index.html", work_page())
w("404.html", nf())
w("services/index.html", usluge_index())
for i, (slug, name, short) in enumerate(USLUGE, 1):
    w(f"services/{slug}/index.html", eu_stores() if slug == "eu-ready-stores" else usluga(i, slug, name, short))
w("enquiry/index.html", upit())
w("enquiry/thanks/index.html", hvala())
print("ok")
