# -*- coding: utf-8 -*-
"""Homepage sections below the cinematic hero (v2 editorial design)."""

import templates as T
from config import (BIZ, SERVICES, LOCATIONS, ALSO_SERVED, GALLERY, HOME_FAQS,
                    PROOF_POINTS, REVIEWS, REVIEWS_ARE_PLACEHOLDER)

TEL = BIZ["phone_e164"]
PHONE = BIZ["phone_display"]
SVC = {s["slug"]: s for s in SERVICES}

COMFORT_IMG = ("https://d8j0ntlcm91z4.cloudfront.net/user_3Hv0eSSe1UKKaX8lO1KL1shZHyq/"
               "hf_20261029_225755_9742b8d5-03b1-4bbc-a5d7-30b2d2afa93a.png")

ICON = {
    "flame": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3c3 4 5.5 6.5 5.5 10.2A5.5 5.5 0 0 1 12 19a5.5 5.5 0 0 1-5.5-5.8c0-2 1-3.6 2.4-4.9.1 1.8.9 3 2.2 3.4C10.4 9.6 10.8 6 12 3z"/></svg>',
    "snow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M4.5 6.5l15 11M19.5 6.5l-15 11M9 4l3 3 3-3M9 20l3-3 3 3"/></svg>',
    "cycle": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11a8 8 0 0 0-14.6-4.5M4 13a8 8 0 0 0 14.6 4.5M5 3v4h4M19 21v-4h-4"/></svg>',
    "plan": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3zM3 10h8v9M11 10h10M15 10v4"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}

SHORT = {
    "furnace-repair": "No heat, short-cycling, or cold air. Found, priced, and fixed.",
    "furnace-installation": "Sized with a real load calculation, not to the label on the old one.",
    "gas-lines": "Ranges, firepits, garage heaters, generators. Piped and pressure-tested.",
    "ac-repair": "Warm air, ice on the lines, or a unit that won't start.",
    "ac-installation": "Equipment matched to the house, installed to spec, tested under load.",
    "ductless-mini-splits": "For the basement, addition, or bedroom that's always ten degrees off.",
    "commercial-refrigeration": "Walk-in coolers and rooftop units for local businesses.",
    "ductwork-new-construction": "Duct design and sheet metal built at the framing stage.",
    "indoor-air-quality": "Filtration and fresh air for inversion season.",
    "maintenance": "Seasonal tune-ups that catch the breakdown before it happens.",
}

GROUPS = [
    ("Heating", ["furnace-repair", "furnace-installation", "gas-lines"]),
    ("Cooling", ["ac-repair", "ac-installation", "ductless-mini-splits", "commercial-refrigeration"]),
    ("Air & build", ["ductwork-new-construction", "indoor-air-quality", "maintenance"]),
]


def _img(slug, alt="", sizes="(max-width: 800px) 100vw, 40vw"):
    return T.picture(slug, alt, sizes)


def marquee():
    items = [
        f"<b>{BIZ['rating']}</b> ★★★★★ on Google",
        "Open <b>24/7</b>",
        "Licensed &amp; insured",
        "Owner-led, technician accountable",
        "Service calls from <b>$99</b>",
        f"<b>{len(LOCATIONS) + len(ALSO_SERVED)}</b> cities across the valley",
        "Every major brand",
    ]
    row = "".join(f"<li>{i}</li>" for i in items)
    return f"""<section class="x-marquee" aria-label="Highlights">
<div class="x-marquee__track"><ul>{row}</ul><ul aria-hidden="true">{row}</ul></div>
</section>"""


def intro():
    stats = [
        (BIZ["rating"], "Google rating", f"across {BIZ['review_count']} reviews"),
        ("24/7", "Always open", "nights, weekends, most holidays"),
        ("$99", "Service call", "diagnosis quoted before work"),
        (str(len(LOCATIONS) + len(ALSO_SERVED)), "Cities served", "Taylorsville to Park City"),
    ]
    st = "".join(f"""<div class="x-stat x-rv"><strong>{n}</strong><span>{l}</span><small>{d}</small></div>"""
                 for n, l, d in stats)
    return f"""<section class="x-intro">
<div class="x-wrap">
<p class="x-kicker x-rv">Controlled Climate Heating &amp; Air</p>
<h2 class="x-statement x-rv">The HVAC company you only have to find <em>once.</em>
We diagnose before we quote, quote before we touch a wrench, and stand behind
every job long after the truck leaves.</h2>
<div class="x-stats">{st}</div>
</div></section>"""


def triage():
    tiles = [
        ("flame", "No heat", "Furnace down or blowing cold", "Call now", f"tel:{TEL}", "intent_no_heat", True),
        ("snow", "No cooling", "AC running warm or not at all", "Call now", f"tel:{TEL}", "intent_no_cool", True),
        ("cycle", "Old system", "Get a right-sized replacement quote", "Plan a replacement",
         "/services/furnace-installation/", "intent_replace", False),
        ("plan", "Building or remodeling", "Ductwork, gas, equipment set", "Talk rough-in",
         "/services/ductwork-new-construction/", "intent_new_build", False),
    ]
    out = []
    for ic, t, d, cta, href, loc, urgent in tiles:
        ph = ' data-phone="href"' if href.startswith("tel:") else ""
        out.append(f"""<a class="x-tile{' x-tile--urgent' if urgent else ''} x-rv" href="{href}" data-loc="{loc}"{ph}>
<span class="x-tile__icon">{ICON[ic]}</span>
<span class="x-tile__t">{t}</span><span class="x-tile__d">{d}</span>
<span class="x-tile__cta">{cta} {ICON['arrow']}</span></a>""")
    return f"""<section class="x-triage" id="cc-problems">
<div class="x-wrap">
<div class="x-head">
<p class="x-kicker x-rv">Start here</p>
<h2 class="x-h2 x-rv">What's going on <em>at your house?</em></h2>
</div>
<div class="x-tiles">{''.join(out)}</div>
</div></section>"""


def service_list():
    n = 0
    cols = []
    for label, slugs in GROUPS:
        rows = []
        for slug in slugs:
            s = SVC[slug]
            n += 1
            lede = SHORT.get(slug) or (s["lede"].split(". ")[0].rstrip(".") + ".")
            rows.append(f"""<li class="x-rv"><a class="x-svc" href="/services/{slug}/" data-img="/assets/img/{s['photo']}-800.jpg">
<span class="x-svc__n">{n:02d}</span>
<span class="x-svc__name">{s['name']}</span>
<span class="x-svc__d">{lede}</span>
<span class="x-svc__go">{ICON['arrow']}</span></a></li>""")
        cols.append(f"""<div class="x-svcgroup"><h3 class="x-svcgroup__t x-rv">{label}</h3><ul>{''.join(rows)}</ul></div>""")
    return (f'<div class="x-svclist">{"".join(cols)}</div>'
            '<div class="x-peek" aria-hidden="true"><img alt="" src="" decoding="async"></div>')


def services():
    return f"""<section class="x-services x-paper">
<div class="x-wrap">
<div class="x-head x-head--split">
<div><p class="x-kicker x-rv">What we do</p>
<h2 class="x-h2 x-rv">Everything that keeps<br>a house at <em>seventy.</em></h2></div>
<p class="x-lede x-rv">Repairs on every major brand, replacements sized to the house with a real
load calculation, and sheet metal built on site. Residential, commercial, and new construction.</p>
</div>
{service_list()}
</div>
</section>"""


def process():
    steps = [
        ("A person answers", "Not a voicemail tree. Describe the symptom and we'll tell you honestly whether it's urgent."),
        ("A real arrival window", "The earliest realistic slot, not “sometime Tuesday.” We call ahead when we're on the way."),
        ("Diagnosis before dollars", "We find the actual fault, show you what we found, and quote it before anyone picks up a tool."),
        ("Fixed, tested, cleaned up", "Verified under load before we leave: temperature rise on heat, superheat and subcool on cooling."),
    ]
    st = "".join(f"""<li class="x-step x-rv"><span class="x-step__n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>"""
                 for i, (t, d) in enumerate(steps))
    return f"""<section class="x-process" id="cc-process">
<div class="x-wrap">
<div class="x-head x-head--split">
<div><p class="x-kicker x-rv">What happens when you call</p>
<h2 class="x-h2 x-rv">No mystery pricing.<br><em>No runaround.</em></h2></div>
<p class="x-lede x-rv">Four steps, the same way every time, whether it's a 2&nbsp;a.m. no-heat call
or a planned replacement.</p>
</div>
<ol class="x-steps">{st}</ol>
</div></section>"""


def pricing():
    discounts = ["Veterans", "Active-duty military", "National Guard &amp; Reserve",
                 "Law enforcement, active &amp; retired", "Firefighters, active &amp; retired", "Seniors 65+"]
    chips = "".join(f"<li>{d}</li>" for d in discounts)
    return f"""<section class="x-pricing x-paper">
<div class="x-wrap">
<div class="x-head x-head--split">
<div><p class="x-kicker x-rv">Pricing, up front</p>
<h2 class="x-h2 x-rv">Know the first number<br><em>before you call.</em></h2></div>
<p class="x-lede x-rv">Repairs are always diagnosed, explained, and approved by you before work begins.
These are the only charges you'll see before that conversation.</p>
</div>
<div class="x-prices">
<article class="x-price x-rv">
<header><span>Standard service</span><small>Day or night, 24/7</small></header>
<dl><div><dt>Dispatch &amp; service call</dt><dd><sup>$</sup>99</dd></div>
<div><dt>Diagnostic</dt><dd><sup>$</sup>145</dd></div></dl>
</article>
<article class="x-price x-price--dark x-rv">
<header><span>Emergency / after-hours</span><small>Priority dispatch</small></header>
<dl><div><dt>Emergency dispatch &amp; service call</dt><dd><sup>$</sup>199</dd></div>
<div><dt>Emergency diagnostic</dt><dd><sup>$</sup>245</dd></div></dl>
</article>
</div>
<div class="x-discount x-rv">
<p><strong>10% off</strong> for the people who look after the valley.</p>
<ul>{chips}</ul>
</div>
<p class="x-fine x-rv">Parts, equipment, and additional labor are quoted separately and approved before work begins.
Discounts apply to qualifying service work and can't be combined with other offers.</p>
</div></section>"""


def work():
    cells = []
    for i, (slug, alt, kind, where) in enumerate(GALLERY[:6]):
        cells.append(f"""<figure class="x-shot x-shot--{i+1} x-rv">
<div class="x-grade">{_img(slug, alt, "(max-width: 800px) 100vw, 33vw")}</div>
<figcaption><span>{kind}</span>{where}</figcaption></figure>""")
    return f"""<section class="x-work">
<div class="x-wrap">
<div class="x-head x-head--split">
<div><p class="x-kicker x-rv">Recent work</p>
<h2 class="x-h2 x-rv">Our jobs. <em>Our photos.</em></h2></div>
<p class="x-lede x-rv">Every image here is Controlled Climate work in the Salt Lake Valley. No stock photos of
somebody else's install.</p>
</div>
<div class="x-bento">{''.join(cells)}</div>
</div></section>"""


def owner():
    return f"""<section class="x-owner x-paper">
<div class="x-wrap x-owner__in">
<div class="x-owner__media x-rv"><div class="x-grade">{_img('ac-condenser', 'Air conditioning condenser installed by Controlled Climate', "(max-width: 900px) 100vw, 45vw")}</div></div>
<div class="x-owner__copy">
<p class="x-kicker x-rv">Who stands behind it</p>
<blockquote class="x-quote x-rv">&ldquo;If a repair can get you through the season, we&rsquo;ll tell you that
<em>before</em> we ever talk about replacement.&rdquo;</blockquote>
<p class="x-quote__by x-rv"><strong>The Controlled Climate standard</strong>Owner-led since day one</p>
<p class="x-body x-rv">Controlled Climate is owner-led and built around accountable field work. Whether Andrew
or a trained technician is on the call, the standard is the same: explain what we found, price it
clearly, and stand behind the work.</p>
<a class="x-link x-rv" href="/about/">More about the shop {ICON['arrow']}</a>
</div></div></section>"""


def reviews():
    if REVIEWS_ARE_PLACEHOLDER:
        cards = "".join(f"""<article class="x-promise x-rv"><span>{p['kicker']}</span><h3>{p['title']}</h3><p>{p['copy']}</p></article>"""
                        for p in PROOF_POINTS[:3])
    else:
        cards = "".join(f"""<blockquote class="x-promise x-rv"><span>★★★★★</span><p class="x-promise__q">&ldquo;{r['quote']}&rdquo;</p>
<footer>{r['author']}{(' &middot; ' + r['city']) if r.get('city') else ''}</footer></blockquote>""" for r in REVIEWS[:3])
    return f"""<section class="x-reviews" id="cc-reviews">
<div class="x-wrap">
<div class="x-rating x-rv">
<div class="x-rating__num">{BIZ['rating']}</div>
<div class="x-rating__meta"><span class="x-stars" aria-label="5 out of 5 stars">★★★★★</span>
<p>Across <strong>{BIZ['review_count']} Google reviews.</strong> The pattern is simple: show up,
explain the diagnosis, and don't oversell the fix.</p>
<a class="x-link" href="/reviews/">Read the reviews {ICON['arrow']}</a></div>
</div>
<div class="x-promises">{cards}</div>
</div></section>"""


def areas():
    main = "".join(f'<li class="x-rv"><a href="/service-areas/{l["slug"]}/">{l["name"]}<span>{ICON["arrow"]}</span></a></li>'
                   for l in LOCATIONS)
    extra = ", ".join(ALSO_SERVED)
    return f"""<section class="x-areas x-paper" id="cc-areas">
<div class="x-wrap">
<div class="x-head x-head--split">
<div><p class="x-kicker x-rv">Service area</p>
<h2 class="x-h2 x-rv">Based in {BIZ['city']}.<br><em>Working valley-wide.</em></h2></div>
<p class="x-lede x-rv">If your city is on this list, you're inside our normal service radius.
No travel surcharge. Also serving {extra}.</p>
</div>
<ul class="x-cities">{main}</ul>
</div></section>"""


def faq():
    items = "".join(f'<details class="x-rv"><summary>{q}<i aria-hidden="true"></i></summary><div>{a}</div></details>'
                    for q, a in HOME_FAQS)
    return f"""<section class="x-faq">
<div class="x-wrap x-faq__in">
<div><p class="x-kicker x-rv">FAQ</p><h2 class="x-h2 x-rv">Common <em>questions.</em></h2>
<p class="x-lede x-rv">Still not sure? Call and ask. A real person picks up, 24/7.</p>
<a class="x-btn x-btn--ember x-rv" href="tel:{TEL}" data-loc="faq" data-phone="href">Call <span data-phone="display">{PHONE}</span></a></div>
<div class="x-acc">{items}</div>
</div></section>"""


def final_cta(title="Warm by <em>tonight.</em>",
              copy="No-heat and no-cool calls get priority scheduling across the Salt Lake Valley. "
                   "Talk to someone who works on these systems, not a call center."):
    return f"""<section class="x-final" id="cc-contact">
<img class="x-final__bg" src="{COMFORT_IMG}" alt="" loading="lazy" decoding="async">
<div class="x-final__shade"></div>
<div class="x-wrap x-final__in">
<p class="x-kicker x-rv">Open 24/7</p>
<h2 class="x-final__t x-rv">{title}</h2>
<p class="x-final__d x-rv">{copy}</p>
<a class="x-final__phone x-rv" href="tel:{TEL}" data-loc="final_cta" data-phone="href"><span data-phone="display">{PHONE}</span>{ICON['arrow']}</a>
<div class="x-final__alt x-rv"><a href="/contact/" data-track="book_click" data-loc="final_cta">Request a time</a>
<a href="sms:{TEL}" data-loc="final_cta">Text us a photo</a></div>
</div></section>"""


def sections():
    return "\n".join([marquee(), intro(), triage(), services(), T.thermal_scrub(), process(),
                      pricing(), work(), owner(), reviews(), areas(), faq(), final_cta()])
