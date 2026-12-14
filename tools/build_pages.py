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
  title="Window Glass Replacement Melbourne — High-Rise & Commercial | Abseal",
  desc="Window glass replacement in Melbourne for apartments, offices and commercial buildings. Cracked panes, failed double glazed units and curtain wall glass replaced by rope access, without scaffold.",
  eyebrow="Window glass replacement · Melbourne & Victoria",
  h1="Window <em>glass</em> replacement, Melbourne",
  lead="Glass replacement is core work for Abseal. We partner with some of Melbourne's leading glass replacement companies, supplying trade-qualified rope access crews to replace glass on facades, curtain walls, atriums and skylights — without the cost and disruption of scaffold or EWPs.",
  img=("svc-glazing", "Two helmeted Abseal technicians working on a glazed curtain wall high above a busy intersection", "35% 60%"),
  body="""
<h2>Replacing window glass on multi-level buildings</h2>
<p>A cracked pane, a fogged double glazed unit or a broken window on the fifth floor all need replacing the same way: someone has to safely get to the outside of the glass. That's what we do. We replace window glass on apartments, offices, shopping centres and commercial buildings across Melbourne, working with leading glass replacement companies who supply and cut the glass.</p>
<ul class="ticks">
  <li><b>Cracked or broken panes</b>: made safe, then replaced with the right glass for the frame.</li>
  <li><b>Failed double glazed units</b>: fogged or moisture-filled units (IGUs) swapped out and resealed.</li>
  <li><b>Apartment windows</b>: for owners, tenants and strata managers, with photos and a clear scope.</li>
  <li><b>Shopfronts, offices and atriums</b>: including after-hours work where the site needs it.</li>
</ul>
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
  gallery=[("job-04", "Broken glass make-safe: safety film applied to hold the glass together"), ("job-12", "Curtain wall works"), ("g-triangles", "NAB building, Docklands")],
  faq=[
   ("How much does window glass replacement cost?", "It depends mostly on getting to the glass. The size and type of glass (single, laminated, toughened or a double glazed unit), the frame and glazing system, how high it is and how the site can be accessed all change the price. We quote each job after seeing it, and quotes are obligation-free."),
   ("Do you replace double glazed units?", "Yes. Working with our glass replacement partners, we replace fogged or failed double glazed units (IGUs) and reseal them properly, including on upper levels by rope access."),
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
<h2>Leak rectification that stops the leak for good</h2>
<p>Patching where the water shows up rarely stops a leak. Rectification means fixing the actual point of entry with the right product and method for that detail, whether that's a failed sealant joint, a perished gasket, a flashing or a membrane. That's how we stop leaks that have come back after other repairs.</p>
<h2>Where leaks usually come from</h2>
<ul class="ticks">
  <li>Windows, glazing seals and gaskets</li>
  <li><a href="/curtain-wall-leak-repairs">Curtain wall</a> joints and facade panels</li>
  <li>Skylights, <a href="/atrium-leak-repairs">atriums and glazed roofs</a></li>
  <li>Roof penetrations, flashings and box gutters</li>
  <li>Balconies, planter boxes and membranes</li>
  <li>Expansion and movement joints</li>
</ul>
<p>Because so many leaks start at the glazing, our <a href="/glass-replacement">glass replacement</a> experience is a big part of finding the true source — and of making sure the fix lasts.</p>
<h2>Specific leak problems</h2>
<p>More on the leaks we fix most often: <a href="/window-leak-repairs">window leaks</a>, <a href="/curtain-wall-leak-repairs">curtain wall leaks</a>, <a href="/roof-leak-repairs">roof leaks</a>, <a href="/gutter-leak-repairs">box gutter leaks</a>, <a href="/skylight-leak-repairs">skylight and atrium leaks</a> and <a href="/balcony-leak-repairs">balcony leaks</a>. Or read our guide, <a href="/guides/why-is-my-window-leaking">why is my window leaking?</a></p>
<p>Need findings in writing first? See <a href="/water-ingress-investigation">water ingress investigations</a>. Managing a retail centre? See <a href="/shopping-centre-leak-repairs">shopping centre leak repairs</a>.</p>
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
<p>Builder or fit-out contractor? See <a href="/internal-caulking">internal &amp; finishing caulking</a>.</p>
<p>More on specific caulking work: <a href="/high-rise-window-caulking">high-rise window caulking</a>, <a href="/expansion-joint-sealing">expansion joint sealing</a> and <a href="/precast-panel-caulking">precast &amp; tilt panel caulking</a>.</p>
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
  desc="Roof anchor installation, upgrades, static lines, testing, tagging and 12-monthly recertification across Melbourne and Victoria. Old non-compliant anchors replaced and height safety systems certified by IRATA-certified technicians.",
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
<h2>Upgrading old anchors and installing static lines</h2>
<p>Many older buildings still have anchor points that are defunct, damaged or no longer compliant. We remove them, patch and seal the roof sheeting so the old fixing points can't leak, and install new compliant anchors in the right positions for the work the roof needs.</p>
<ul class="ticks">
  <li><b>Anchor upgrades</b> — defunct or non-compliant anchors removed and replaced with new compliant anchors, then tested, tagged and certified.</li>
  <li><b>Roof made watertight</b> — old fixing points patched and sealed as part of the job, because we're leak specialists as well.</li>
  <li><b>Static lines</b> — new horizontal static line (lifeline) systems installed along roofs, so workers can stay connected while they move. More on <a href="/static-line-installation">static line installation</a>.</li>
  <li><b>Documented</b> — every new anchor and static line is recorded in your height safety and compliance register.</li>
</ul>
<h2>Standards and reporting</h2>
<p>Rope access and fall arrest anchors are certified to AS/NZS ISO 22846.2 and the AS/NZS 1891 series. You get clear reporting on what was inspected, what passed, and anything that needs attention — in a form your building manager or facility manager can act on.</p>
<p>See it in practice: new anchors installed, tested and certified for contractors at <a href="/projects/northland-shopping-centre">Northland Shopping Centre</a>. More on <a href="/anchor-point-installation">anchor point installation</a>.</p>
<p>Building or facility manager? Read our guides: <a href="/guides/roof-anchor-inspection">how often do roof anchors need inspecting?</a> and <a href="/guides/roof-anchor-certification-cost">how much does roof anchor certification cost?</a></p>
""",
  gallery=[("hs-staticline-install", "New static line install: fitting the end anchor"),
           ("hs-staticline-anchor", "New static line install: intermediate anchor"),
           ("hs-staticline-roof", "New static line install: completed line across the roof"),
           ("hs-anchor-upgrade", "Defunct anchor removed and sealed, new compliant anchor installed"),
           ("hs-anchor-upgrade-2", "Old anchor point removed and sealed beside its new compliant replacement"),
           ("hs-anchor-new", "New compliant roof anchor on a multi-level building"),
           ("svc-height-safety", "Hydraulic anchor pull testing"), ("anchor-tag", "Anchor certification tag"), ("anchor-roof", "Top-mount roof anchor")],
  faq=[
   ("How often do roof anchors need recertifying?", "Anchors should be inspected and recertified at least every 12 months. Our tags show each anchor's ID, rating and certification date, and we keep the records for your compliance register."),
   ("Do you install new anchor points?", "Yes. We install new anchors to suit the building and the work, then test, tag and certify them."),
   ("Can you replace old or non-compliant anchors?", "Yes. We remove defunct or non-compliant anchors, patch and seal the roof where they were, and install new compliant anchors that are tested, tagged and certified."),
   ("Do you install static lines?", "Yes. We install horizontal static line (lifeline) systems on roofs, along with the anchors and fittings they need, and certify them."),
   ("What's on an Abseal anchor tag?", "The anchor ID, ultimate strength rating, suitable uses (rope access, fall restraint or fall arrest), the certification date and the installer."),
   ("What standards do you certify to?", "Rope access and fall arrest anchors are certified to AS/NZS ISO 22846.2 and the AS/NZS 1891 series."),
  ]),
 dict(slug="waterproofing", key="Waterproofing",
  nav="Waterproofing",
  title="Waterproofers Melbourne — Balconies, Roofs & Box Gutters | Abseal",
  desc="Melbourne waterproofers for apartments, strata and commercial buildings. Balcony, roof, box gutter and planter box waterproofing, including torch-on membranes installed by our own crew.",
  eyebrow="Waterproofing · Melbourne & Victoria",
  h1="Melbourne <em>waterproofers</em> for multi-level buildings",
  lead="Membranes, joints and penetrations sealed to keep water out of the building envelope — on roofs, balconies, planter boxes and facades.",
  img=("svc-waterproofing", "Helmeted technician on ropes applying flashing tape and membrane around a new window opening", "40% 14%"),
  body="""
<h2>Waterproofing contractors for strata and commercial buildings</h2>
<p>Abseal is a Melbourne waterproofing contractor for apartment buildings, owners corporations, commercial and industrial sites. Our own in-house crew does the work, from torch-on roof membranes to balcony and planter box repairs. Because we're also leak detection specialists, we confirm where the water is getting in before we waterproof anything.</p>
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
<p>Related: <a href="/balcony-leak-repairs">balcony leak repairs</a>, <a href="/gutter-leak-repairs">box gutter leak repairs</a> and <a href="/roof-leak-repairs">roof leak repairs</a>.</p>
<p>Flat roof or podium? See <a href="/torch-on-membrane-waterproofing">torch-on membrane waterproofing</a>, installed by our own crew.</p>
""",
  gallery=[("job-05", "AAMI Park roof works"), ("g-walkways", "Walkway & facade works"), ("job-07", "AAMI Park canopy")],
  faq=[
   ("What does a waterproofer do?", "A waterproofer installs and repairs the membranes, flashings and sealed joints that stop water getting into a building, on roofs, balconies, planter boxes, box gutters, wet areas and around windows. We specialise in the external building envelope of multi-level, strata and commercial buildings."),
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
<p>More on what we do on ropes: <a href="/abseiling-building-maintenance">abseiling &amp; building maintenance</a> and <a href="/facade-repairs">facade repairs</a>.</p>
""",
  gallery=[("hero-swinburne", "Swinburne University facade"), ("ra-glass-twins", "Two technicians sealing a glass facade", "50% 45%", "Two Abseal technicians on ropes caulking a glass facade, reflected in the glass"),
           ("ra-acu", "ACU", "50% 45%", "Abseal technician abseiling the facade of an Australian Catholic University building"),
           ("ra-curved-roof", "Working on a curved metal roof", "60% 50%", "Abseal technician on ropes on a curved metal roof with the Melbourne skyline behind"),
           ("g-latrobe", "La Trobe University"), ("g-shaft", "Stripping formwork and clearing a riser shaft")],
  faq=[
   ("Is rope access safe?", "Yes. Industrial rope access is a highly regulated method with an excellent safety record. Our team is IRATA-certified, and we prepare a SWMS for every job."),
   ("Is rope access cheaper than scaffold?", "On many multi-level jobs it is, because there's no scaffold to hire, erect and dismantle. For some jobs an EWP or scaffold is the better choice — we'll tell you honestly."),
   ("Do you provide SWMS and insurance details?", "Yes. We prepare a Safe Work Method Statement for each job, and certificates of currency are available on request."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
]
SVC_BY_SLUG = {s["slug"]: s for s in SERVICES}

# ---------------------------------------------------------------- targeted problem pages
TOPICS = [
 dict(slug="window-leak-repairs", parent="leak-detection", nav="Window leak repairs",
  title="Window Leak Repairs Melbourne — High-Rise Apartments & Commercial | Abseal",
  desc="High-rise apartment and commercial window leaks fixed at the source across Melbourne. Abseal finds why water is getting past the glazing, then reseals, repairs or replaces by rope access, with no scaffold.",
  eyebrow="High-rise &amp; apartment window leaks · Melbourne",
  h1="Apartment &amp; high-rise window leak <em>repairs</em>",
  lead="Water coming in around a window is one of the most common leaks we fix in apartment and commercial buildings, and one of the most commonly misdiagnosed. We find out exactly why it's leaking, then fix it properly, inside and out, from any floor.",
  img=("job-12", "Abseal technicians on ropes working on a curtain wall", "50% 40%"),
  body="""
<h2>Why windows leak</h2>
<ul class="ticks">
  <li><b>Failed perimeter sealant</b> — the joint between the window frame and the building has cracked, shrunk or pulled away.</li>
  <li><b>Glazing seals and gaskets</b> — perished or shrunken seals around the glass itself.</li>
  <li><b>Frame joints</b> — leaking mitres and joints in the window frame.</li>
  <li><b>Sill and hob details</b> — flashings and waterproofing below the window that were never right, or have failed.</li>
  <li><b>Blocked drainage</b> — weep holes and drainage paths that can't do their job.</li>
  <li><b>Something above</b> — water entering higher up and showing at the window.</li>
</ul>
<h2>How we fix them</h2>
<p>We inspect the window from inside and, by rope access, from outside — without scaffold. Once we've confirmed the cause, we carry out the right repair: cutting out and replacing failed sealant, resealing glazing, repairing hobs and flashings, or arranging <a href="/glass-replacement">glass replacement</a> where the unit itself has failed. We guarantee our work and workmanship.</p>
<p>For apartment buildings, we can report back to the strata manager with photos and a clear scope, so the owners corporation can approve the work with confidence. Not sure whether the owner or the owners corporation is responsible? Read <a href="/guides/leaking-apartment-window-who-pays">leaking apartment window: who pays?</a></p>
<p>Leaks in glazed facades on office and commercial towers are covered on our <a href="/curtain-wall-leak-repairs">curtain wall leak repairs</a> page.</p>
""",
  gallery=[("job-08", "Inner-city facade sealing"), ("job-10", "CBD facade repairs"), ("g-triangles", "NAB building, Docklands")],
  faq=[
   ("Can you fix a leaking window on a high-rise apartment?", "Yes. Our rope access teams reach windows on multi-level buildings from outside, without scaffold, to inspect and fix the source of the leak."),
   ("Will resealing the window fix the leak?", "Sometimes — but not always. If the water is coming through a failed hob, flashing or from higher up the building, resealing alone won't fix it. That's why we confirm the cause before we quote."),
   ("Who pays for a leaking window in an apartment?", "It depends on whether the window is lot property or common property under the owners corporation's rules. Your strata manager can confirm; we can provide findings and photos to help."),
   ("Do you guarantee window leak repairs?", "We guarantee our work and workmanship on every repair we carry out."),
  ]),
 dict(slug="skylight-leak-repairs", parent="leak-detection", nav="Skylight leak repairs",
  title="Skylight Repairs Melbourne — Leaks, Seals & Glass | Abseal Pty Ltd",
  desc="Skylight repairs across Melbourne: leaking skylights, failed seals, flashings and cracked glass fixed on shopping centres, offices and apartment buildings, with rope access over glazed roofs.",
  eyebrow="Skylight repairs · Melbourne & Victoria",
  h1="Skylight <em>repairs</em> &amp; leak fixes",
  lead="Skylights, atriums and glazed roofs take the full force of the weather — and when they leak, the water lands somewhere very visible. We find the failed seal or flashing and fix it properly.",
  img=("svc-leaks", "Abseal technician working on a large glazed dome skylight on a shopping centre roof", "40% 55%"),
  body="""
<h2>Skylight repairs for commercial and apartment buildings</h2>
<p>We repair skylights, atriums and glazed roofs across Melbourne: shopping centre malls, office lobbies, apartment buildings and travelator roofs. Most skylight repairs we're called to are leaks, but we also replace cracked glass, perished seals and damaged flashings, and recaulk skylights that have been patched too many times.</p>
<h2>Glazed roofs need specialist access</h2>
<p>Skylights over shopping centre malls, travelators, atriums and lobbies are often impossible to reach safely without rope access. Our team works over and around glazed roofs every week — including night works when the space below has to stay open during the day.</p>
<h2>What we fix</h2>
<ul class="ticks">
  <li><b>Recaulking</b> — cutting out failed sealant on glazing bars, caps and perimeter joints and resealing with the right product.</li>
  <li><b>Glazing seals</b> — replacing perished seals and gaskets around skylight glazing.</li>
  <li><b>Flashings &amp; upstands</b> — the junction between the skylight and the roof, a very common source of leaks.</li>
  <li><b>Box gutters</b> — gutters around skylights that overflow or leak into the ceiling.</li>
  <li><b>Cracked glass</b> — <a href="/glass-replacement">glass replacement</a> where a unit has failed.</li>
</ul>
<h2>Safe access, documented</h2>
<p>See it in practice: our <a href="/projects/gilson-college">Gilson College glass atrium</a> and <a href="/projects/northland-shopping-centre">Northland Shopping Centre glass dome</a> case studies, or our page on <a href="/atrium-leak-repairs">glass atrium and glass roof leaks</a>.</p>
<p>Where a skylight needs anchors for safe access, we can install, test and certify them — see <a href="/height-safety">height safety &amp; anchor certification</a>. Every job comes with a SWMS and clear reporting.</p>
""",
  gallery=[("chad-barrel", "Chadstone: barrel-vault skylight leak repairs", "50% 42%", "Abseal technician resealing a curved barrel-vault skylight at Chadstone Shopping Centre"),
           ("chad-recaulk", "Chadstone: skylight recaulking", "50% 45%", "Two Abseal technicians recaulking a sloped skylight at Chadstone Shopping Centre"),
           ("chad-caulk-bar", "Chadstone: glazing bar re-seal", "50% 35%", "Fresh sealant being run along a skylight glazing bar at Chadstone"),
           ("job-03", "Melbourne Central tower atrium: night works"), ("job-07", "AAMI Park canopy"), ("job-05", "AAMI Park roof works")],
  faq=[
   ("How much does skylight repair cost?", "It depends on what's failed and how hard the skylight is to reach. Resealing a few joints costs far less than replacing glazing or rebuilding flashings, and access over a large glazed roof is a big part of the price. We inspect first and give an obligation-free quote."),
   ("Can you repair a skylight while the shopping centre stays open?", "Often, yes. We can plan the work around trading hours, including night works where the area below needs to stay open during the day."),
   ("Why does our skylight keep leaking after it's been resealed?", "Usually because the real source wasn't the sealant — it may be a flashing, upstand, box gutter or a failed glazing seal. We confirm the cause before we quote."),
   ("Do you need anchors to work on a skylight?", "Safe access over a glazed roof needs suitable anchor points. If they're missing or out of certification, we can install, test and certify them."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="balcony-leak-repairs", parent="waterproofing", nav="Balcony leak repairs",
  title="Balcony Leak Repairs & Waterproofing Melbourne | Abseal Pty Ltd",
  desc="Balcony and planter box leaks into the apartment below, found and fixed. Abseal investigates the source, then repairs membranes, hobs, joints and drainage — with rope access for upper levels.",
  eyebrow="Balcony leaks · Melbourne & Victoria",
  h1="Balcony leak <em>repairs</em>",
  lead="A leaking balcony usually shows up as a stain or drip in the apartment below. We trace it to the source — membrane, drainage, door sill or joint — and fix it so it stays fixed.",
  img=("svc-waterproofing", "Helmeted technician on ropes applying flashing tape and membrane around an opening", "40% 14%"),
  body="""
<h2>Common causes of balcony leaks</h2>
<ul class="ticks">
  <li><b>Failed or missing membrane</b> under tiles or coatings.</li>
  <li><b>Door sills and hobs</b> — water getting under sliding doors into the unit.</li>
  <li><b>Drainage</b> — blocked or poorly detailed floor wastes and overflows.</li>
  <li><b>Planter boxes</b> — a frequent source of leaks into the units and car parks below.</li>
  <li><b>Balustrade fixings, joints and penetrations</b> that let water track into the slab.</li>
</ul>
<h2>Investigate first, then waterproof</h2>
<p>We start by confirming where the water is actually getting in, so you're not paying to re-waterproof a balcony that wasn't the problem. Then we carry out the right repair — from resealing joints and penetrations to new membranes, including torch-on membranes installed by our own crew.</p>
<p>Because our team is rope access certified, we can reach balcony edges, slab edges and facade details on upper levels without scaffold.</p>
""",
  gallery=[("g-walkways", "Walkway & facade works"), ("job-02", "Hampton Quarter"), ("g-colour-block", "Kubix Apartments: composite panel install & caulking")],
  faq=[
   ("Water is coming through my ceiling from the balcony above — what now?", "Tell your strata manager and get the source investigated. We can inspect, confirm where the water is entering and provide findings and a scope for the repair."),
   ("Do you have to remove all the tiles?", "Not always. Depending on the cause, some leaks can be fixed at the sill, drainage or joints. Where the membrane has failed, a full rebuild may be needed — we'll explain the options."),
   ("Do you install torch-on membranes?", "Yes. We install torch-on (APP bitumen sheet) membranes with our own in-house crew."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="gutter-leak-repairs", parent="waterproofing", nav="Box gutter leak repairs",
  title="Box Gutter & Gutter Leak Repairs Melbourne | Abseal Pty Ltd",
  desc="Leaking box gutters and gutters on commercial, strata and multi-level buildings repaired across Melbourne: joints, linings, sumps and overflows fixed or replaced, with rope access where needed.",
  eyebrow="Gutter leaks · Melbourne & Victoria",
  h1="Box gutter &amp; gutter <em>leak</em> repairs",
  lead="When a box gutter leaks, the water usually ends up inside the building, in ceilings, walls and tenancies. We find where it's getting out of the gutter and fix it properly, or replace the gutter if it's past repair.",
  img=("stk-gutter-after", "New box gutter and capping flashing installed by rope access beside a glass atrium roof at 541 St Kilda Rd, Melbourne", "50% 62%"),
  body="""
<h2>Why box gutters leak</h2>
<ul class="ticks">
  <li><b>Failed joints and laps</b>: sealant and rivets at gutter joints break down with movement and heat.</li>
  <li><b>Rust and pinholes</b>: steel gutters that hold water corrode from the inside.</li>
  <li><b>Sumps and outlets</b>: poorly sealed rainwater heads, sumps and downpipe outlets.</li>
  <li><b>No overflow, or a blocked one</b>: in a heavy storm the gutter fills and spills back into the building.</li>
  <li><b>Flashings and cappings</b>: where the gutter meets walls, parapets and skylights.</li>
  <li><b>Debris</b>: leaves and silt that hold water against joints.</li>
</ul>
<h2>Repair or replace</h2>
<p>Many gutter leaks can be fixed by cutting out and resealing joints, sealing sumps and outlets, or lining the gutter with a membrane. Where a gutter has rusted through or was never built to cope, we remove it and install a new one. We'll tell you which makes sense and why, with photos.</p>
<h2>Gutters that are hard to get to</h2>
<p>Box gutters often sit between roofs, behind parapets or over glass canopies and footpaths. Our rope access teams can reach them without scaffold, including removing and replacing gutters above glazed canopies. We provide a SWMS for every job and can install and certify anchors where there are none. See <a href="/height-safety">height safety &amp; anchors</a>.</p>
<h2>Case study: box gutter replacement over a glass roof, 541 St Kilda Rd</h2>
<p>At 541 St Kilda Rd, Melbourne, a long box gutter runs between the building wall and a glazed atrium roof. It was full of silt and debris, holding water against its joints, and the steel outlet had rusted through. Getting a scaffold over the glass wasn't practical, so our team did the job on ropes.</p>
<ul class="ticks">
  <li><b>Out with the old</b>: we cleared the debris and removed the corroded gutter and outlet, working from anchors without loading the glass.</li>
  <li><b>New gutter and outlet</b>: a new box gutter was installed and the new outlet sealed in.</li>
  <li><b>Joints and flashings</b>: every lap and joint sealed, and a new capping flashing fixed and sealed to the wall.</li>
</ul>
<p>The photos below show the gutter before, the rust we found, and the finished work. Read the <a href="/projects/541-st-kilda-rd">full 541 St Kilda Rd case study</a>, including the atrium glazing we recaulked and the new stainless steel gutter.</p>
<p>Related: <a href="/roof-leak-repairs">roof leak repairs</a>, <a href="/skylight-leak-repairs">skylight repairs</a> and <a href="/waterproofing">waterproofing</a>.</p>
""",
  gallery=[("stk-gutter-before", "Before: gutter full of debris", "50% 60%"),
           ("stk-gutter-rust", "Rusted-out old outlet", "50% 45%"),
           ("stk-gutter-ropes", "After: new gutter, on ropes", "50% 55%"),
           ("stk-gutter-after", "After: the finished gutter run", "50% 60%"),
           ("stk-gutter-outlet", "New outlet and corner, sealed", "45% 50%"),
           ("stk-gutter-joint", "Gutter joint lapped and sealed", "50% 55%")],
  faq=[
   ("Why does our box gutter only leak in heavy rain?", "Often because the gutter, sump or outlet can't handle the volume. The water rises above the joints or spills over the back of the gutter into the building. An overflow, or a larger outlet, may be part of the fix."),
   ("Can a leaking box gutter be repaired or does it need replacing?", "Many can be repaired by resealing joints and outlets or lining the gutter. If it has rusted through or is undersized, replacement is usually the better long-term fix. We'll show you what we find."),
   ("Can you work on a box gutter above a glass canopy?", "Yes. We use rope access to reach gutters over canopies, footpaths and atriums without scaffold, with a SWMS for every job."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="roof-leak-repairs", parent="leak-detection", nav="Roof leak repairs",
  title="Roof Leak Repairs Melbourne — Commercial & Strata Buildings | Abseal",
  desc="Roof leak repairs for Melbourne apartment, strata and commercial buildings. We find the true source (penetrations, flashings, box gutters, skylights or membranes), fix it and guarantee the work.",
  eyebrow="Roof leaks · Melbourne & Victoria",
  h1="Roof leak <em>repairs</em>",
  lead="On a large or multi-level roof, the hard part is finding exactly where the water gets in. We trace it to the source, fix it properly and guarantee the work, so you're not calling someone back after the next storm.",
  img=("job-05", "Abseal crew carrying out roof works on a large stadium roof", "50% 50%"),
  body="""
<h2>Where roof leaks usually start</h2>
<ul class="ticks">
  <li><b>Penetrations</b>: plant, vents, pipes and conduits through the roof.</li>
  <li><b>Flashings and cappings</b>: at walls, parapets, upstands and ridges.</li>
  <li><b>Box gutters and sumps</b>: see <a href="/gutter-leak-repairs">box gutter leak repairs</a>.</li>
  <li><b>Skylights and glazed roofs</b>: see <a href="/skylight-leak-repairs">skylight repairs</a>.</li>
  <li><b>Membrane roofs</b>: failed laps, blisters and damaged membranes on flat roofs.</li>
  <li><b>Sheet laps and fixings</b>: on metal roofs, especially at low pitches.</li>
</ul>
<h2>Find it, then fix it</h2>
<p>Water travels along roof sheets, purlins and slabs before it shows up inside, so a stain in the ceiling is rarely under the leak. We inspect the roof and the inside, test where needed to confirm the entry point, then quote the repair. That might be resealing, new flashings, a gutter repair or a new <a href="/waterproofing">torch-on membrane</a> installed by our own crew.</p>
<h2>Built for strata and commercial buildings</h2>
<p>We work on apartment buildings, shopping centres, offices and industrial roofs. Strata and building managers get clear findings with photos and a written scope. Where roof access needs anchors, we can install, test and certify them.</p>
<p>Wondering about price? Read our guide: <a href="/guides/roof-leak-repair-cost">roof leak repair cost in Melbourne</a>.</p>
""",
  gallery=[("job-07", "AAMI Park canopy"), ("svc-leaks", "Glazed roof leak works"), ("anchor-roof", "Top-mount roof anchor")],
  faq=[
   ("Why can't anyone find our roof leak?", "Because water rarely comes in where it shows. It runs along sheets, purlins and slabs first. We investigate the roof and the inside, and test to confirm the entry point before quoting."),
   ("Do you fix roof leaks on apartment buildings?", "Yes. We fix roof leaks on strata, apartment and commercial buildings, including roofs that need rope access or anchors to reach safely."),
   ("Do you guarantee roof leak repairs?", "We guarantee our work and workmanship on every repair we carry out."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="curtain-wall-leak-repairs", parent="leak-detection", nav="Curtain wall leak repairs",
  title="Curtain Wall Leak Repairs Melbourne — Glazed Facades | Abseal",
  desc="Leaking curtain walls and glazed facades on Melbourne office and apartment towers. Failed weather seals, pressure plates, gaskets, stack joints and drainage found and fixed by rope access, without scaffold.",
  eyebrow="Curtain wall leaks · Melbourne & Victoria",
  h1="Curtain wall leak <em>repairs</em>",
  lead="A curtain wall is a drained, engineered system. When one leaks, the answer is rarely a bead of silicone over the top. We work out which part of the system has failed, fix that part, and do it on ropes without scaffold.",
  img=("job-12", "Abseal technicians on ropes working on a glazed curtain wall", "50% 40%"),
  body="""
<h2>How curtain walls leak</h2>
<ul class="ticks">
  <li><b>Weather seals</b>: the external silicone joints between glass and frame, or between units, have lost adhesion, cracked or weathered.</li>
  <li><b>Pressure plates and cover caps</b>: loose fixings or tired gaskets under the plate let wind-driven rain past the outer seal.</li>
  <li><b>Glazing gaskets</b>: wedge and backing gaskets shrink with age and pull back from the corners.</li>
  <li><b>Stack and splice joints</b>: the movement joints between floors and between frame sections take the most movement and fail first.</li>
  <li><b>Drainage and weep paths</b>: blocked, or sealed over by an earlier "repair", so water can't get back out.</li>
  <li><b>Interfaces</b>: where the curtain wall meets slab edges, spandrels, roofs, cladding and louvres.</li>
</ul>
<h2>Why sealing over the top often makes it worse</h2>
<p>Most curtain walls are designed to let a little water into the frame and drain it straight back out. Running silicone across weep holes or drainage paths traps that water in the frame, and it ends up inside the building instead. That's why a curtain wall that's been "resealed" can leak worse than before. We trace the leak to the component that's failed and repair it in a way that suits the system.</p>
<h2>How we fix them</h2>
<p>We inspect from inside and, by rope access, from outside the facade, and test where needed to confirm the entry point before we quote. Depending on what we find, the repair may be cutting out and replacing weather seals, re-gasketing, re-fixing pressure plates, resealing stack joints, clearing drainage, or <a href="/glass-replacement">replacing failed glass units and spandrels</a> with our glass replacement partners.</p>
<h2>The right sealant for the joint</h2>
<p>Curtain wall joints move, take full sun and often sit beside structural silicone. The sealant has to be compatible with what's already there, low enough in modulus to handle the movement, and UV stable for the exposure. Choosing the wrong product is an expensive mistake on a facade, and it's where our <a href="/caulking">sealant knowledge</a> earns its keep.</p>
<h2>For building and facility managers</h2>
<p>You get clear findings with photos, a written scope and an obligation-free price, and we guarantee our work and workmanship. Related: <a href="/window-leak-repairs">window leak repairs</a> and <a href="/leak-detection">leak detection</a>.</p>
""",
  gallery=[("svc-glazing", "Sealing a glazed curtain wall above a CBD intersection", "35% 60%", "Two helmeted Abseal technicians sealing a glazed curtain wall high above a busy intersection"),
           ("ra-cbd-curtain-wall", "Caulking the head of a CBD curtain wall", "50% 35%", "Abseal technician on ropes caulking the head of a glass curtain wall high above the Melbourne CBD"),
           ("ra-glass-twins", "Two technicians sealing a glass facade", "50% 45%", "Two Abseal technicians on ropes caulking a glass facade, reflected in the glass"),
           ("g-triangles", "NAB building, Docklands")],
  faq=[
   ("Can a leaking curtain wall be fixed without scaffold?", "Usually, yes. Our rope access teams work directly on the facade from roof anchors, so there's no scaffold or swing stage to set up for most curtain wall repairs."),
   ("Why does our curtain wall only leak in storms?", "Wind-driven rain pushes water past seals and gaskets that stay dry in normal rain, and can overwhelm the drainage inside the frame. It usually points to a specific failed seal, gasket or stack joint on the exposed side."),
   ("Will resealing the outside fix a curtain wall leak?", "Only if the outer seal is actually the problem. If the leak is through a gasket, stack joint or blocked drainage, sealing over the top can trap water and make things worse. We confirm the cause first."),
   ("Can you replace curtain wall glass as well?", "Yes. Glass replacement is core work for us, and we partner with leading Melbourne glass replacement companies to replace failed glass units and spandrels by rope access."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="internal-caulking", parent="caulking", nav="Internal caulking",
  title="Internal Caulking Melbourne — Fit-Out & Finishing Caulking | Abseal",
  desc="Internal and finishing caulking for Melbourne builders, fit-out contractors and facility managers: joinery, skirtings, wet areas, glazed partitions, floor joints and fire-rated sealing, finished to handover standard.",
  eyebrow="Internal caulking · Melbourne & Victoria",
  h1="Internal &amp; finishing <em>caulking</em>",
  lead="Internal caulking is one of the last things done before handover, and one of the first things people notice when it's done badly. It's a major part of our work, and we do it to the standard of a fine finishing trade.",
  img=("g-stairs", "Abseal technicians caulking a feature stairwell at Cbus head office, Melbourne CBD", "50% 50%"),
  body="""
<h2>Finishing caulking for builders and fit-outs</h2>
<p>Abseal is one of a small handful of Melbourne companies doing internal finishing caulking at this level. Every one of our technicians is trained as a caulker before anything else, so the same people who seal facades at height also deliver clean, precise joints inside the building. We work for builders, head contractors, fit-out companies and facility managers on offices, apartments and commercial projects.</p>
<h2>Internal joints we seal</h2>
<ul class="ticks">
  <li><b>Joinery and benchtops</b>: kitchens, vanities, reception desks and built-in joinery.</li>
  <li><b>Skirtings, architraves and wall junctions</b>: clean lines where finishes meet.</li>
  <li><b>Wet areas</b>: showers, vanities, kitchens and laundries, with sanitary sealants suited to wet conditions.</li>
  <li><b>Glazed partitions and shopfronts</b>: internal glazing perimeters and frames.</li>
  <li><b>Floor and movement joints</b>: trafficable sealants for joints that take foot traffic.</li>
  <li><b>Fire-rated joints and penetrations</b>: fire-rated sealants where the building needs them.</li>
</ul>
<h2>What makes finishing caulking look right</h2>
<ul class="ticks">
  <li><b>Preparation</b>: clean, dry joints, primed where the product needs it, and masked for crisp edges.</li>
  <li><b>The right product</b>: paintable products where the joint will be painted, sanitary silicone in wet areas, and colours chosen to suit the finishes.</li>
  <li><b>Joint sizing</b>: backing rod and the right depth so the sealant can move without tearing.</li>
  <li><b>A consistent finish</b>: neat, even tooling from one end of the job to the other.</li>
</ul>
<h2>Fixing defects before handover</h2>
<p>We regularly cut out and redo caulking that's been rejected on a defects inspection, and we can work around other trades and tight handover dates. For external facade and glazing joints, see <a href="/caulking">caulking &amp; sealant replacement</a>.</p>
""",
  gallery=[("g-stairs", "Internal caulking, Cbus head office CBD"), ("g-colour-block", "Kubix Apartments: composite panel install & caulking")],
  faq=[
   ("Do you do internal caulking for builders and fit-outs?", "Yes. It's a major part of our work. We do internal finishing caulking for builders, head contractors, fit-out companies and facility managers across Melbourne."),
   ("Can you redo caulking that failed a defects inspection?", "Yes. We cut out defective caulking, prepare the joint properly and reseal it to a clean, consistent finish."),
   ("Do you use paintable sealant?", "Where the joint will be painted, yes. We choose the product to suit the joint, the finish and the conditions, including sanitary sealants for wet areas."),
   ("Do you do fire-rated sealing inside buildings?", "Yes. We apply fire-rated sealants to joints and penetrations as part of our sealant work."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="atrium-leak-repairs", parent="leak-detection", nav="Glass atrium & glass roof leaks",
  title="Glass Atrium & Glass Roof Leak Repairs Melbourne | Abseal",
  desc="Leaking glass atriums, glass domes, sloped glazing and glass canopies on Melbourne schools, shopping centres and commercial buildings. Found, recaulked and waterproofed by rope access, without scaffold.",
  eyebrow="Glass atrium leaks · Melbourne & Victoria",
  h1="Glass atrium &amp; glass roof <em>leak</em> repairs",
  lead="Glass atriums, domes and sloped glass roofs take more sun and more water than any other part of a building, and they're hard to reach. We find why they leak and fix them on ropes, without scaffold over the glass.",
  img=("gilson-ropes", "Abseal rope access technician working across a sloped glass atrium", "50% 35%"),
  body="""
<h2>Why glass atriums and glass roofs leak</h2>
<ul class="ticks">
  <li><b>Sealant breakdown</b>: years of direct sun crack and debond the sealant along glazing bars and joints.</li>
  <li><b>Glazing seals and gaskets</b>: shrunk or perished seals let water run under the glass.</li>
  <li><b>Junctions</b>: where the glass meets the roof, walls, box gutters and flashings.</li>
  <li><b>Gutters and drainage</b>: blocked or failed gutters along the base of the glazing push water back inside.</li>
  <li><b>Missing or damaged parts</b>: caps, covers or panels removed or damaged during earlier work.</li>
</ul>
<h2>Investigate first, then fix</h2>
<p>Water landing in a foyer or food court is rarely right under the spot it gets in. We inspect from inside and, on ropes, from the outside of the glass, and confirm the source before we quote. Sometimes the answer isn't sealant at all. At Northland Shopping Centre the leak was a missing section at the top of the dome.</p>
<h2>How we repair them</h2>
<ul class="ticks">
  <li><b>Rope access over the glass</b>: we rig from the roof and work across the glazing, so there's no scaffold or EWP to set up over a busy space.</li>
  <li><b>Cut out and recaulk</b>: failed sealant removed, joints prepared, and resealed with a UV-stable glazing silicone.</li>
  <li><b>Waterproofing</b>: UV-stable liquid membranes where a cover or junction needs it.</li>
  <li><b>Gutters and flashings</b>: box gutters and flashings beside the glazing repaired or replaced.</li>
  <li><b>Glass replacement</b>: cracked or failed panels replaced with our glass replacement partners.</li>
</ul>
<h2>Atrium jobs we've done</h2>
<ul class="ticks">
  <li><a href="/projects/gilson-college">Gilson College</a>: sloped glass atrium recaulked with Dowsil 795 on ropes. Dry since.</li>
  <li><a href="/projects/northland-shopping-centre">Northland Shopping Centre</a>: glass dome leak traced to a missing top section, covered and waterproofed. Dry since.</li>
  <li><a href="/projects/541-st-kilda-rd">The Alfred, 541 St Kilda Rd</a>: entry atrium glazing recaulked and the box gutter over the glass canopy replaced.</li>
</ul>
<p>Related: <a href="/skylight-leak-repairs">skylight leak repairs</a>, <a href="/curtain-wall-leak-repairs">curtain wall leak repairs</a> and <a href="/leak-detection">leak detection</a>.</p>
""",
  gallery=[("gilson-recaulk", "Recaulking a sloped glass atrium on ropes", "50% 40%", "Abseal technician on ropes recaulking glazing joints on a sloped glass atrium"),
           ("nland-tech-above", "Working on a glass dome, seen from below", "50% 50%", "View from inside a cinema foyer looking up at an Abseal technician working on the glass dome"),
           ("chad-barrel", "Chadstone: barrel-vault skylight leak repairs", "50% 42%", "Abseal technician resealing a curved barrel-vault skylight at Chadstone Shopping Centre"),
           ("nland-cap-done-2", "Glass dome cover waterproofed with UV-stable membrane", "50% 45%", "Finished membrane cover on top of a glass dome at Northland Shopping Centre"),
           ("job-03", "Melbourne Central tower atrium: night works")],
  faq=[
   ("Can you fix a leaking glass atrium without scaffold?", "Yes. We rig ropes from the roof and work across the glass, so there's no scaffold or EWP to build over the space below."),
   ("What sealant do you use on glass roofs?", "A UV-stable glazing silicone suited to the joint, such as Dowsil 795, which we used on the Gilson College atrium. Sloped glass takes full sun all day, so the product matters."),
   ("Why does our atrium only leak in heavy rain?", "Heavy or wind-driven rain overwhelms joints and seals that cope in light rain, or backs up gutters at the base of the glazing. We confirm the source before quoting."),
   ("Do you work on shopping centre domes and skylights?", "Yes. We've repaired glass domes and skylights at Northland and Chadstone shopping centres, among others."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="water-ingress-investigation", parent="leak-detection", nav="Water ingress investigation",
  title="Water Ingress Investigation Melbourne — Apartments & Strata | Abseal",
  desc="Water ingress investigations for Melbourne apartment buildings, owners corporations and commercial properties. We find where water is really getting in, inside and out by rope access, and report it with photos and a repair scope.",
  eyebrow="Water ingress investigation · Melbourne & Victoria",
  h1="Water ingress <em>investigation</em>",
  lead="Water coming into an apartment or office rarely shows up where it gets in. We trace it back to the real entry point, inside and outside the building, and give you a clear answer with photos before anyone spends money on repairs.",
  img=("job-12", "Abseal technicians on ropes inspecting the facade of a multi-level building", "50% 40%"),
  body="""
<h2>When you need an investigation</h2>
<ul class="ticks">
  <li>A leak keeps coming back after previous repairs.</li>
  <li>Water is appearing in one apartment and nobody can agree where it's from.</li>
  <li>The owners corporation needs to know whether the source is common property or inside a lot.</li>
  <li>A builder, insurer or strata manager needs findings in writing.</li>
</ul>
<h2>How we investigate</h2>
<ul class="ticks">
  <li><b>Inside</b>: we look at where the water shows, the staining pattern, and everything it could be travelling from.</li>
  <li><b>Outside, on ropes</b>: we inspect the facade, windows, slab edges, balconies and roof from the outside, at height, without scaffold.</li>
  <li><b>Testing</b>: where needed we test to confirm the entry point rather than guess.</li>
  <li><b>Findings</b>: you get the source, photos, and a clear scope and price to fix it.</li>
</ul>
<h2>Common sources we find</h2>
<ul class="ticks">
  <li>Failed sealant around windows and glazing</li>
  <li>Curtain wall weather seals, gaskets and stack joints</li>
  <li>Slab edges, cladding and facade joints</li>
  <li>Balconies and planter boxes above</li>
  <li>Roofs, box gutters, skylights and atriums</li>
  <li>Missing or damaged building parts, like the open void we found on the <a href="/projects/northland-shopping-centre">Northland glass dome</a></li>
</ul>
<h2>Then we fix it</h2>
<p>Most investigators hand you a report and leave. We're trade-qualified caulkers, waterproofers and glazing specialists, so once the source is confirmed we can rectify it too, and we guarantee our work and workmanship.</p>
<p>Apartment owner or strata manager? Read <a href="/guides/leaking-apartment-window-who-pays">leaking apartment window: who pays?</a> See also <a href="/leak-detection">leak detection &amp; rectification</a> and <a href="/strata-services">our work for strata managers</a>.</p>
""",
  gallery=[("job-10", "CBD facade repairs"), ("nland-void", "Source found: an open void at the top of a glass dome", "50% 50%", "The open void at the apex of a glass dome found during a leak investigation"),
           ("job-08", "Inner-city facade sealing"), ("svc-leaks", "Working on a glazed dome skylight", "40% 55%")],
  faq=[
   ("Who arranges a water ingress investigation in an apartment building?", "Usually the strata manager or owners corporation, when the water may be coming through common property. Owners can also engage us directly for leaks in their own lot."),
   ("Do you provide a written report?", "Yes. You get the source of the leak, photos and a clear scope and price to fix it, in a form a strata committee or building manager can act on."),
   ("Can you inspect the outside of a high-rise without scaffold?", "Yes. We inspect the facade, windows and roof by rope access, so there's no scaffold or swing stage to set up."),
   ("Can you fix the leak as well?", "Yes. We rectify what we find, from resealing and glazing work to waterproofing, and guarantee our work and workmanship."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="anchor-point-installation", parent="height-safety", nav="Anchor point installation",
  title="Roof Anchor Point Installation Melbourne — Abseil Anchors | Abseal",
  desc="Roof and wall anchor point installation across Melbourne and Victoria: abseil anchors positioned for each drop, top-mount roof anchors and eyebolt anchors, load tested, tagged and certified, with the roof left watertight.",
  eyebrow="Anchor installation · Melbourne & Victoria",
  h1="Roof anchor point <em>installation</em>",
  lead="New anchor points for rope access, window cleaning, glazing, painting and maintenance crews, installed where the work needs them, then load tested, tagged and certified.",
  img=("nland-anchors", "Two new eyebolt anchors with certification tags on a building wall", "50% 40%"),
  body="""
<h2>Anchors positioned for the work</h2>
<p>Anchors are only useful if they're in the right place. We look at the drops and tasks the building needs, whether that's window cleaning, glazing, facade repairs or tinting, and position anchors so crews can rig safely over each one.</p>
<h2>What we install</h2>
<ul class="ticks">
  <li><b>Abseil anchors</b> for rope access drops over the facade.</li>
  <li><b>Top-mount roof anchors</b>, installed to the manufacturer's instructions.</li>
  <li><b>Eyebolt anchors</b> into concrete walls and structure.</li>
  <li><b><a href="/static-line-installation">Static lines</a></b> where workers need to move along a roof while connected.</li>
</ul>
<h2>Tested, tagged and certified</h2>
<ul class="ticks">
  <li><b>Load testing</b>: anchors that require it are pull tested on site with a hydraulic anchor tester and digital gauge.</li>
  <li><b>Tagging</b>: each anchor carries a tag with its ID, rating, suitable uses and certification date.</li>
  <li><b>Records</b>: everything is logged in your height safety and compliance register.</li>
</ul>
<h2>Roof left watertight</h2>
<p>Every fixing through a roof is a potential leak. As leak specialists, we seal every penetration properly, and when old anchors come out we patch and seal where they were.</p>
<p>See it in practice: new anchors installed, tested and certified for the tinting contractors at <a href="/projects/northland-shopping-centre">Northland Shopping Centre</a>. More on <a href="/height-safety">height safety &amp; anchor certification</a>, or read <a href="/guides/roof-anchor-certification-cost">how much does roof anchor certification cost?</a></p>
""",
  gallery=[("ra-soffit-rig", "Rigging from soffit anchors", "50% 40%", "Abseal technician rigging ropes to eyebolt anchors in a building soffit"),
           ("nland-pull-test", "Pull testing a new anchor", "50% 45%", "Hydraulic anchor tester with digital gauge pull testing a new anchor"),
           ("hs-anchor-new", "New compliant roof anchor on a multi-level building"),
           ("hs-anchor-upgrade", "Defunct anchor removed and sealed, new compliant anchor installed"),
           ("anchor-roof", "Top-mount roof anchor"), ("anchor-cap29", "Anchor certification tag", "45% 42%")],
  faq=[
   ("Do you install anchors for other contractors to use?", "Yes. At Northland Shopping Centre we installed and certified new anchors so tinting contractors could work on the food court glazing."),
   ("Are new anchors tested?", "Anchors that require it are pull tested on site with a hydraulic tester and digital gauge, then tagged and certified."),
   ("Will installing anchors cause roof leaks?", "Not when it's done properly. We seal every penetration, and patch and seal where old anchors are removed."),
   ("How often do anchors need recertifying after installation?", "At least every 12 months. We can handle the ongoing recertification and keep your register up to date."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="static-line-installation", parent="height-safety", nav="Static line installation",
  title="Static Line Installation Melbourne — Roof Lifeline Systems | Abseal",
  desc="Horizontal static line (roof lifeline) installation across Melbourne and Victoria: end and intermediate anchors fitted, the line installed and certified, and annual inspections logged in your register.",
  eyebrow="Static lines · Melbourne & Victoria",
  h1="Static line <em>installation</em>",
  lead="A static line lets workers stay connected while they move along a roof, to plant, gutters, skylights and edges. We install, certify and inspect static line systems on commercial and residential buildings.",
  img=("hs-staticline-roof", "Completed horizontal static line running across a metal roof", "50% 50%"),
  body="""
<h2>What a static line does</h2>
<p>A horizontal static line, or roof lifeline, is a cable fixed along a roof between anchors. Workers clip on and can travel the length of the line without unclipping, which makes it the practical choice for long runs to plant, gutters, skylights and roof edges where single anchors would mean constant re-clipping.</p>
<h2>How we install them</h2>
<ul class="ticks">
  <li><b>Layout</b>: we work out where people actually need to go on the roof and run the line to suit.</li>
  <li><b>End and intermediate anchors</b>: fitted to the roof structure, with every penetration sealed watertight.</li>
  <li><b>The line</b>: installed and tensioned between the anchors.</li>
  <li><b>Certified and documented</b>: the system is certified, signed and recorded in your height safety register.</li>
</ul>
<h2>Inspection and recertification</h2>
<p>Static lines, like anchors, need inspecting and recertifying at least every 12 months. We can take care of that ongoing, along with the rest of your height safety equipment.</p>
<h2>Leak-proof installation</h2>
<p>A static line puts several fixings through your roof. Because we're leak specialists as well as height safety installers, every one of those is sealed to stay watertight.</p>
<p>Related: <a href="/anchor-point-installation">roof anchor point installation</a>, <a href="/height-safety">height safety &amp; anchor certification</a> and <a href="/guides/roof-anchor-inspection">how often roof anchors need inspecting</a>.</p>
""",
  gallery=[("hs-staticline-install", "New static line install: fitting the end anchor"),
           ("hs-staticline-anchor", "New static line install: intermediate anchor"),
           ("hs-staticline-roof", "Completed line across the roof")],
  faq=[
   ("What's the difference between a static line and an anchor point?", "An anchor point is a single fixing you clip to. A static line is a cable between anchors that lets you move along the roof while staying connected."),
   ("How often do static lines need inspecting?", "At least every 12 months, along with your other height safety equipment."),
   ("Will a static line make our roof leak?", "Not when it's installed properly. We seal every fixing through the roof so it stays watertight."),
   ("Do you certify static lines?", "Yes. We certify the system after installation and record it in your height safety register."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="high-rise-window-caulking", parent="caulking", nav="High-rise window caulking",
  title="High-Rise Window Caulking & Resealing Melbourne | Rope Access | Abseal",
  desc="Window caulking and resealing on Melbourne apartment towers and commercial buildings, done by rope access. Failed perimeter sealant cut out and replaced with the right UV-stable product, no scaffold needed.",
  eyebrow="Window caulking · Melbourne & Victoria",
  h1="High-rise window <em>caulking</em> &amp; resealing",
  lead="The sealant around a window is its first line of defence, and on a high-rise it takes full sun, wind and movement every day. We cut out failed window caulking and reseal it properly, from ropes, on any floor.",
  img=("ra-glass-twins", "Two Abseal technicians on ropes caulking a glass facade high above a car park, reflected in the glass", "50% 45%"),
  body="""
<h2>Signs your window caulking has failed</h2>
<ul class="ticks">
  <li>Sealant that's cracked, shrunk, chalky or pulling away from the frame.</li>
  <li>Water stains under windows, swollen sills or mould at the frame.</li>
  <li>Leaks in wind-driven rain from one side of the building.</li>
  <li>Old resealing jobs where new sealant was just run over the top of the old.</li>
</ul>
<h2>How we reseal windows properly</h2>
<ul class="ticks">
  <li><b>Cut out completely</b>: the old sealant comes out. Sealing over failed caulking doesn't bond and doesn't last.</li>
  <li><b>Prepare the joint</b>: cleaned, dried and primed where the product needs it, with backing rod at the right depth.</li>
  <li><b>The right product</b>: UV-stable and suited to the frame, the wall and the movement in the joint.</li>
  <li><b>A neat finish</b>: tooled cleanly, because it's on the face of your building.</li>
</ul>
<h2>Why rope access</h2>
<p>Resealing windows from ropes means no scaffold, no swing stage and no blocked footpaths. We can reseal one leaking window or every window on an elevation, and residents carry on as normal.</p>
<p>Not sure the caulking is the problem? Leaks also come through glazing seals, sills and joints above the window. See <a href="/window-leak-repairs">window leak repairs</a>, or our guide <a href="/guides/why-is-my-window-leaking">why is my window leaking?</a> More on our <a href="/caulking">caulking &amp; sealant work</a>.</p>
""",
  gallery=[("ra-cbd-curtain-wall", "Caulking at the top of a CBD glass tower", "50% 35%", "Abseal technician on ropes caulking the head of a glass curtain wall high above the Melbourne CBD"),
           ("ra-parapet-caulk", "Resealing window heads on a high-rise", "45% 30%", "Abseal technician on ropes caulking along a high-rise window head with backing rod on his harness"),
           ("job-08", "Inner-city facade sealing"), ("job-12", "Curtain wall works")],
  faq=[
   ("How often does window caulking need replacing?", "It depends on the product, exposure and movement. Sun-facing elevations fail first. When sealant is cracked, shrunk or pulling away, it's time."),
   ("Can you reseal just one window?", "Yes. We can reseal a single leaking window or a whole elevation by rope access."),
   ("Do you seal over the old caulking?", "No. Failed sealant is cut out and the joint prepared before resealing. Sealing over the top doesn't bond and doesn't last."),
   ("Do residents need to be home?", "Usually not for external resealing. If we need to check inside for the source of a leak, we'll arrange access with the strata manager."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="expansion-joint-sealing", parent="caulking", nav="Expansion joint sealing",
  title="Expansion Joint Sealing Melbourne — Facade, Slab & Movement Joints | Abseal",
  desc="Expansion and movement joint sealing for Melbourne commercial and apartment buildings: facade joints, slab and podium joints and trafficable floor joints, cut out and resealed to take the movement.",
  eyebrow="Expansion joints · Melbourne & Victoria",
  h1="Expansion &amp; movement joint <em>sealing</em>",
  lead="Expansion joints are there to let a building move. When the sealant in them fails, they let water in instead. We cut out failed joints and reseal them so they can do their job, on facades, slabs and at height.",
  img=("ra-facade-joint-park", "Abseal technician on ropes sealing a facade joint high above a park and road", "45% 45%"),
  body="""
<h2>Joints we seal</h2>
<ul class="ticks">
  <li><b>Facade expansion joints</b> between panels, sections and different materials, by rope access.</li>
  <li><b>Slab and podium joints</b> on balconies, walkways and car park decks.</li>
  <li><b>Trafficable joints</b> in floors that take foot or vehicle traffic.</li>
  <li><b>Interfaces</b> where walls meet slabs, roofs, windows and cladding.</li>
</ul>
<h2>Why expansion joints fail</h2>
<p>Most failures come down to the wrong product or the wrong joint design: sealant that's too stiff for the movement, too thin or too deep, bonded to three sides instead of two, or simply aged out by UV. Water then gets behind the joint and into the building.</p>
<h2>How we reseal them</h2>
<ul class="ticks">
  <li><b>Remove</b> the failed sealant and old backing completely.</li>
  <li><b>Prepare</b> the joint faces so the new sealant can bond.</li>
  <li><b>Size it right</b>: closed-cell backing rod at the correct depth so the sealant bonds to two sides only.</li>
  <li><b>Choose the product</b>: low-modulus sealant for high-movement joints, trafficable products for floors, UV-stable for exposed facades.</li>
</ul>
<p>Choosing the wrong sealant for a movement joint is one of the most common causes of repeat leaks we're called to fix. More on our <a href="/caulking">caulking &amp; sealant work</a> and <a href="/leak-detection">leak detection</a>.</p>
""",
  gallery=[("ra-parapet-caulk", "Sealing joints at a high-rise parapet", "45% 30%", "Abseal technician on ropes sealing joints along a high-rise parapet"),
           ("ra-tilt-panel-joints", "Panel joints resealed on ropes", "45% 40%", "Abseal technician on ropes sealing vertical and horizontal panel joints on a large concrete wall"),
           ("job-10", "CBD facade repairs"), ("job-08", "Inner-city facade sealing")],
  faq=[
   ("What sealant goes in an expansion joint?", "It depends on the movement and exposure. High-movement facade joints usually need a low-modulus sealant, floors need a trafficable product, and exposed joints need UV stability."),
   ("Can you reseal expansion joints on a high-rise facade?", "Yes. We cut out and reseal facade joints by rope access, without scaffold."),
   ("Why does our expansion joint keep leaking after resealing?", "Usually because the joint was resealed with the wrong product or wrong joint size, or sealed over the old sealant. We cut it out and reseal it to suit the movement."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="precast-panel-caulking", parent="caulking", nav="Precast & tilt panel caulking",
  title="Precast & Tilt Panel Caulking Melbourne — Cut Out & Reseal | Abseal",
  desc="Precast and tilt-up panel joint caulking across Melbourne: failed panel and window joints cut out and resealed on factories, warehouses, offices and apartment buildings, by rope access where needed.",
  eyebrow="Panel caulking · Melbourne & Victoria",
  h1="Precast &amp; tilt panel <em>caulking</em>",
  lead="The joints between precast and tilt-up panels move with every change in temperature. When the sealant gives up, water, wind and dust come straight through. We cut out failed panel joints and reseal them to last.",
  img=("ra-tilt-panel-joints", "Abseal technician on ropes caulking tilt-up panel joints on a large concrete wall, with backing rod on his harness", "45% 35%"),
  body="""
<h2>Panel joints we reseal</h2>
<ul class="ticks">
  <li><b>Vertical and horizontal panel joints</b> on precast and tilt-up walls.</li>
  <li><b>Window and door frames</b> set into tilt panels, where silicone often fails first.</li>
  <li><b>Panel-to-roof and panel-to-slab junctions.</b></li>
  <li><b>Internal joints</b> where the building is conditioned or the finish matters.</li>
</ul>
<h2>Cut out and reseal, done properly</h2>
<ul class="ticks">
  <li>Old sealant cut out completely, not sealed over.</li>
  <li>Joint faces cleaned and primed where needed.</li>
  <li>Backing rod at the right depth for the joint width.</li>
  <li>A low-modulus, UV-stable sealant suited to the movement the panels take.</li>
</ul>
<h2>Any height</h2>
<p>On single-storey warehouses we work from the ground or a lift. On multi-storey precast buildings we work by rope access, so there's no scaffold to hire.</p>
<p>More on <a href="/expansion-joint-sealing">expansion joint sealing</a> and our <a href="/caulking">caulking &amp; sealant work</a>.</p>
""",
  gallery=[("ra-acu", "ACU: precast facade", "50% 45%", "Abseal technician abseiling the precast facade of an Australian Catholic University building"),
           ("ra-precast-window", "Sealing precast panel joints on ropes", "50% 50%", "Looking down at an Abseal technician on ropes sealing the joints between precast concrete panels"),
           ("job-10", "CBD precast facade"), ("g-colour-block", "Kubix Apartments: composite panel install & caulking")],
  faq=[
   ("How long does tilt panel caulking last?", "It depends on the product and exposure, but failed joints usually show cracking, shrinkage or loss of adhesion. When they do, they need cutting out and resealing."),
   ("Do you reseal windows in tilt panels?", "Yes. We cut out and reseal silicone around window frames set into tilt and precast panels."),
   ("Can you work on multi-storey precast buildings?", "Yes. We reseal precast joints by rope access, without scaffold."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="abseiling-building-maintenance", parent="rope-access", nav="Abseiling & building maintenance",
  title="Abseiling Contractors Melbourne — High-Rise Building Maintenance | Abseal",
  desc="Abseiling and high-rise building maintenance across Melbourne: caulking, leak repairs, glazing, facade repairs, downpipes, gutters and anchors, by trade-qualified IRATA rope access technicians.",
  eyebrow="Abseiling · Melbourne & Victoria",
  h1="Abseiling &amp; high-rise <em>building maintenance</em>",
  lead="Abseal's technicians are tradespeople first and abseilers second. That means the people on the ropes can actually fix what's wrong with your building, not just reach it.",
  img=("hero-swinburne", "Abseal rope access technician working on the patterned glass facade of Swinburne University", "50% 40%"),
  body="""
<h2>Maintenance we do on ropes</h2>
<ul class="ticks">
  <li><a href="/high-rise-window-caulking">Window caulking and resealing</a></li>
  <li><a href="/leak-detection">Leak detection and repairs</a></li>
  <li><a href="/glass-replacement">Glass replacement</a> and glass make-safe</li>
  <li><a href="/facade-repairs">Facade repairs</a> and panel works</li>
  <li><a href="/facade-maintenance">Facade maintenance</a> programs</li>
  <li><a href="/gutter-leak-repairs">Box gutters</a>, flashings and downpipes</li>
  <li><a href="/anchor-point-installation">Anchor installation</a> and certification</li>
</ul>
<h2>Why abseiling instead of scaffold</h2>
<ul class="ticks">
  <li><b>Faster</b>: we can be rigged and working the same morning.</li>
  <li><b>Cheaper</b> on multi-level buildings, with no scaffold hire or footpath permits for most jobs.</li>
  <li><b>Less disruption</b>: residents and tenants aren't living behind scaffold for weeks.</li>
  <li><b>Reaches anywhere</b>: atriums, domes, shafts, canopies and facades scaffold can't easily get to.</li>
</ul>
<h2>Trade-qualified technicians</h2>
<p>Our technicians are trained in caulking and waterproofing before they're trained on ropes, and our rope access work is carried out to IRATA standards. Since 2010 we've worked on buildings including Swinburne University, AAMI Park, La Trobe University, the NAB building in Docklands and Northland Shopping Centre.</p>
<p>More on <a href="/rope-access">rope access</a>, or see our <a href="/strata-services">work for strata managers</a>.</p>
""",
  gallery=[("ra-acu", "ACU", "50% 45%", "Abseal technician abseiling the facade of an Australian Catholic University building"),
           ("ra-latrobe-2", "La Trobe University", "50% 45%", "Abseal technician on ropes on the colourful hexagonal facade of a La Trobe University building"),
           ("ra-black-tower", "Descending a high-rise apartment tower", "55% 45%", "Abseal technician descending on ropes down a dark high-rise apartment tower"),
           ("ra-atrium-construction", "Rope access in a building atrium during construction", "50% 30%", "Abseal technician on ropes in a multi-level atrium alongside other trades on a construction site"),
           ("pace-downpipe", "New downpipe installed on ropes", "35% 45%", "Abseal technician on ropes installing a new downpipe on an apartment facade"),
           ("g-triangles", "NAB building, Docklands")],
  faq=[
   ("Is abseiling cheaper than scaffold?", "On multi-level buildings it usually is, because there's no scaffold hire, no long set-up and fewer permits. We'll tell you if scaffold suits a job better."),
   ("Are your abseilers qualified tradespeople?", "Yes. Our technicians are trained in caulking and waterproofing before rope access, so the person on the rope can do the repair."),
   ("Do you do one-off jobs or ongoing maintenance?", "Both. No job too big or too small."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="facade-repairs", parent="rope-access", nav="Facade repairs",
  title="Rope Access Facade Repairs Melbourne — Render, Panels & Sealing | Abseal",
  desc="Facade repairs on Melbourne apartment and commercial buildings by rope access: render repairs, slab edge repairs, panel installation and caulking, glass make-safe and facade waterproofing, without scaffold.",
  eyebrow="Facade repairs · Melbourne & Victoria",
  h1="Rope access <em>facade</em> repairs",
  lead="Cracked render, failed joints, loose panels and broken glass all need fixing at height. We repair facades from ropes, so the job gets done without months of scaffold around the building.",
  img=("job-02", "Abseal technician on ropes on the facade of a high-rise residential building", "50% 50%"),
  body="""
<h2>Facade repairs we carry out</h2>
<ul class="ticks">
  <li><b>Render repairs</b>: cracked and drummy render, and slab edge render repairs.</li>
  <li><b>Facade caulking</b>: panel joints, window perimeters and expansion joints cut out and resealed.</li>
  <li><b>Panels and cladding</b>: composite panel installation and caulking.</li>
  <li><b>Glass</b>: broken glass made safe with safety film, and glass replaced with our partners.</li>
  <li><b>Waterproofing</b>: membranes and flashings around openings, balconies and slab edges.</li>
  <li><b>Downpipes, gutters and flashings</b> on the face of the building.</li>
</ul>
<h2>Repairs that stop the next leak</h2>
<p>A lot of facade damage starts with water. We look at why the render cracked or the panel moved, not just at the patch, and we seal the building envelope as part of the repair.</p>
<h2>For strata and building managers</h2>
<p>You get photos and a clear scope before we start and after we finish, and we guarantee our work and workmanship. See <a href="/strata-services">our work for strata managers</a>, <a href="/facade-maintenance">ongoing facade maintenance</a>, <a href="/expansion-joint-sealing">expansion joint sealing</a> and <a href="/abseiling-building-maintenance">abseiling &amp; building maintenance</a>.</p>
""",
  gallery=[("ra-site-fixing", "Fixing at height on a building site", "50% 40%", "Abseal technician on ropes fixing into the edge of a building under construction"),
           ("g-colour-block", "Kubix Apartments: composite panel install & caulking"), ("job-04", "Broken glass make-safe: safety film applied to hold the glass together"),
           ("svc-waterproofing", "Membrane and flashing tape around an opening", "40% 14%"), ("g-walkways", "Walkway & facade works"), ("job-10", "CBD facade repairs")],
  faq=[
   ("Can facade repairs be done without scaffold?", "Most can. We carry out render repairs, sealing, panel and glass work from ropes."),
   ("Do you repair render on apartment buildings?", "Yes, including slab edge render repairs, by rope access."),
   ("Can you make broken facade glass safe?", "Yes. We apply safety film to hold broken glass together until it's replaced."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="facade-maintenance", parent="rope-access", nav="Facade maintenance",
  title="Facade Maintenance Melbourne — Rope Access, No Scaffold | Abseal",
  desc="Facade maintenance for Melbourne apartment and commercial buildings: sealant and caulking renewal, leak prevention, glazing checks, gutters and anchors, carried out by rope access without scaffold.",
  eyebrow="Facade maintenance · Melbourne & Victoria",
  h1="Facade <em>maintenance</em>, Melbourne",
  lead="Most facade problems start small: a sealant joint that's split, a gasket that's shrunk, a gutter that's blocked. Keeping on top of them is far cheaper than fixing the water damage later, and on a multi-level building rope access is usually the most practical way to do it.",
  img=("ra-cbd-curtain-wall", "Abseal technician on ropes maintaining the curtain wall of a Melbourne CBD building", "50% 45%"),
  body="""
<h2>What facade maintenance covers</h2>
<ul class="ticks">
  <li><b>Sealant and caulking renewal</b>: window perimeters, panel joints and <a href="/expansion-joint-sealing">expansion joints</a> cut out and resealed before they fail.</li>
  <li><b>Glazing</b>: seals, gaskets and cracked or failed units checked, with <a href="/glass-replacement">glass replacement</a> through our partners.</li>
  <li><b>Leak prevention</b>: weak points found and fixed before water reaches the inside. See <a href="/leak-detection">leak detection</a>.</li>
  <li><b>Render, panels and cladding</b>: small defects repaired early. See <a href="/facade-repairs">facade repairs</a>.</li>
  <li><b>Gutters, flashings and downpipes</b> on the face and edge of the building.</li>
  <li><b>Roof anchors</b>: inspected, tested and certified so the facade can be safely accessed. See <a href="/height-safety">height safety</a>.</li>
</ul>
<h2>Why sealants need maintaining</h2>
<p>Sealants age. UV, heat and building movement break them down over time, and a joint that has hardened, cracked or pulled away from its edges will let water in. Choosing the right replacement matters too: a low modulus sealant for joints that move, a UV-stable one for exposed elevations, a structural sealant where it holds glass in place. Getting it wrong is a costly mistake for the building envelope, which is why our technicians are trained in sealants and caulking before they're trained on ropes.</p>
<h2>Planned or as needed</h2>
<p>We do one-off maintenance visits and ongoing programs for owners corporations, facility managers and building owners. You get photos and a clear scope before work starts, and we guarantee our work and workmanship. No job too big or too small.</p>
<p>More on <a href="/rope-access">rope access</a>, <a href="/abseiling-building-maintenance">abseiling &amp; building maintenance</a> and <a href="/strata-services">our work for strata managers</a>.</p>
""",
  gallery=[("ra-parapet-caulk", "Recaulking a parapet joint on ropes", "50% 45%", "Abseal technician on ropes recaulking a joint at the parapet of a building"),
           ("ra-facade-joint-park", "Facade joint sealing", "50% 45%", "Abseal technician on ropes sealing a vertical facade joint"),
           ("stk-gutter-ropes", "Box gutter works on ropes, 541 St Kilda Rd"),
           ("anchor-tag", "Roof anchor inspected and tagged"),
           ("job-10", "CBD facade repairs")],
  faq=[
   ("How often should facade sealants be checked?", "It depends on the building, the sealant and how exposed the elevation is. Many sealants last well over a decade, but exposed joints can fail sooner. Regular inspections catch failing joints before they leak."),
   ("Can facade maintenance be done without scaffold?", "Usually, yes. We carry out most facade maintenance by rope access, which is quicker to set up and causes less disruption than scaffold or an EWP."),
   ("Do you provide reports for owners corporations?", "Yes. We provide photos, findings and a clear written scope that strata managers and committees can act on."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="shopping-centre-leak-repairs", parent="leak-detection", nav="Shopping centre leak repairs",
  title="Shopping Centre Leak Repairs Melbourne — Skylights, Domes & Roofs | Abseal",
  desc="Leak repairs for Melbourne shopping centres and retail buildings: skylights, glass domes, atriums, roofs and box gutters, found and fixed by rope access with minimal disruption to trading.",
  eyebrow="Retail & shopping centres · Melbourne & Victoria",
  h1="Shopping centre <em>leak</em> repairs",
  lead="Shopping centres have acres of roof, glass and gutters over busy public spaces, and a leak over a food court or shopfront can't wait. We find it and fix it with minimal disruption to trading.",
  img=("chad-recaulk", "Two Abseal technicians on ropes recaulking a large sloped skylight at Chadstone Shopping Centre", "50% 45%"),
  body="""
<h2>Where shopping centres leak</h2>
<ul class="ticks">
  <li><b>Skylights and barrel vaults</b>: sealant along glazing bars breaks down in the sun.</li>
  <li><b>Glass domes and atriums</b> over malls, food courts and cinema foyers.</li>
  <li><b>Box gutters and sumps</b> overloaded in heavy rain.</li>
  <li><b>Roof penetrations and flashings</b> around plant and services.</li>
  <li><b>Membrane roofs</b> on flat and podium areas.</li>
</ul>
<h2>Working around trade</h2>
<ul class="ticks">
  <li><b>Rope access</b> over glass and roofs, so there's no scaffold through the mall.</li>
  <li><b>Exclusion zones</b> set up below when we work over public areas.</li>
  <li><b>Night works</b> where the space below can't be closed during trading.</li>
  <li><b>Clear reporting</b> for centre management, with photos and a scope.</li>
</ul>
<h2>Centres we've worked on</h2>
<ul class="ticks">
  <li><a href="/projects/northland-shopping-centre">Northland Shopping Centre</a>: glass dome leak traced to a missing top section and waterproofed, plus anchors installed and certified for the food court glazing.</li>
  <li><b>Chadstone Shopping Centre</b>: skylight and barrel-vault recaulking on ropes.</li>
  <li><b>Melbourne Central</b>: night works in the tower atrium.</li>
</ul>
<p>Related: <a href="/atrium-leak-repairs">glass atrium leaks</a>, <a href="/skylight-leak-repairs">skylight leaks</a> and <a href="/roof-leak-repairs">roof leaks</a>.</p>
""",
  gallery=[("chad-barrel", "Chadstone: barrel-vault skylight leak repairs"), ("nland-cap-done", "Northland: glass dome cover waterproofed", "50% 45%", "Abseal technician beside the new membrane cover on the Northland glass dome"),
           ("job-03", "Melbourne Central tower atrium: night works"), ("chad-caulk-bar", "Chadstone: glazing bar re-seal"), ("nland-pull-test", "Northland: pull testing new anchors", "50% 45%", "Hydraulic anchor tester pull testing a new anchor at Northland")],
  faq=[
   ("Can you fix shopping centre leaks without closing the area below?", "Usually. We set up exclusion zones below and can work at night when an area can't be closed during trading."),
   ("Do you work on skylights and glass domes?", "Yes. We've repaired skylights and domes at Chadstone and Northland among others."),
   ("Can you install anchors for other contractors?", "Yes. At Northland we installed and certified anchors so tinting contractors could work on the food court glazing."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="torch-on-membrane-waterproofing", parent="waterproofing", nav="Torch-on membranes",
  title="Torch-On Membrane Waterproofing Melbourne — Roofs & Podiums | Abseal",
  desc="Torch-on (APP bitumen sheet) membrane waterproofing for Melbourne flat roofs, podiums, balconies and box gutters, installed by Abseal's own crew using the Pasco system.",
  eyebrow="Torch-on membranes · Melbourne & Victoria",
  h1="Torch-on membrane <em>waterproofing</em>",
  lead="Torch-on membrane is a tough, proven waterproofing system for flat roofs and podiums. Our own in-house crew installs it, using the Pasco system, so you're not relying on a subcontractor you've never met.",
  img=("job-05", "Abseal crew carrying out roof works on a large stadium roof", "50% 40%"),
  body="""
<h2>Where torch-on works best</h2>
<ul class="ticks">
  <li>Flat concrete roofs and roof decks</li>
  <li>Podiums and planter boxes</li>
  <li>Box gutters and roof junctions</li>
  <li>Balconies and terraces under a protective finish</li>
</ul>
<h2>Our installation</h2>
<ul class="ticks">
  <li><b>In-house crew</b>: installed by Abseal's own team, not subbed out.</li>
  <li><b>Pasco system</b>: APP bitumen sheet membrane and matching accessories.</li>
  <li><b>Preparation</b>: substrate cleaned, repaired and primed before the membrane goes down.</li>
  <li><b>Details done right</b>: upturns, outlets, penetrations and laps, which is where most membranes fail.</li>
</ul>
<h2>Fixing leaking membranes</h2>
<p>Many roof leaks come from old membranes failing at laps, upturns and outlets. We investigate first, then repair the failed area or replace the membrane, whichever makes sense for the roof. As leak specialists, we'd rather fix the cause than patch the symptom.</p>
<p>More on <a href="/waterproofing">waterproofing</a>, <a href="/roof-leak-repairs">roof leak repairs</a> and <a href="/balcony-leak-repairs">balcony leaks</a>.</p>
""",
  gallery=[("job-05", "AAMI Park roof works"), ("svc-waterproofing", "Membrane and flashing tape around an opening", "40% 14%"), ("job-07", "AAMI Park canopy")],
  faq=[
   ("What is a torch-on membrane?", "A bitumen sheet membrane that's heated with a torch so it bonds to the substrate and to itself at the laps, forming a tough waterproof layer."),
   ("Do you install torch-on yourselves?", "Yes. Our own crew installs torch-on membranes, using the Pasco system."),
   ("Can you repair an existing torch-on roof?", "Yes. We find where it's failing, often at laps, upturns or outlets, and repair or replace it."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
 dict(slug="strata-services", parent=None, nav="For strata managers",
  title="Strata Building Maintenance & Leak Repairs Melbourne | Abseal",
  desc="Rope access leak detection, glass replacement, facade repairs and anchor certification for strata managers and owners corporations across Melbourne — clear reports committees can approve.",
  eyebrow="Strata &amp; owners corporations",
  h1="For strata managers &amp; <em>owners corporations</em>",
  lead="We work with some of Melbourne's leading strata management companies to diagnose and fix leaks, replace glass, repair facades and keep anchors certified — with clear findings, photos and scopes your committee can approve.",
  img=("job-02", "Abseal technician on ropes on the facade of a high-rise residential building", "50% 40%"),
  body="""
<h2>What we do for strata</h2>
<ul class="ticks">
  <li><b><a href="/leak-detection">Leak investigations</a></b> — finding the true source of leaks into units and common areas.</li>
  <li><b><a href="/glass-replacement">Glass replacement</a></b> — cracked or failed glazing on facades and balconies, by rope access.</li>
  <li><b><a href="/window-leak-repairs">Window</a> and <a href="/balcony-leak-repairs">balcony</a> leak repairs</b></li>
  <li><b><a href="/caulking">Facade resealing</a></b> — sealant replacement on windows, panels and joints.</li>
  <li><b>Facade condition reports</b> — inspections with photos and recommendations for planning works.</li>
  <li><b><a href="/height-safety">Anchor certification</a></b> — 12-monthly recertification and compliance records.</li>
</ul>
<h2>Built around how strata works</h2>
<p>We know a committee needs to understand the problem before approving the fix. You get clear findings, photos and a written scope and price — obligation-free — that a strata manager can put straight in front of owners. When the work's done, it's documented.</p>
<h2>No scaffold, less disruption</h2>
<p>Rope access means residents aren't living behind scaffold for weeks, the footpath stays open, and costs stay down on multi-level buildings.</p>
<h2>Who pays for the leak?</h2>
<p>Owners and committees often ask us this first. Our guide <a href="/guides/leaking-apartment-window-who-pays">leaking apartment window: who pays?</a> explains how the plan of subdivision and the source of the leak decide it in Victoria.</p>
""",
  gallery=[("job-02", "Hampton Quarter"), ("g-colour-block", "Kubix Apartments: composite panel install & caulking"), ("job-10", "CBD facade repairs")],
  faq=[
   ("Do you provide reports for owners corporation meetings?", "Yes. We provide clear findings with photos and a written scope and price that strata managers can present to the committee or owners."),
   ("Can you attend site with the building manager?", "Yes. We regularly meet building and strata managers on site to inspect and scope works."),
   ("Do you have insurance and SWMS?", "Yes. We prepare a SWMS for every job, and certificates of currency are available on request."),
   ("Where do you work?", AREA_SENTENCE),
  ]),
]

GUIDES = [
 dict(slug="guides/roof-leak-repair-cost", nav="How much does roof leak repair cost?",
  title="Roof Leak Repair Cost in Melbourne (2026 Guide) | Abseal",
  desc="What affects the cost of fixing a roof leak in Melbourne: finding the source, access, the type of repair and the roof. A plain-English 2026 guide for strata, building and facility managers.",
  h1="How much does roof leak repair <em>cost</em>?",
  lead="What drives the price of fixing a roof leak in Melbourne, and how to avoid paying for the same leak twice.",
  img=("job-05", "Abseal crew carrying out roof works on a large stadium roof", "50% 50%"),
  related=["roof-leak-repairs", "gutter-leak-repairs", "leak-detection"],
  body="""
<h2>The short answer</h2>
<p>A small, easy-to-reach repair, like resealing a flashing or a penetration, costs far less than rebuilding a box gutter or re-membraning a flat roof. The biggest swings in price come from three things: how long it takes to find the leak, how hard the roof is to get to, and what has actually failed.</p>
<h2>What affects the cost</h2>
<ul class="ticks">
  <li><b>Finding the source</b>: a leak that's obvious on the roof is quick. One that's travelled along the slab may need investigation and water testing first.</li>
  <li><b>Access</b>: a single-storey roof with a ladder is very different from a multi-level roof that needs anchors, rope access or an EWP.</li>
  <li><b>Type of repair</b>: resealing joints and penetrations, new flashings, box gutter repairs or replacement, skylight work, or a new membrane.</li>
  <li><b>Roof type</b>: metal sheet, membrane, tiles or glazed roofs each need different methods and materials.</li>
  <li><b>Size and number of leaks</b>: one penetration, or every lap on a large commercial roof.</li>
  <li><b>Making it safe</b>: anchors, edge protection and a SWMS where the roof requires them.</li>
</ul>
<h2>The expensive mistake: fixing the wrong thing</h2>
<p>The most costly roof leak is the one that gets "fixed" three times. Patching the wrong spot means paying again after the next storm, plus the damage inside. Paying for a proper investigation first usually saves money overall.</p>
<h2>How to keep the cost down</h2>
<ul class="ticks">
  <li>Note when it leaks: every rain, or only in heavy storms or certain wind directions.</li>
  <li>Take photos of the stains and where they appear inside.</li>
  <li>Keep box gutters, sumps and outlets clear of debris.</li>
  <li>Get leaks looked at early, before water damages ceilings, insulation and fit-outs.</li>
</ul>
<h2>Getting a quote</h2>
<p>We inspect, find the source and give a written, obligation-free quote for the repair, with photos that strata committees and building managers can act on. See <a href="/roof-leak-repairs">roof leak repairs</a>.</p>
<p><i>This guide is general information. Every roof is different, and the only reliable price is a quote after inspection.</i></p>
""",
  faq=[
   ("How much does it cost to fix a roof leak?", "It depends on how long the leak takes to find, how hard the roof is to access and what has failed. Small reseals cost much less than gutter replacement or new membranes. A quote after inspection is the only reliable price."),
   ("Is it worth paying for a leak investigation?", "Usually, yes. Confirming the true source first avoids paying for repairs that don't stop the leak."),
   ("Who pays for a roof leak in an apartment building?", "The roof is usually common property, so the owners corporation is normally responsible. Your strata manager can confirm."),
  ]),
 dict(slug="guides/roof-anchor-inspection", nav="How often do roof anchors need inspecting?",
  title="How Often Do Roof Anchors Need Inspecting? A Guide for Victoria | Abseal",
  desc="A plain-English guide for building and facility managers in Victoria: how often roof anchors and height safety systems need inspecting, what's on an anchor tag, and what happens if they're overdue.",
  h1="How often do roof anchors need <em>inspecting</em>?",
  lead="A plain-English guide for building, strata and facility managers in Victoria.",
  img=("anchor-cap29", "Stainless eye anchor with a completed Abseal certification tag", "45% 42%"),
  related=["height-safety", "rope-access", "strata-services"],
  body="""
<h2>The short answer: at least every 12 months</h2>
<p>The Australian Standard for height safety equipment, AS/NZS 1891.4 (updated in 2025), calls for permanently installed anchors and height safety systems to be inspected by a competent person at intervals not exceeding 12 months — or more often if the manufacturer or the conditions on site require it. Portable equipment such as harnesses and ropes is inspected more often, typically every six months.</p>
<p>For anchors used for industrial rope access, AS/NZS ISO 22846.2 also applies.</p>
<h2>What an inspection involves</h2>
<ul class="ticks">
  <li><b>Visual and physical check</b> of each anchor, its fixing and the surrounding structure or roof sheeting.</li>
  <li><b>Load testing</b> where the anchor type or its condition requires it.</li>
  <li><b>Tagging</b> each anchor with its ID, rating, suitable uses and inspection date.</li>
  <li><b>Recording</b> the results in the building's height safety or compliance register.</li>
</ul>
<h2>Reading an anchor tag</h2>
<p>Every certified anchor should carry a tag. An Abseal tag shows the anchor ID, ultimate strength rating (for example 15&nbsp;kN), suitable uses (rope access, fall restraint or fall arrest), the certification date and the installer. If the date on the tag is more than 12 months old, the anchor shouldn't be used until it's reinspected.</p>
<h2>What if your anchors are overdue?</h2>
<p>Contractors who work at height — window cleaners, glaziers, roofers, maintenance and rope access crews — shouldn't use anchors that are out of certification. Overdue anchors can hold up maintenance, and leave the building owner exposed if something goes wrong. Getting them reinspected is usually quick, and we can do it alongside other work on the roof.</p>
<h2>New anchors</h2>
<p>If your roof has no anchors, or not enough to reach every part of the facade, we can install new ones to suit the building and the work, then test, tag and certify them.</p>
<p><i>This guide is general information only. Your building's specific obligations depend on its systems, the manufacturer's instructions and how it's used.</i></p>
""",
  faq=[
   ("How often do roof anchors need to be recertified?", "At least every 12 months under AS/NZS 1891.4, or more often if the manufacturer or site conditions require it."),
   ("Who can inspect roof anchors?", "A competent person with the training and experience to inspect height safety systems. Abseal's inspections are carried out by IRATA-certified rope access technicians."),
   ("Can contractors use anchors that are out of date?", "They shouldn't. If the tag shows the last inspection was more than 12 months ago, the anchor should be reinspected before it's used."),
  ]),
 dict(slug="guides/why-is-my-window-leaking", nav="Why is my window leaking?",
  title="Why Is My Window Leaking When It Rains? Causes in Apartments & Offices | Abseal",
  desc="Why windows leak in multi-level buildings — failed sealant, glazing seals, frame joints, sills and drainage — what to check, and when to call in a specialist. A guide from Abseal Pty Ltd.",
  h1="Why is my window <em>leaking</em>?",
  lead="Why windows leak in rain, and especially in heavy or wind-driven rain, in apartments and commercial buildings, and how to find the real cause.",
  img=("job-12", "Abseal technicians on ropes working on a curtain wall", "50% 35%"),
  related=["window-leak-repairs", "leak-detection", "glass-replacement"],
  body="""
<h2>Where the water shows isn't always where it gets in</h2>
<p>Water can enter through a joint well above a window and run down inside the wall or frame before it appears. That's why a window that's been "resealed" can keep leaking. The first job is always to confirm the real entry point.</p>
<h2>The usual suspects</h2>
<ul class="ticks">
  <li><b>Perimeter sealant</b> — the joint between frame and wall. UV, movement and age make it crack, shrink or lose adhesion.</li>
  <li><b>Glazing seals and gaskets</b> — the seals that hold the glass in the frame can perish or shrink over time.</li>
  <li><b>Frame corners and joints</b> — leaking mitres let water into the frame itself.</li>
  <li><b>Sills, hobs and flashings</b> — if the detail under the window wasn't built right, water finds its way in during heavy rain.</li>
  <li><b>Blocked weep holes</b> — windows are designed to drain; if the drainage is blocked, water backs up inside.</li>
  <li><b>Wind-driven rain</b> — leaks that only happen in storms from one direction often point to a specific joint or seal.</li>
</ul>
<h2>What you can check yourself</h2>
<ul class="ticks">
  <li>When does it leak — every rain, or only in storms from a certain direction?</li>
  <li>Is there visible cracked or missing sealant around the outside of the frame?</li>
  <li>Are the weep holes at the bottom of the frame clear?</li>
  <li>Is there staining above the window, suggesting water from higher up?</li>
</ul>
<p>Take photos and note the dates — it helps a specialist find the cause faster.</p>
<h2>When to call a specialist</h2>
<p>If the window is above ground level, the leak keeps coming back, or water is getting into the wall or the unit below, it's time to get it investigated properly. On multi-level buildings we inspect and repair windows by rope access, without scaffold. See <a href="/window-leak-repairs">window leak repairs</a>.</p>
""",
  faq=[
   ("Why does my window only leak in heavy storms?", "Wind-driven rain pushes water into joints and seals that stay dry in normal rain. It usually points to a specific failed seal or joint on the exposed side."),
   ("Will silicone fix a leaking window?", "Only if failed sealant is the actual cause — and only if the old sealant is removed and the joint prepared properly. Sealing over the top rarely lasts."),
   ("Who fixes leaking windows on apartment buildings?", "On multi-level buildings, a leak specialist with rope access can inspect and repair from outside without scaffold. Abseal does this across Melbourne and Victoria."),
  ]),
 dict(slug="guides/leaking-apartment-window-who-pays", nav="Leaking apartment window: who pays?",
  title="Leaking Apartment Window: Who Pays? Owner or Owners Corporation (Victoria) | Abseal",
  desc="Who is responsible for a leaking apartment window in Victoria, the owners corporation or the lot owner? How the plan of subdivision and the source of the leak decide it, and what to do next.",
  h1="Leaking apartment window: who <em>pays</em>?",
  lead="A plain-English guide for apartment owners, tenants and strata managers in Victoria.",
  img=("job-12", "Abseal technicians on ropes inspecting windows on a multi-level building", "50% 35%"),
  related=["window-leak-repairs", "strata-services", "leak-detection"],
  body="""
<h2>The short answer: it depends on what's leaking</h2>
<p>In Victoria, the owners corporation must repair and maintain the common property (Owners Corporations Act 2006, section 46). Each lot owner looks after their own lot. So the real question isn't "whose window is it?" but "which part of the building has failed, and who owns that part?"</p>
<h2>Step 1: check the plan of subdivision</h2>
<p>The plan of subdivision shows where each lot ends and the common property begins. Older plans often put the boundary at the centre line of the walls; many newer plans use the building line or the inside face of the wall. That detail decides whether the window frame and glass belong to the lot or are common property.</p>
<p>Where external walls and windows sit outside the lot boundary, they're usually common property and the owners corporation's responsibility. Your strata manager can check the plan for you, or you can order a copy from LANDATA.</p>
<h2>Step 2: find the real source of the leak</h2>
<p>The window is often not the culprit. Water that shows up at a window can come from:</p>
<ul class="ticks">
  <li><b>The sealant</b> around the outside of the frame.</li>
  <li><b>The glazing seals</b> that hold the glass in the frame.</li>
  <li><b>The sill or hob</b> under the window, or the flashing beneath it.</li>
  <li><b>A balcony or planter box</b> above.</li>
  <li><b>Slab edge joints, cladding or the roof</b> higher up the building.</li>
  <li><b>Another apartment</b>, such as a failed shower or a balcony that belongs to the lot above.</li>
</ul>
<p>If the water gets in through common property, the owners corporation is usually responsible even though the damage shows inside a lot. If it comes from inside another lot, that owner may be responsible instead.</p>
<h2>Step 3: report it in writing</h2>
<ul class="ticks">
  <li>Email the strata manager (or your landlord or agent if you rent).</li>
  <li>Include photos, dates, and what the weather was doing: every rain, or only storms from one direction.</li>
  <li>Ask for the source to be investigated before anyone starts patching.</li>
  <li>Keep a record of any damage to ceilings, walls, carpets and belongings.</li>
</ul>
<p>Lot owners generally can't repair or alter common property themselves without the owners corporation's say-so, so don't get your own contractor to reseal the outside of the building without checking first.</p>
<h2>Why an investigation settles the argument</h2>
<p>Most disputes about who pays come down to what's actually leaking. An investigation report that shows the entry point, with photos, lets the strata manager, committee and owners see which part of the building has failed and approve the right repair. We inspect from outside by rope access, so you don't need scaffold just to get an answer. See <a href="/window-leak-repairs">window leak repairs</a>.</p>
<h2>If you still can't agree</h2>
<p>Start with your owners corporation's internal dispute process. If that doesn't resolve it, Consumer Affairs Victoria can help with dispute resolution, and owners corporation disputes can be taken to VCAT.</p>
<p><i>This guide is general information, not legal advice. Responsibility depends on your plan of subdivision, your owners corporation's rules and the facts of the leak. For advice on your situation, talk to your strata manager or a lawyer.</i></p>
""",
  faq=[
   ("Is a leaking apartment window the owners corporation's responsibility?", "Often, when the window sits in an external wall that's common property on the plan of subdivision. But it depends on the plan and on where the water is actually getting in, so check both."),
   ("Can I get the outside of my window resealed myself?", "Generally not without the owners corporation's approval if the window or wall is common property. Report it to your strata manager first."),
   ("The leak is coming from the apartment above. Who pays?", "If the water comes from something that belongs to that lot, such as a shower or a balcony that's part of their lot, that owner may be responsible. If it comes through common property, it's usually the owners corporation."),
   ("How do we find out where the water is coming from?", "Get the leak investigated before any repair is done. Abseal inspects from inside and, by rope access, from outside, then reports the entry point with photos."),
  ]),
 dict(slug="guides/roof-anchor-certification-cost", nav="How much does roof anchor certification cost?",
  title="Roof Anchor Certification Cost in Melbourne (2026 Guide) | Abseal",
  desc="What affects the cost of roof anchor inspection and certification in Melbourne: number of anchors and static lines, access, load testing, repairs and reporting. A 2026 guide for building, strata and facility managers.",
  h1="How much does roof anchor certification <em>cost</em>?",
  lead="What drives the price of inspecting and recertifying roof anchors and height safety systems in Melbourne, and how to keep it down.",
  img=("anchor-cap29", "Stainless eye anchor with a completed Abseal certification tag", "45% 42%"),
  related=["height-safety", "guides/roof-anchor-inspection", "strata-services"],
  body="""
<h2>The short answer</h2>
<p>Recertifying a typical set of roof anchors is usually a routine job done in a single visit. The price mostly depends on how many anchors and lines there are, how easy they are to get to, and whether any need load testing, repair or replacement.</p>
<h2>What affects the cost</h2>
<ul class="ticks">
  <li><b>How many anchors and systems</b>: a handful of eyebolt anchors is very different from a large roof with static lines, ladder brackets and davit bases.</li>
  <li><b>Type of system</b>: eyebolt anchors, top-mount surface anchors, static lines and other fixed equipment each need checking in their own way.</li>
  <li><b>Getting to them</b>: anchors reached through an internal roof hatch are quick. Anchors on parapets, facades or separate roof levels take longer.</li>
  <li><b>Load testing</b>: where the anchor type or its condition calls for it, anchors are pull tested on site with a hydraulic tester.</li>
  <li><b>Condition</b>: corroded, damaged or non-compliant anchors need replacing, and the roof needs to be made watertight where old fixings come out.</li>
  <li><b>Records</b>: whether there's an up-to-date roof plan and register, or whether everything has to be found and documented from scratch.</li>
</ul>
<h2>How to keep the cost down</h2>
<ul class="ticks">
  <li>Keep your height safety register and roof plan up to date, so the inspector isn't hunting for anchors.</li>
  <li>Don't let certification lapse. Overdue anchors can hold up window cleaning, glazing and roof maintenance.</li>
  <li>Combine recertification with other roof work, like leak repairs or gutter cleaning, to save a separate visit.</li>
  <li>Fix failed items promptly, rather than paying to re-inspect the same defects next year.</li>
</ul>
<h2>What you should get for your money</h2>
<ul class="ticks">
  <li>Every anchor inspected and tagged with its ID, rating, suitable uses and certification date.</li>
  <li>A written report of what passed and what didn't, with photos.</li>
  <li>Your compliance register updated.</li>
  <li>A clear quote for anything that needs repair or replacement.</li>
</ul>
<h2>Getting a quote</h2>
<p>Send us the address, roughly how many anchors and lines there are, and your existing register or roof plan if you have one. We'll come back with an obligation-free price. See <a href="/height-safety">height safety &amp; anchor certification</a>, or read <a href="/guides/roof-anchor-inspection">how often roof anchors need inspecting</a>.</p>
<p><i>This guide is general information. Every roof is different, and the only reliable price is a quote for your building.</i></p>
""",
  faq=[
   ("How much does it cost to recertify roof anchors?", "It depends on how many anchors and lines there are, how easy they are to reach, whether any need load testing, and whether any have failed. Send us the address and a rough count for an obligation-free quote."),
   ("Is it cheaper to certify anchors at the same time as other work?", "Usually, yes. Combining recertification with other roof work saves a separate visit and set-up."),
   ("What happens if an anchor fails inspection?", "It's tagged out of service so nobody uses it, and we quote to repair or replace it. Where an old anchor is removed, we patch and seal the roof so it can't leak."),
  ]),
]

# ---------------------------------------------------------------- project case studies
CASES = [
 dict(slug="projects/541-st-kilda-rd", parent="leak-detection", nav="Case study: 541 St Kilda Rd", case=True,
  title="Atrium Leak Repairs & Box Gutter Replacement, 541 St Kilda Rd Melbourne | Abseal",
  desc="Case study: ongoing leaks into the entry atrium at The Alfred, 541 St Kilda Rd, Melbourne. Abseal recaulked the atrium glazing and replaced a 16 m box gutter and flashing over the glass canopy by rope access.",
  eyebrow="Case study · The Alfred, 541 St Kilda Rd, Melbourne",
  h1="Atrium leaks &amp; box gutter <em>replacement</em>",
  lead="Several leaks kept coming back into the entry atrium at 541 St Kilda Rd. We tackled both the glazing and the box gutter above the glass canopy, working entirely on ropes, with no scaffold over the glass.",
  img=("stk-gutter-ropes", "Abseal technician on ropes installing a new stainless steel box gutter beside a glass canopy at 541 St Kilda Rd, Melbourne", "50% 55%"),
  body="""
<h2>The problem</h2>
<p>The entry atrium at The Alfred, 541 St Kilda Rd, had several ongoing leaks. Above it, a long box gutter runs between the building and a glazed canopy. The gutter was full of silt and debris, holding water against its joints, the old outlet had rusted through, and the flashing was faulty. Putting scaffold over the glass wasn't practical, so the whole job was done by rope access.</p>
<h2>Part 1: recaulking the atrium glazing</h2>
<p>We cut out the failed sealant on the atrium's glass panels and recaulked them, sealing the joints where water was getting past the glazing.</p>
<h2>Part 2: replacing the box gutter and flashing</h2>
<p>The gutter and flashing work was carried out by a licensed plumber on the Abseal team, working on ropes alongside our rope access technicians.</p>
<ul class="ticks">
  <li><b>Safe removal over glass</b>: the old box gutter and faulty flashing were removed on ropes, with exclusion zones set up directly below in case of falling debris.</li>
  <li><b>Clean-up</b>: debris cleared from the glass canopy and the lobby once the old gutter was out.</li>
  <li><b>Getting the fall right</b>: a tapered top hat installed under the gutter so it falls to the outlet instead of holding water.</li>
  <li><b>New stainless steel box gutter</b>: 16 metres long and 200 mm wide, with a new expansion joint to take the movement over that length.</li>
  <li><b>New flashing</b>: 18 metres of new Colorbond hanging flashing.</li>
  <li><b>Built to last</b>: stainless steel fixings throughout, and every joint in the gutter and flashing sealed under and over.</li>
  <li><b>Sealed to the glass</b>: the gutter's return edge sealed to the underside of the existing glass with Dowsil 795 structural silicone.</li>
</ul>
<h2>Why the details matter</h2>
<p>A box gutter beside glazing has very little room for error. Without enough fall it holds water against its joints; without an expansion joint, a 16 metre run of metal moves enough to tear its seals; and the joint between gutter and glass has to stay bonded through years of sun and movement. That's why we used stainless steel for the gutter and fixings, and a structural silicone made for glazing on the edge that meets the glass.</p>
<p>Related: <a href="/gutter-leak-repairs">box gutter leak repairs</a>, <a href="/skylight-leak-repairs">skylight and atrium leaks</a> and <a href="/caulking">caulking &amp; sealant replacement</a>.</p>
""",
  gallery=[("stk-gutter-before", "Before: gutter full of debris", "50% 60%"),
           ("stk-gutter-rust", "Rusted-out old outlet", "50% 45%"),
           ("stk-gutter-ropes", "Installing the new gutter on ropes", "50% 55%"),
           ("stk-gutter-after", "After: the finished gutter run", "50% 60%"),
           ("stk-gutter-outlet", "New outlet and corner, sealed", "45% 50%"),
           ("stk-gutter-joint", "Gutter joint lapped and sealed", "50% 55%")],
  faq=[
   ("Can a box gutter over a glass canopy be replaced without scaffold?", "Yes. At 541 St Kilda Rd we removed and replaced the whole gutter on ropes, with exclusion zones below, so nothing had to be built over the glass."),
   ("Why use a tapered top hat under a box gutter?", "It packs the gutter up to a consistent fall, so water runs to the outlet instead of sitting against the joints."),
   ("Why does a long box gutter need an expansion joint?", "Metal gutters expand and contract with temperature. Over a long run, that movement can tear sealed joints unless an expansion joint takes it up."),
   ("Why use structural silicone where the gutter meets the glass?", "That joint has to stay bonded to glass through constant sun and movement. A structural glazing silicone is made for exactly that job."),
  ]),
 dict(slug="projects/gilson-college", parent="leak-detection", nav="Case study: Gilson College", case=True,
  title="Glass Atrium Leak Repairs, Gilson College | Rope Access Recaulking | Abseal",
  desc="Case study: a leaking sloped glass atrium at Gilson College, Victoria. Abseal recaulked the glazing by rope access, replacing the failing sealant with Dowsil 795, a UV-stable, durable silicone.",
  eyebrow="Case study · Gilson College, Victoria",
  h1="Glass atrium <em>leak</em> repairs",
  lead="The large sloped glass atrium at Gilson College had several leaks. We recaulked the glazing on ropes, replacing the failing sealant with a silicone made to last in full sun, and the atrium has stayed dry since.",
  img=("gilson-ropes", "Abseal rope access technician in hi-vis working across the sloped glass atrium at Gilson College", "50% 35%"),
  body="""
<h2>The problem</h2>
<p>Gilson College has a large sloped glass atrium: rows of glass panels set in glazing bars, running from the base wall up to the roofline. Several leaks were coming through the glazing. The sealant along the glazing bars and joints had broken down after years of direct sun and rain, and water was finding its way inside.</p>
<h2>Why rope access</h2>
<p>Setting up scaffold or EWPs across the whole sloped face would have been slow, costly and disruptive for the school. Instead we rigged ropes from the top of the atrium and worked our way down and across the glass, reaching every joint from the ropes.</p>
<h2>What we did</h2>
<ul class="ticks">
  <li><b>Cut out the failing sealant</b> along the glazing bars and joints.</li>
  <li><b>Prepared every joint</b> so the new sealant had clean, sound surfaces to bond to.</li>
  <li><b>Recaulked with Dowsil 795</b>, a very UV-stable and durable silicone used for structural glazing and weatherproofing.</li>
</ul>
<h2>Why the sealant choice matters</h2>
<p>Sloped glazing gets it worse than a vertical wall. It takes the full force of the sun all day, and rain runs straight down the joints instead of off them. A general-purpose sealant will crack and lose adhesion here within a few years. That's why we chose a high-performance glazing silicone built for UV exposure and movement. Choosing the wrong product is an expensive mistake on a glass roof, because you pay for access all over again.</p>
<h2>The result</h2>
<p>The atrium has stayed dry since the recaulk.</p>
<p>Related: <a href="/skylight-leak-repairs">skylight and atrium leaks</a>, <a href="/caulking">caulking &amp; sealant replacement</a> and the <a href="/projects/541-st-kilda-rd">541 St Kilda Rd case study</a>.</p>
""",
  gallery=[("gilson-recaulk", "Recaulking the glazing joints on ropes", "50% 40%", "Abseal technician on ropes recaulking glazing joints on the Gilson College atrium, with sealant gun and bucket"),
           ("gilson-ropes", "Working across the sloped glass", "50% 35%", "Abseal rope access technician working across the sloped glass atrium at Gilson College"),
           ("gilson-rigged", "Ropes rigged over the atrium", "50% 45%", "Ropes rigged from the top of the sloped glass atrium at Gilson College, with gear laid out on the lawn"),
           ("gilson-atrium", "The sloped glass atrium", "50% 50%", "The sloped glass atrium at Gilson College with its glazing bars"),
           ("gilson-atrium-2", "Glazing bars and joints along the atrium", "50% 50%", "Close view of the glazing bars and joints along the Gilson College atrium")],
  faq=[
   ("Can you recaulk a sloped glass roof without scaffold?", "Yes. We rig ropes from the top of the atrium and work down and across the glass on them, so there's no scaffold or EWP to set up across the whole face."),
   ("What sealant did you use on the Gilson College atrium?", "Dowsil 795, a very UV-stable and durable silicone used for structural glazing and weatherproofing. It suits joints that take full sun and movement."),
   ("Why do glass atriums leak?", "Usually because the sealant along the glazing bars and joints has broken down from UV and movement. Failed glazing seals, flashings at the top and bottom, and gutters can also be the cause, so we confirm the source first."),
  ]),
 dict(slug="projects/northland-shopping-centre", parent="leak-detection", nav="Case study: Northland Shopping Centre", case=True,
  title="Glass Dome Leak Repair & Anchor Certification, Northland Shopping Centre | Abseal",
  desc="Case study: a persistent leak through the glass dome above the cinemas at Northland Shopping Centre, traced to a missing top section and sealed with a UV-stable membrane. Plus new anchors installed, tested and certified.",
  eyebrow="Case study · Northland Shopping Centre, Victoria",
  h1="Glass dome leak <em>investigation</em> &amp; repair",
  lead="The glass dome above the cinemas at Northland Shopping Centre had a persistent leak. We went up to find out why, found the top of the dome was missing, and fixed it. It has stayed dry since.",
  img=("nland-cap-done", "Abseal technician on the Northland Shopping Centre glass dome beside the new UV-stable membrane cover at its apex", "50% 45%"),
  body="""
<h2>The problem</h2>
<p>A persistent leak was coming through the large glass dome over the cinema foyer at Northland Shopping Centre, a busy public space with a large sculpture suspended under the glass.</p>
<h2>What we found</h2>
<p>When we investigated on top of the dome, we found the cause: the top section of the dome had been removed at some point, most likely by accident during earlier work, leaving an open void right at the apex. No amount of resealing around the glazing would have stopped water getting in through a hole at the top.</p>
<h2>How we fixed it</h2>
<ul class="ticks">
  <li><b>Measured the opening</b>: we took the diameter of the void at the top of the dome.</li>
  <li><b>Made a cover</b>: a rigid board cut to the exact diameter to close the void.</li>
  <li><b>Primed it</b> so the membrane would bond properly.</li>
  <li><b>Waterproofed it</b>: two coats of Pasco Aquaproof 110, a UV-stable liquid membrane, so the cover can sit in full sun on top of the dome.</li>
</ul>
<h2>The result</h2>
<p>The dome has stayed dry since the cover went on.</p>
<p>It's a good example of why we investigate before we quote. The leak wasn't a sealant failure at all, so a standard recaulk would have cost money and fixed nothing.</p>
<h2>Second job: anchors for the food court glazing</h2>
<p>We were also engaged to install new anchor points so other contractors could safely apply window tinting to the glazing above the food court.</p>
<ul class="ticks">
  <li><b>New anchors installed</b> in the positions the tinting work needed.</li>
  <li><b>Load tested</b> on site with a hydraulic anchor tester and digital gauge.</li>
  <li><b>Tagged and certified</b>, ready for the tinting contractors to use.</li>
</ul>
<p>Related: <a href="/skylight-leak-repairs">skylight, atrium and dome leaks</a>, <a href="/leak-detection">leak detection</a> and <a href="/height-safety">height safety &amp; anchor certification</a>.</p>
""",
  gallery=[("nland-void", "The open void at the top of the dome", "50% 50%", "The open void at the apex of the Northland glass dome where the top section had been removed"),
           ("nland-void-seal", "Sealing around the opening", "50% 40%", "Abseal technician applying sealant around the open top of the Northland glass dome"),
           ("nland-priming", "Priming the new cover", "50% 50%", "Abseal technician priming the new cover fitted over the top of the Northland glass dome"),
           ("nland-cap-primed", "Cover primed and ready for membrane", "50% 45%", "Primed cover on the apex of the Northland glass dome before the membrane coats"),
           ("nland-cap-done-2", "Finished: two coats of UV-stable membrane", "50% 45%", "Finished cover on the Northland glass dome with two coats of UV-stable membrane"),
           ("nland-tech-above", "Working on the dome, seen from below", "50% 50%", "View from inside the cinema foyer looking up at an Abseal technician working on the glass dome"),
           ("nland-dome-inside", "The dome over the cinema foyer", "50% 40%", "The glass dome over the Northland cinema foyer, seen from inside"),
           ("nland-pull-test", "Pull testing a new anchor", "50% 45%", "Hydraulic anchor tester with digital gauge pull testing a new anchor at Northland"),
           ("nland-anchors", "New anchors, tagged and certified", "50% 40%", "Two new eyebolt anchors with certification tags on a wall at Northland Shopping Centre")],
  faq=[
   ("Why couldn't the dome leak be fixed by resealing?", "Because the water wasn't getting through a failed seal. The top section of the dome was missing, leaving an open void. The fix was to cover the void and waterproof it."),
   ("What membrane did you use on the cover?", "Two coats of Pasco Aquaproof 110, a UV-stable liquid membrane, over a primer. It's suited to exposed areas that take full sun."),
   ("Can you install anchors so other contractors can work safely?", "Yes. At Northland we installed new anchor points, load tested them and tagged and certified them so the tinting contractors could work on the food court glazing."),
  ]),
]

ALL_BY_SLUG = {**SVC_BY_SLUG, **{t['slug']: t for t in TOPICS}, **{c['slug']: c for c in CASES}}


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
          <li><a href="/strata-services">For strata managers</a></li>
          <li><a href="/guides">Guides &amp; help</a></li>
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
<link rel="stylesheet" href="/css/site.css?v=7">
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
    parent = SVC_BY_SLUG.get(s.get("parent")) if s.get("parent") else None
    qslug = parent["slug"] if parent else (s["slug"] if s["slug"] in SVC_BY_SLUG else "")
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": re.sub("<.*?>", "", html.unescape(s["h1"])),
         "description": s["desc"], "image": f"{SITE}/img/{s['img'][0]}.webp", "url": SITE + path, "mainEntityOfPage": SITE + path,
         "publisher": BUSINESS_REF | {"@type": "Organization", "name": "Abseal Pty Ltd", "logo": f"{SITE}/img/abseal-logo.png"}}
        if s.get("case") else
        {"@context": "https://schema.org", "@type": "Service", "name": re.sub("<.*?>", "", html.unescape(s["h1"])),
         "serviceType": s["nav"], "description": s["desc"], "url": SITE + path,
         "provider": BUSINESS_REF | {"@type": "GeneralContractor", "name": "Abseal Pty Ltd", "telephone": PHONE_INTL, "url": SITE + "/"},
         "areaServed": [{"@type": "City", "name": "Melbourne"}, {"@type": "State", "name": "Victoria"}]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}] + ([{"@type": "ListItem", "position": 2, "name": parent["nav"], "item": SITE + "/" + parent["slug"]}] if parent else []) + [
            {"@type": "ListItem", "position": 3 if parent else 2, "name": s["nav"], "item": SITE + path}]},
        faq_ld(s["faq"]),
    ]
    img, alt, pos = s["img"]
    gallery = "".join(f'<figure>{img_tag(n, p[1] if len(p) > 1 else c, (p or ["50% 50%"])[0])}<figcaption>{html.escape(c)}</figcaption></figure>' for n, c, *p in s["gallery"])
    faq = "".join(f'      <details class="rv"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>\n' for q, a in s["faq"])
    side_links = "".join(f'<li><a href="/{o["slug"]}">{html.escape(o["nav"])}</a></li>' for o in others)
    quote_link = f"/?service={qslug}#contact" if qslug else "/#contact"
    crumb_mid = f'<a href="/{parent["slug"]}">{html.escape(parent["nav"])}</a><span>/</span>' if parent else ""
    return head(s["title"], s["desc"], path, img, ld) + header() + f"""
<main id="main">
<div class="p-hero">
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span>{crumb_mid}{html.escape(s["nav"])}</nav>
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


def guide_page(g):
    path = "/" + g["slug"]
    img, alt, pos = g["img"]
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": re.sub("<.*?>", "", html.unescape(g["h1"])),
         "description": g["desc"], "image": f"{SITE}/img/{img}.webp", "datePublished": TODAY, "dateModified": TODAY,
         "author": {"@type": "Person", "name": "Michael Kostal", "jobTitle": "Managing Director", "worksFor": BUSINESS_REF},
         "publisher": BUSINESS_REF | {"@type": "Organization", "name": "Abseal Pty Ltd", "logo": f"{SITE}/img/abseal-logo.png"},
         "mainEntityOfPage": SITE + path},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides"},
            {"@type": "ListItem", "position": 3, "name": g["nav"], "item": SITE + path}]},
        faq_ld(g["faq"]),
    ]
    faq = "".join(f'      <details class="rv"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>\n' for q, a in g["faq"])
    lookup = ALL_BY_SLUG | {x["slug"]: x for x in GUIDES}
    rel = "".join(f'<li><a href="/{r}">{html.escape(lookup[r]["nav"])}</a></li>' for r in g["related"])
    return head(g["title"], g["desc"], path, img, ld) + header() + f"""
<main id="main">
<div class="p-hero">
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/guides">Guides</a><span>/</span>Guide</nav>
      <p class="eyebrow">Guide · Abseal Pty Ltd</p>
      <h1>{g["h1"]}</h1>
      <p class="lead">{g["lead"]}</p>
      <p class="byline">By Michael Kostal, Managing Director · Updated {datetime.date.today().strftime("%B %Y")}</p>
    </div>
    <div class="p-hero-img">{img_tag(img, alt, pos, lazy=False)}</div>
  </div>
</div>
<section class="p-body">
  <div class="wrap">
    <article class="prose">
{g["body"]}
    </article>
    <aside class="side">
      <div class="side-cta">
        <h3>Need a hand?</h3>
        <p>Talk to us about your building. Quotes are obligation-free.</p>
        <a class="btn btn-orange" href="/#contact">Request a quote</a>
        <a class="side-line" href="tel:0438757622">{ICON_PHONE}{PHONE}</a>
        <a class="side-line" href="{MAILTO}">{ICON_MAIL}{EMAIL}</a>
      </div>
      <div class="side-list"><h3>Related</h3><ul>{rel}</ul></div>
    </aside>
  </div>
</section>
<section class="faq">
  <div class="wrap">
    <div class="sec-head rv"><div class="tick" aria-hidden="true"></div><h2>Quick answers</h2></div>
    <div class="faq-list">
{faq}    </div>
  </div>
</section>
</main>

""" + footer() + COMMON_JS + "\n</body>\n</html>\n"

