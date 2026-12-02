#!/usr/bin/env python3
"""Generate Abseal service pages, privacy page, shared footer and sitemap.

Run from the repo root:  python3 tools/build_pages.py
"""
import json, re, html, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://abseal.com.au"
TODAY = datetime.date.today().isoformat()
PHONE, PHONE_INTL, EMAIL = "0438 757 622", "+61438757622", "office@abseal.com.au"
MAILTO = "mailto:office@abseal.com.au?subject=Enquiry%20from%20abseal.com.au"

AREAS = ["Melbourne CBD", "Inner Melbourne", "Eastern suburbs", "Northern suburbs",
         "Western suburbs", "South-eastern suburbs", "Bayside", "Mornington Peninsula",
         "Geelong", "Ballarat", "Bendigo", "Regional Victoria"]
AREA_SENTENCE = ("We're based in Boronia and work across the Melbourne CBD and metropolitan Melbourne — "
                 "east, north, west, south-east and bayside — plus Geelong, Ballarat, Bendigo, "
                 "the Mornington Peninsula and regional Victoria.")

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5c0 8 7 15 15 15l2-4-4-2-2 2c-3-1-5-3-6-6l2-2-2-4z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'
ICON_QUOTE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/></svg>'
SLOGAN_SVG = ('<svg class="{cls}" viewBox="0 0 480 24" role="img" aria-label="Rope Access · Leak Rectification · Height Safety">'
              '<text x="1" y="19" textLength="478" lengthAdjust="spacingAndGlyphs" font-family="Barlow, Arial, sans-serif" '
              'font-weight="700" font-size="20" fill="#666">ROPE ACCESS · LEAK RECTIFICATION · HEIGHT SAFETY</text></svg>')