def guides_index():
    items = "".join(f'<div class="why-card"><b><a href="/{g["slug"]}" style="text-decoration:none">{html.escape(g["nav"])}</a></b><span>{html.escape(g["desc"])}</span></div>' for g in GUIDES)
    tops = "".join(f'<div class="why-card"><b><a href="/{t["slug"]}" style="text-decoration:none">{html.escape(t["nav"])}</a></b><span>{html.escape(t["desc"])}</span></div>' for t in TOPICS)
    body = f"""
<main id="main">
<div class="p-hero"><div class="wrap" style="grid-template-columns:1fr"><div>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span>Guides</nav>
  <h1>Guides &amp; <em>help</em></h1>
  <p class="lead">Straight answers on leaks, glazing and height safety from the team at Abseal.</p>
</div></div></div>
<section><div class="wrap">
  <div class="sec-head"><div class="tick" aria-hidden="true"></div><h2>Guides</h2></div>
  <div class="why-grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">{items}</div>
  <div class="sec-head" style="margin-top:64px"><div class="tick" aria-hidden="true"></div><h2>Common problems we fix</h2></div>
  <div class="why-grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">{tops}</div>
</div></section>
</main>

"""
    return head("Guides — Leaks, Glazing & Height Safety | Abseal Pty Ltd", "Plain-English guides on window and building leaks, glass replacement and roof anchor inspections from Abseal Pty Ltd, Melbourne.", "/guides", None, []) + header() + body + footer() + COMMON_JS + "\n</body>\n</html>\n"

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
    urls = [("/", "1.0")] + [("/" + s["slug"], "0.9") for s in SERVICES] + [("/" + t["slug"], "0.8") for t in TOPICS] + [("/" + c["slug"], "0.7") for c in CASES] + [("/guides", "0.6")] + [("/" + g["slug"], "0.6") for g in GUIDES] + [("/privacy", "0.3")]
    rows = []
    for u, pr in urls:
        f = ROOT / ("index.html" if u == "/" else u.lstrip("/") + ".html")
        imgs = []
        if f.exists():
            txt = f.read_text()
            for m in re.finditer(r'<img src="/?(img/[^"?]+\.(?:webp|jpg|png))"[^>]*?alt="([^"]*)"', txt):
                src, alt = m.group(1), m.group(2)
                if "logo" in src or src in [i[0] for i in imgs]: continue
                imgs.append((src, alt))
        im = "".join(f"<image:image><image:loc>{SITE}/{src}</image:loc></image:image>" for src, alt in imgs[:20])
        rows.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{im}</url>\n")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "".join(rows) + "</urlset>\n"

def llms():
    lines = ["# Abseal Pty Ltd", "",
             "> Victorian rope access company (est. 2010, based in Boronia VIC) specialising in glass replacement and leak detection, plus caulking and sealants, waterproofing and height safety anchor inspection and certification. Partners with leading Melbourne glass replacement and strata companies. Services Melbourne and all of Victoria.",
             "", f"Phone: {PHONE} · Email: {EMAIL} · ABN 65 140 317 577", "", "## Services", ""]
    lines += [f"- [{s['nav']}]({SITE}/{s['slug']}): {s['desc']}" for s in SERVICES]
    lines += ["", "## Common problems", ""] + [f"- [{t['nav']}]({SITE}/{t['slug']}): {t['desc']}" for t in TOPICS]
    lines += ["", "## Case studies", ""] + [f"- [{c['nav']}]({SITE}/{c['slug']}): {c['desc']}" for c in CASES]
    lines += ["", "## Guides", ""] + [f"- [{g['nav']}]({SITE}/{g['slug']}): {g['desc']}" for g in GUIDES]
    lines += ["", "## Company", "", f"- [Home]({SITE}/): overview, projects, FAQ and enquiry form", f"- [Privacy]({SITE}/privacy)", ""]
    return "\n".join(lines)

def main():
    for s in SERVICES:
        (ROOT / f"{s['slug']}.html").write_text(service_page(s))
    for t in TOPICS:
        (ROOT / f"{t['slug']}.html").write_text(service_page(t))
    (ROOT / "projects").mkdir(exist_ok=True)
    for c in CASES:
        (ROOT / f"{c['slug']}.html").write_text(service_page(c))
    (ROOT / "guides").mkdir(exist_ok=True)
    for g in GUIDES:
        (ROOT / f"{g['slug']}.html").write_text(guide_page(g))
    (ROOT / "guides.html").write_text(guides_index())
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