# ---------------------------------------------------------------- services
SERVICES = [
 dict(slug="glass-replacement", key="Glass replacement / curtain walls & facades",
  nav="Glass replacement",
  title="Rope Access Glass Replacement Melbourne | Abseal Pty Ltd",
  desc="Rope access glass replacement across Melbourne and Victoria. Abseal partners with leading glass replacement and strata companies to replace facade, curtain wall and atrium glass without scaffold.",
  eyebrow="Glass replacement · Melbourne & Victoria",
  h1="Rope access <em>glass</em> replacement",
  lead="Glass replacement is core work for Abseal. We partner with some of Melbourne's leading glass replacement companies, supplying trade-qualified rope access crews to replace glass on facades, curtain walls, atriums and skylights — without the cost and disruption of scaffold or EWPs.",
  img=("svc-glazing", "Two helmeted Abseal technicians working on a glazed curtain wall high above a busy intersection", "35% 60%"),
  body="""
<h2>Glass replacement where scaffold can't reach</h2>
<p>On multi-level buildings, the hardest part of replacing a cracked or failed glass unit is often getting to it. Our rope access teams reach facade, curtain wall and atrium glazing directly from above, so the work can go ahead with minimal set-up, less disruption to tenants and the street, and no need to tie up a footpath with scaffold.</p>
<ul class="ticks">
  <li><b>Facade &amp; curtain wall glazing</b> — rope access crews for glass replacement on high-rise and hard-to-reach elevations.</li>
  <li><b>Atriums, skylights &amp; canopies</b> — access over and under glazed roofs and atriums, including night works where the site requires it.</li>
  <li><b>Perimeter &amp; structural glazing seals</b> — the new glass sealed in with the right sealant for the joint.</li>
  <li><b>Make it watertight</b> — we check the surrounding seals and joints so the new glazing doesn't become the next leak.</li>
</ul>
<h2>Glass replacement and leak detection, hand in hand</h2>
<p>A large share of the leaks we're called to trace back to glazing — failed perimeter seals, gaskets, frame joints and cracked units. Because we do both, we understand how water gets past glazing systems and what it takes to stop it. That means replacement glass goes in right, and leak problems around windows and curtain walls get fixed at the source.</p>
<h2>Trusted by glass replacement and strata companies</h2>
<p>We work alongside some of Melbourne's leading glass replacement companies and strata management companies. Glaziers rely on us for safe, efficient access and quality sealing; strata managers rely on us to diagnose the problem, scope it clearly and see it through.</p>
<p>Over thousands of glass replacement jobs across Australia, we've built deep working knowledge of glazing systems, curtain walls and facade construction — and the defects that are common to multi-level developments.</p>
""",
  gallery=[("job-12", "Curtain wall works"), ("job-04", "Glazing sealant replacement"), ("g-triangles", "NAB building, Docklands")],
  faq=[
   ("Can glass be replaced on a high-rise without scaffold?", "Often, yes. Rope access is frequently the quickest and most cost-effective way to reach facade and curtain wall glazing on multi-level buildings. We'll look at the job and tell you honestly whether rope access, an EWP or scaffold suits it best."),
   ("Do you work with glass replacement companies or directly with building owners?", "Both. We partner with leading Melbourne glass replacement companies as their rope access and sealing crew, and we also work directly with strata managers, owners corporations, builders and facility managers."),
   ("Can you work out why a window is leaking before glass is replaced?", "Yes. Leak detection is core work for us. We'll confirm whether the glass, the perimeter seal, the frame or something else entirely is letting water in, so you don't replace glass that isn't the problem."),
   ("Where do you do glass replacement work?", AREA_SENTENCE),
  ]),
 dict(slug="leak-detection", key="Leak detection & rectification",
  nav="Leak detection",
  title="Leak Detection & Rectification Melbourne | Abseal Pty Ltd",
  desc="Leak detection and rectification for Melbourne buildings — windows, curtain walls, skylights, roofs and facades. We find the leaks others can't, fix them and guarantee the work.",
  eyebrow="Leak detection · Melbourne & Victoria",
  h1="Leak detection &amp; <em>rectification</em>",
  lead="Finding and permanently fixing the tricky leaks — including the ones other contractors couldn't locate. We trace water back to its true source, confirm it, then rectify it and guarantee the fix.",
  img=("svc-leaks", "Abseal technician working on a large glazed dome skylight on a shopping centre roof", "40% 55%"),
  body="""
<h2>Water rarely shows up where it gets in</h2>
<p>A stain on a ceiling or a wet carpet is only where the water ended up. On multi-level buildings it can travel along slabs, frames and cavities for metres before it appears. Our job is to follow it back to the real point of entry — from the inside and, using rope access, from the outside of the building.</p>
<h2>How we find and fix leaks</h2>
<ul class="ticks">
  <li><b>Investigate</b> — we inspect the building fabric at the point of entry and everywhere water could be travelling from.</li>
  <li><b>Diagnose</b> — testing confirms the actual source before a repair is quoted, so you're never paying to fix the wrong thing twice.</li>
  <li><b>Rectify &amp; guarantee</b> — we repair it with the correct products and methods, and we guarantee our work and workmanship.</li>
  <li><b>Report</b> — clear findings and photos for strata committees, building managers and owners.</li>
</ul>
<h2>Where leaks usually come from</h2>
<ul class="ticks">
  <li>Windows, glazing seals and gaskets</li>
  <li>Curtain wall joints and facade panels</li>
  <li>Skylights, atriums and glazed roofs</li>
  <li>Roof penetrations, flashings and box gutters</li>
  <li>Balconies, planter boxes and membranes</li>
  <li>Expansion and movement joints</li>
</ul>
<p>Because so many leaks start at the glazing, our <a href="/glass-replacement">glass replacement</a> experience is a big part of finding the true source — and of making sure the fix lasts.</p>
""",
  gallery=[("job-03", "Melbourne Central tower atrium: night works"), ("job-10", "CBD facade repairs"), ("g-sew", "South East Water building")],
  faq=[
   ("Can you find a leak other contractors couldn't?", "That's the work we're known for. We trace water back to its true source, which is often well away from where it shows inside, confirm it, then rectify it and guarantee the fix."),
   ("Why does water show up far from where it gets in?", "Water follows the path of least resistance — along slabs, window frames, cavities and services — so it can appear several metres or even a floor away from the actual entry point. That's why we investigate before we quote a repair."),
   ("Do you provide a report for the owners corporation?", "Yes. We provide clear findings with photos that strata managers, committees and building managers can act on, along with a written scope and price for the rectification."),
   ("Do you guarantee leak repairs?", "We guarantee our work and workmanship on every repair we carry out."),
  ]),
 dict(slug="caulking", key="Caulking & sealants",
  nav="Caulking & sealants",
  title="Caulking & Sealant Replacement Melbourne | Abseal Pty Ltd",
  desc="Specialist caulking and sealant replacement in Melbourne — internal finishing, architectural, structural, trafficable, fire rated and chemical resistant sealants, applied by trade-qualified rope access technicians.",
  eyebrow="Caulking &amp; sealants · Melbourne & Victoria",
  h1="Caulking &amp; <em>sealant</em> replacement",
  lead="From fine internal finishing work to structural glazing seals, we apply the right sealant, the right way, in the right joint — on the ground or at the very top of a building.",
  img=("svc-caulking", "Helmeted technician on ropes sealing joints on a dark high-rise facade above a Melbourne street", "45% 50%"),
  body="""
<h2>Trade skill first, then the ropes</h2>
<p>Every Abseal technician is trained in caulking before they're trained on the ropes. That's why we're trusted with internal finishing caulking to the standard of a fine finishing trade — work very few companies can deliver at that level — as well as external facade and glazing seals at height.</p>
<h2>Sealant work we do</h2>
<ul class="ticks">
  <li><b>Internal &amp; finishing</b> — clean, precise finishing joints in lobbies, stairwells, wet areas and fit-outs.</li>
  <li><b>Architectural</b> — facade, window and panel joints that have to look right and perform.</li>
  <li><b>Structural</b> — glazing and facade elements where the sealant is doing structural work.</li>
  <li><b>Trafficable</b> — joints in floors, decks and car parks that take foot and vehicle traffic.</li>
  <li><b>Fire rated</b> — fire-rated sealants for penetrations and joints.</li>
  <li><b>Chemical resistant</b> — sealants for environments exposed to chemicals.</li>
</ul>
<h2>It's not just how you seal — it's what you seal with</h2>
<p>A joint is only as good as the product in it and the preparation behind it. We remove failed sealant, prepare the joint properly and select a sealant that's compatible with the substrates, suits the movement in the joint and has the bond strength the job needs. Where sealant is doing structural work, that's non-negotiable.</p>
""",
  gallery=[("g-stairs", "Internal caulking, Cbus head office CBD"), ("g-colour-block", "Kubix Apartments: composite panel install & caulking"), ("job-08", "Inner-city facade sealing")],
  faq=[
   ("Do you do internal finishing caulking?", "Yes — it's a major part of our work. Our team are trained caulkers first, and internal finishing caulking is done to the standard of a fine finishing trade."),
   ("How long does sealant last?", "It depends on the product, UV exposure, joint movement and how well the joint was prepared. If joints are cracking, shrinking or pulling away, we can inspect them and advise whether they need replacing."),
   ("Can you replace facade sealant without scaffold?", "Usually, yes. Our rope access teams can cut out and replace facade, window and panel joints on multi-level buildings without scaffold or EWPs."),
   ("Do you do fire-rated sealing?", "Yes. We apply fire-rated sealants to penetrations and joints as part of our sealant work."),
  ]),
 dict(slug="height-safety", key="Height safety inspection & certification",
  nav="Height safety & anchors",
  title="Roof Anchor Certification & Height Safety Melbourne | Abseal",
  desc="Roof anchor installation, testing, tagging and 12-monthly recertification across Melbourne and Victoria. Height safety inspections with clear compliance reporting, led by an IRATA Level 3 technician.",
  eyebrow="Height safety · Melbourne & Victoria",
  h1="Height safety &amp; <em>anchor</em> certification",
  lead="Inspection, testing and recertification of roof anchor points and height safety systems — with clear compliance reporting your building manager can act on.",
  img=("anchor-cap29", "Stainless eye anchor with a completed Abseal certification tag showing anchor ID CAP29, 15kN rating and certification date", "45% 42%"),
  body="""
<h2>Anchors you can trust your life to</h2>
<p>The anchors a rope access or maintenance crew hangs off are only as good as the way they were installed and certified. We install, test, tag and recertify roof and facade anchors, and every one is documented.</p>
<ul class="ticks">
  <li><b>Installation</b> — new anchor points installed to suit the building and the work, including top-mount roof anchors installed to the manufacturer's instructions.</li>
  <li><b>Load testing</b> — anchors that require it are pull tested on site with a hydraulic anchor tester and digital gauge, with results recorded against each anchor.</li>
  <li><b>Tagging</b> — each anchor carries an Abseal certification tag with its anchor ID, rating, suitable uses and certification date.</li>
  <li><b>Recertification</b> — inspection and recertification at least every 12 months, logged in your compliance register.</li>
</ul>
<h2>Standards and reporting</h2>
<p>Rope access and fall arrest anchors are certified to AS/NZS ISO 22846.2 and the AS/NZS 1891 series. You get clear reporting on what was inspected, what passed, and anything that needs attention — in a form your building manager or facility manager can act on.</p>
<p>Abseal is led by Managing Director Michael Kostal, an IRATA Level 3 rope access technician.</p>
""",
  gallery=[("svc-height-safety", "Hydraulic anchor pull testing"), ("anchor-tag", "Anchor certification tag"), ("anchor-roof", "Top-mount roof anchor")],
  faq=[
   ("How often do roof anchors need recertifying?", "Anchors should be inspected and recertified at least every 12 months. Our tags show each anchor's ID, rating and certification date, and we keep the records for your compliance register."),
   ("Do you install new anchor points?", "Yes. We install new anchors to suit the building and the work, then test, tag and certify them."),
   ("What's on an Abseal anchor tag?", "The anchor ID, ultimate strength rating, suitable uses (rope access, fall restraint or fall arrest), the certification date and the installer."),
   ("What standards do you certify to?", "Rope access and fall arrest anchors are certified to AS/NZS ISO 22846.2 and the AS/NZS 1891 series."),
  ]),
 dict(slug="waterproofing", key="Waterproofing",
  nav="Waterproofing",
  title="Waterproofing Melbourne — Roofs, Balconies & Facades | Abseal Pty Ltd",
  desc="Waterproofing for Melbourne buildings — roof and balcony membranes including torch-on, planter boxes, joints and penetrations — installed by our in-house crew and accessible by rope access.",
  eyebrow="Waterproofing · Melbourne & Victoria",
  h1="Building <em>waterproofing</em>",
  lead="Membranes, joints and penetrations sealed to keep water out of the building envelope — on roofs, balconies, planter boxes and facades.",
  img=("svc-waterproofing", "Helmeted technician on ropes applying flashing tape and membrane around a new window opening", "40% 14%"),
  body="""
<h2>Keeping water out of the building envelope</h2>
<p>Waterproofing is where a lot of leaks are won or lost. We waterproof roofs, balconies, planter boxes, window openings and facade details, and because our team can work on ropes, we can reach the details that are hard to get to on multi-level buildings.</p>
<ul class="ticks">
  <li><b>Torch-on membranes</b> — APP bitumen sheet membranes installed by our own in-house crew.</li>
  <li><b>Roofs &amp; box gutters</b> — membranes, flashings and penetrations on commercial and residential roofs.</li>
  <li><b>Balconies &amp; planter boxes</b> — a common source of leaks into the units below.</li>
  <li><b>Window openings &amp; hobs</b> — flashing and membrane details around new and existing windows.</li>
  <li><b>Joints &amp; penetrations</b> — sealed so water can't track into the structure.</li>
</ul>
<h2>Waterproofing backed by leak detection</h2>
<p>When waterproofing is part of a leak problem, we don't guess. Our <a href="/leak-detection">leak detection</a> work confirms where water is actually getting in, so the waterproofing goes where it's needed and the problem is fixed for good.</p>
""",
  gallery=[("job-05", "AAMI Park roof works"), ("g-walkways", "Walkway & facade works"), ("job-07", "AAMI Park canopy")],
  faq=[
   ("Do you install torch-on membranes?", "Yes. We install torch-on (APP bitumen sheet) membranes with our own in-house crew."),
   ("My balcony is leaking into the unit below — can you help?", "Yes. Balconies and planter boxes are a common source of leaks. We'll investigate to confirm the source, then quote the right waterproofing repair."),
   ("Can you waterproof details on upper levels without scaffold?", "Often, yes. Our team is rope access certified, so we can reach facade and window details on multi-level buildings without scaffold."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="rope-access", key="Rope access maintenance",
  nav="Rope access maintenance",
  title="Rope Access Building Maintenance Melbourne | Abseal Pty Ltd",
  desc="IRATA-certified rope access building maintenance across Melbourne and Victoria — facade repairs, sealing, glazing and remedial works where scaffold and EWPs can't reach or can't be justified.",
  eyebrow="Rope access · Melbourne & Victoria",
  h1="Rope access building <em>maintenance</em>",
  lead="Where scaffold and EWPs can't reach — or can't be justified — our IRATA-certified rope access teams deliver repairs, remedial works and maintenance safely and efficiently at height.",
  img=("svc-rope-access", "Helmeted technician descending on two ropes over a protected roof edge", "50% 50%"),
  body="""
<h2>Why rope access?</h2>
<p>On tall or hard-to-reach facades, rope access is often quicker to set up, less disruptive to tenants and the street below, and more cost-effective than scaffold or elevated work platforms. We'll always tell you honestly which method suits your job.</p>
<ul class="ticks">
  <li><b>Fast set-up</b> — no scaffold to erect or dismantle, and minimal footprint on the ground.</li>
  <li><b>Less disruption</b> — tenants, shoppers and traffic below are far less affected.</li>
  <li><b>Reaches the hard spots</b> — atriums, skylights, shafts, canopies and complex facades.</li>
  <li><b>Safe and documented</b> — IRATA-certified technicians, a SWMS for every job and certificates of currency on request.</li>
</ul>
<h2>Trade skill on the ropes</h2>
<p>Our technicians are qualified tradesmen first — trained in caulking and waterproofing before they're certified on the ropes. So you get finished work, not just access: <a href="/glass-replacement">glass replacement</a>, <a href="/leak-detection">leak rectification</a>, <a href="/caulking">caulking</a>, <a href="/waterproofing">waterproofing</a>, facade and render repairs, and general building maintenance at height.</p>
""",
  gallery=[("hero-swinburne", "Swinburne University facade"), ("g-latrobe", "La Trobe University"), ("g-shaft", "Shaft works")],
  faq=[
   ("Is rope access safe?", "Yes. Industrial rope access is a highly regulated method with an excellent safety record. Our team is IRATA-certified, the business is led by an IRATA Level 3 technician, and we prepare a SWMS for every job."),
   ("Is rope access cheaper than scaffold?", "On many multi-level jobs it is, because there's no scaffold to hire, erect and dismantle. For some jobs an EWP or scaffold is the better choice — we'll tell you honestly."),
   ("Do you provide SWMS and insurance details?", "Yes. We prepare a Safe Work Method Statement for each job, and certificates of currency are available on request."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
]
SVC_BY_SLUG = {s["slug"]: s for s in SERVICES}

# ---------------------------------------------------------------- shared parts
def header(home=False):
    p = "" if home else "/"
    return f"""<a class="skip" href="#main">Skip to content</a>

<header>
  <div class="wrap nav">
    <a class="brand" href="/">
      <img src="/img/abseal-logo.png" width="480" height="209" alt="Abseal Pty Ltd">
      {SLOGAN_SVG.format(cls="brand-tag")}
    </a>
    <nav class="menu" aria-label="Main">
      <a href="{p}#services">Services</a>
      <a href="/glass-replacement">Glass Replacement</a>
      <a href="/leak-detection">Leak Detection</a>
      <a href="/height-safety">Height Safety</a>
      <a href="{p}#work" class="nav-x">Our Work</a>
      <a href="{p}#about" class="nav-x">About</a>
      <a href="{p}#contact">Contact</a>
    </nav>
    <div class="hdr-actions">
      <a class="icon-btn hdr-email" href="{MAILTO}" aria-label="Email {EMAIL}" title="{EMAIL}">{ICON_MAIL}</a>
      <a class="call-btn" href="tel:0438757622" aria-label="Call {PHONE}"><span class="cb-long">{PHONE}</span><span class="cb-short">Call us</span></a>
      <button class="icon-btn menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
    </div>
  </div>
  <nav class="mnav" id="mnav" aria-label="Mobile">
    <a href="/">Home</a>
""" + "".join(f'    <a href="/{s["slug"]}">{html.escape(s["nav"])}</a>\n' for s in SERVICES) + f"""    <a href="{p}#work">Our work</a>
    <a href="{p}#projects">Projects</a>
    <a href="{p}#about">About</a>
    <a href="{p}#faq">FAQ</a>
    <div class="mnav-cta"><a href="tel:0438757622" style="background:var(--orange);color:#fff">Call</a><a href="{MAILTO}" style="background:var(--ink);color:#fff">Email</a></div>
  </nav>
</header>
"""

def footer(home=False):
    p = "" if home else "/"
    svc_links = "".join(f'          <li><a href="/{s["slug"]}">{html.escape(s["nav"])}</a></li>\n' for s in SERVICES)
    return f"""<footer>
  <div class="wrap">
    <div class="f-grid f-grid-4">
      <div>
        <a class="f-logo" href="/">
          <img src="/img/abseal-logo.png" width="480" height="209" alt="Abseal Pty Ltd" loading="lazy">
          {SLOGAN_SVG.format(cls="")}
        </a>
        <p>Rope access glass replacement, leak detection, caulking, waterproofing and height safety for Victorian buildings since 2010.</p>
      </div>
      <div>
        <h3>Services</h3>
        <ul>
{svc_links}        </ul>
      </div>
      <div>
        <h3>Explore</h3>
        <ul>
          <li><a href="{p}#work">Our work</a></li>
          <li><a href="{p}#projects">Projects</a></li>
          <li><a href="{p}#about">About</a></li>
          <li><a href="{p}#areas">Areas we service</a></li>
          <li><a href="{p}#faq">FAQ</a></li>
          <li><a href="/privacy">Privacy</a></li>
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="tel:0438757622">{PHONE}</a></li>
          <li><a href="{MAILTO}">{EMAIL}</a></li>
          <li>PO Box 9, Boronia VIC 3155</li>
          <li>Servicing all of Victoria</li>
          <li><a href="{p}#contact">Request a quote &rarr;</a></li>
        </ul>
      </div>
    </div>
    <div class="f-base">
      <span>© {datetime.date.today().year} Abseal Pty Ltd · ABN 65 140 317 577</span>
      <span>Obligation-free quotes · Workmanship guaranteed</span>
    </div>
  </div>
</footer>

<nav class="mbar" aria-label="Quick contact">
  <a href="tel:0438757622">{ICON_PHONE}Call</a>
  <a href="{MAILTO}">{ICON_MAIL}Email</a>
  <a class="q" href="{p}#contact">{ICON_QUOTE}Get a quote</a>
</nav>
"""

COMMON_JS = """<script>
(function(){
  var btn = document.getElementById('menuBtn'), nav = document.getElementById('mnav');
  if (!btn || !nav) return;
  btn.addEventListener('click', function(){
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  nav.addEventListener('click', function(e){ if (e.target.tagName === 'A') { nav.classList.remove('open'); btn.setAttribute('aria-expanded','false'); } });
})();
(function(){
  var els = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { els.forEach(function(e){ e.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function(entries){ entries.forEach(function(en){ if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }); }, {rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(e){ io.observe(e); });
})();
(function(){
  var hdr = document.querySelector('header');
  function onScroll(){ hdr.classList.toggle('shrunk', window.scrollY > 40); }
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();
})();
</script>"""

def head(title, desc, path, img, extra_ld):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Abseal Pty Ltd">
<meta property="og:locale" content="en_AU">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F05A1A">
<link rel="icon" type="image/png" href="/img/favicon-64.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css?v=5">
{('<link rel="preload" as="image" href="/img/' + img + '.webp">') if img else ''}
{''.join('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + chr(10) for ld in extra_ld)}</head>
<body>
"""

BUSINESS_REF = {"@id": SITE + "/#business"}

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def img_tag(name, alt, pos="50% 50%", lazy=True, w=None, h=None):
    from PIL import Image
    full = ROOT / "img" / f"{name}.webp"
    W, H = Image.open(full).size
    small = ROOT / "img" / f"{name}-640.webp"
    srcset = f' srcset="/img/{name}-640.webp 640w, /img/{name}.webp {W}w"' if small.exists() else ""
    return (f'<img src="/img/{name}.webp"{srcset} sizes="(max-width:900px) 100vw, 45vw" width="{W}" height="{H}"'
            f'{" loading=\"lazy\"" if lazy else ""} style="object-position:{pos}" alt="{html.escape(alt, quote=True)}">')

def service_page(s):
    path = "/" + s["slug"]
    others = [o for o in SERVICES if o is not s]
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": re.sub("<.*?>", "", html.unescape(s["h1"])),
         "serviceType": s["nav"], "description": s["desc"], "url": SITE + path,
         "provider": BUSINESS_REF | {"@type": "GeneralContractor", "name": "Abseal Pty Ltd", "telephone": PHONE_INTL, "url": SITE + "/"},
         "areaServed": [{"@type": "City", "name": "Melbourne"}, {"@type": "State", "name": "Victoria"}]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": s["nav"], "item": SITE + path}]},
        faq_ld(s["faq"]),
    ]
    img, alt, pos = s["img"]
    gallery = "".join(f'<figure>{img_tag(n, c, "50% 50%")}<figcaption>{html.escape(c)}</figcaption></figure>' for n, c in s["gallery"])
    faq = "".join(f'      <details class="rv"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>\n' for q, a in s["faq"])
    side_links = "".join(f'<li><a href="/{o["slug"]}">{html.escape(o["nav"])}</a></li>' for o in others)
    quote_link = f"/?service={s['slug']}#contact"
    return head(s["title"], s["desc"], path, img, ld) + header() + f"""
<main id="main">
<div class="p-hero">
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span>{html.escape(s["nav"])}</nav>
      <p class="eyebrow">{s["eyebrow"]}</p>
      <h1>{s["h1"]}</h1>
      <p class="lead">{s["lead"]}</p>
      <div class="hero-ctas">
        <a class="btn btn-orange" href="{quote_link}">Get an obligation-free quote</a>
        <a class="btn btn-ghost" href="tel:0438757622">Call {PHONE}</a>
      </div>
    </div>
    <div class="p-hero-img">{img_tag(img, alt, pos, lazy=False)}</div>
  </div>
</div>

<section class="p-body">
  <div class="wrap">
    <div class="prose">
{s["body"]}
      <h2>Recent work</h2>
      <div class="p-gallery">{gallery}</div>
    </div>
    <aside class="side">
      <div class="side-cta">
        <h3>Get a quote</h3>
        <p>Tell us about the building and the problem. Photos help. Quotes are obligation-free.</p>
        <a class="btn btn-orange" href="{quote_link}">Request a quote</a>
        <a class="side-line" href="tel:0438757622">{ICON_PHONE}{PHONE}</a>
        <a class="side-line" href="{MAILTO}">{ICON_MAIL}{EMAIL}</a>
      </div>
      <div class="side-list">
        <h3>Other services</h3>
        <ul>{side_links}</ul>
      </div>
    </aside>
  </div>
</section>

<section class="why">
  <div class="wrap">
    <div class="sec-head rv">
      <div class="tick" aria-hidden="true"></div>
      <h2>Why Abseal</h2>
    </div>
    <div class="why-grid">
      <div class="why-card rv"><b>Trade-qualified on the ropes</b><span>Caulking and waterproofing training comes before rope access certification.</span></div>
      <div class="why-card rv"><b>Since 2010</b><span>Over fifteen years working on Victorian buildings, including some of its most significant.</span></div>
      <div class="why-card rv"><b>Trusted partner</b><span>Working with leading Melbourne glass replacement and strata companies.</span></div>
      <div class="why-card rv"><b>Guaranteed</b><span>Obligation-free quotes, and we guarantee our work and workmanship.</span></div>
    </div>
  </div>
</section>

<section class="faq">
  <div class="wrap">
    <div class="sec-head rv">
      <div class="tick" aria-hidden="true"></div>
      <h2>Common questions</h2>
    </div>
    <div class="faq-list">
{faq}    </div>
  </div>
</section>

<section class="areas">
  <div class="wrap">
    <div class="sec-head rv" style="margin-bottom:24px">
      <div class="tick" aria-hidden="true"></div>
      <h2>Areas we service</h2>
      <p>{AREA_SENTENCE}</p>
    </div>
    <div class="area-list">{''.join(f'<span>{a}</span>' for a in AREAS)}</div>
  </div>
</section>

<div class="cta-band">
  <div class="wrap">
    <div>
      <h2>Talk to Abseal</h2>
      <p>Call, email or send us photos — we'll come back with a clear scope and price.</p>
    </div>
    <div class="btns">
      <a class="btn btn-dark" href="tel:0438757622">Call {PHONE}</a>
      <a class="btn btn-white" href="{quote_link}">Request a quote</a>
    </div>
  </div>
</div>
</main>

""" + footer() + COMMON_JS + "\n</body>\n</html>\n"

def privacy_page():
    body = f"""
<main id="main">
<div class="p-hero"><div class="wrap" style="grid-template-columns:1fr">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span>Privacy</nav>
    <h1>Privacy</h1>
    <p class="lead">How Abseal Pty Ltd handles the information you send us through this website.</p>
  </div>
</div></div>
<section><div class="wrap legal">
  <h2>What we collect</h2>
  <p>When you send an enquiry through our website form, we collect the details you enter: your name, company or owners corporation, phone number, email address, property address, the service you're interested in, a preferred inspection date, your message and any photo you attach. If you call or email us, we receive the details you choose to share.</p>
  <h2>Why we collect it</h2>
  <p>We use this information only to respond to your enquiry, inspect the property, prepare a quote and carry out and document any work you engage us for.</p>
  <h2>How it's handled</h2>
  <ul>
    <li>Website enquiries are delivered to our office email by FormSubmit, a form-to-email service.</li>
    <li>We don't sell your information or use it for unrelated marketing.</li>
    <li>We only share it where needed to do the job (for example with the building manager or contractor you've asked us to work with) or where required by law.</li>
    <li>We keep records for as long as we need them for the work, our records and our legal obligations.</li>
  </ul>
  <h2>Website</h2>
  <p>This website doesn't use advertising or tracking cookies. Our web host may keep standard server logs, such as IP addresses and pages visited, for security and performance.</p>
  <h2>Access, correction and questions</h2>
  <p>To ask what information we hold about you, correct it, or ask us to delete it, contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:0438757622">{PHONE}</a>.</p>
  <p>Abseal Pty Ltd · ABN 65 140 317 577 · PO Box 9, Boronia VIC 3155</p>
</div></section>
</main>

"""
    return head("Privacy | Abseal Pty Ltd", "How Abseal Pty Ltd handles information sent through abseal.com.au.", "/privacy", None, []) + header() + body + footer() + COMMON_JS + "\n</body>\n</html>\n"

def sitemap():
    urls = [("/", "1.0")] + [("/" + s["slug"], "0.9") for s in SERVICES] + [("/privacy", "0.3")]
    rows = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'

def llms():
    lines = ["# Abseal Pty Ltd", "",
             "> Victorian rope access company (est. 2010, based in Boronia VIC) specialising in glass replacement and leak detection, plus caulking and sealants, waterproofing and height safety anchor inspection and certification. Partners with leading Melbourne glass replacement and strata companies. Services Melbourne and all of Victoria.",
             "", f"Phone: {PHONE} · Email: {EMAIL} · ABN 65 140 317 577", "", "## Services", ""]
    lines += [f"- [{s['nav']}]({SITE}/{s['slug']}): {s['desc']}" for s in SERVICES]
    lines += ["", "## Company", "", f"- [Home]({SITE}/): overview, projects, FAQ and enquiry form", f"- [Privacy]({SITE}/privacy)", ""]
    return "\n".join(lines)

def main():
    for s in SERVICES:
        (ROOT / f"{s['slug']}.html").write_text(service_page(s))
    (ROOT / "privacy.html").write_text(privacy_page())
    (ROOT / "sitemap.xml").write_text(sitemap())
    (ROOT / "llms.txt").write_text(llms())
    # shared header + footer into the home page
    idx = (ROOT / "index.html").read_text()
    idx = re.sub(r"<footer>.*?</nav>\n", footer(home=True), idx, count=1, flags=re.S)
    idx = re.sub(r'<a class="skip".*?</header>\n', header(home=True), idx, count=1, flags=re.S)
    (ROOT / "index.html").write_text(idx)
    print("built", len(SERVICES), "service pages + privacy, sitemap, llms.txt")

if __name__ == "__main__":
    main()
