# Generates the four static pages from shared partials. Run: python3 build.py
EMAIL="Operations@vectorsol.in"
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=IBM+Plex+Mono:wght@500&family=Inter+Tight:wght@400;500;600&display=swap">'
MARK='<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" fill="#0B1B3A"/><path d="M7 8l9 17 9-17" fill="none" stroke="#F6F4EF" stroke-width="3"/><circle cx="16" cy="25" r="3" fill="#FF5A1F"/></svg>'
ARR='<span class="arr" aria-hidden="true">→</span>'

PROJECTS=[
 dict(slug="boring-foods",name="Boring Foods Company",url="https://boringfoodscompany.com/",cat="E-commerce · Food & Wellness",
  short="Online store for single-origin, lab-tested Indian spices and superfoods, with bundles, a pack-picker quiz and published lab reports.",
  long="The storefront for The Boring Foods Company, a brand selling single-origin Lakadong turmeric, ashwagandha and moringa. The site pairs a shop with proof: every batch's lab report is published, and visitors can explore benefits by week, take a two-step quiz to find their pack, and browse recipes.",
  hl=["Product catalogue with goal-based bundles (immunity, calm and sleep, fitness)","Lab reports page for batch-level transparency","Interactive “Which boring is yours?” product quiz","Recipe content with short videos linked to products","Cart drawer, reviews and a newsletter sign-up offer"]),
 dict(slug="startree-fractions",name="Star Tree Fractions",url="https://startreefractions.com/",cat="Talent Marketplace · Finance",
  short="A talent marketplace connecting companies with senior finance professionals for part-time, interim and fractional roles.",
  long="A platform positioned as a marketplace for fractional finance talent, serving businesses preparing for IPOs, SAP implementations, M&A or FP&A work. It explains the model, how engagements work, and routes professionals and employers into separate flows.",
  hl=["Dedicated service pages: Interim Finance, StarEves and For Corporate","Login and registration with separate candidate and employer tracks","Candidate registration capturing expertise, experience and CV upload","Four-step “How it works” engagement explainer","Built on WordPress (visible in the site’s own markup)"]),
 dict(slug="dispazio",name="Dispazio",url="https://dispazio.in/",cat="Retail · Furniture & Interiors",
  short="Showroom website for a Hyderabad Italian-design furniture and décor studio, with collections, catalogues and studio visits.",
  long="The online presence of Di Spazio, “The Shape of Luxury”, a furniture and décor studio in Hyderabad. It presents collections by room and category, a China sourcing and catalogue service, a children’s corner, client stories, and ways to enquire or visit the Experience Studio.",
  hl=["Collections organised across furniture, artifacts and décor, and lighting","Extended catalogue for sourcing from China, opening in a new tab","Wishlist with an enquiry flow","Experience Studio, directions, call and WhatsApp contact points","Client stories and an Instagram feed section"]),
]

def head(title,desc,path,page):
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0B1B3A">
<meta property="og:type" content="website"><meta property="og:site_name" content="Vector Sol">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="assets/css/styles.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap bar">
<a class="brand" href="index.html" aria-label="Vector Sol home">{MARK}<span>VECTOR <b>SOL</b></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="site-nav" aria-label="Toggle menu"><span></span></button>
<nav class="nav" id="site-nav" aria-label="Primary"><ul>
{"".join(f'<li><a href="{h}"{" aria-current=\"page\"" if k==page else ""}>{t}</a></li>' for k,h,t in [("home","index.html","Home"),("about","about.html","About"),("work","past-implementations.html","Past Implementations"),("contact","contact.html","Contact")])}
</ul></nav></div></header>
<main id="main">'''

FOOT=f'''</main>
<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><a class="brand" href="index.html">{MARK}<span>VECTOR <b>SOL</b></span></a><p style="max-width:38ch">A technology implementation and development company helping businesses build, integrate and scale their digital systems.</p></div>
<div><h4>Navigate</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="past-implementations.html">Past Implementations</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Services</h4><ul><li><a href="index.html#services">Salesforce</a></li><li><a href="index.html#services">Shopify</a></li><li><a href="index.html#services">WordPress</a></li><li><a href="index.html#services">Full-Stack Development</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
</div>
<div class="foot-bottom"><span>© <span id="yr">2026</span> Vector Sol. All rights reserved.</span><span>Technology Implementation &amp; Digital Solutions</span></div>
</div></footer>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
<script src="assets/js/main.js" defer></script>
</body></html>'''

def band():
    return f'''<section class="band"><div class="wrap"><h2>Let’s build something that moves your business forward.</h2><a class="btn" href="contact.html"><span>Start a conversation</span>{ARR}</a></div></section>'''

def shot(p,eager=False):
    return f'''<div class="shot"><img alt="Website preview of {p["name"]}" width="1280" height="900" {"" if eager else 'loading="lazy"'} decoding="async" data-site="{p["url"]}" data-local="assets/screens/{p["slug"]}.jpg"><div class="fallback">{p["name"]}<br>Preview unavailable. Visit the live site.</div></div>'''

def proj_card(p,i):
    return f'''<a class="proj reveal" style="--d:{i*.1}s" href="{p["url"]}" target="_blank" rel="noopener noreferrer" aria-label="{p["name"]} — visit website (opens in new tab)">
{shot(p)}<div class="proj-body"><span class="tag">{p["cat"]}</span><h3>{p["name"]}</h3><p>{p["short"]}</p><span class="visit">Visit Website <span class="arr" aria-hidden="true">↗</span></span></div></a>'''

# ---------- HERO SVG ----------
nodes=[(300,300,34,"c"),(110,150,14,""),(500,120,18,""),(520,330,12,""),(420,500,16,""),(160,440,20,""),(300,90,9,""),(80,320,9,"")]
edges=[(0,1),(0,2),(0,3),(0,4),(0,5),(1,6),(6,2),(2,3),(3,4),(4,5),(5,7),(7,1)]
svg='<svg viewBox="0 0 600 600" role="img" aria-label="Connected nodes representing an integrated technology ecosystem"><g data-depth="14">'
for a,b in edges:
    svg+=f'<line class="flow" x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="#0B1B3A" stroke-opacity=".55" stroke-width="1.5"/>'
svg+='</g><g data-depth="26"><circle cx="300" cy="300" r="150" fill="none" stroke="#0B1B3A" stroke-opacity=".18"/><circle cx="300" cy="300" r="235" fill="none" stroke="#0B1B3A" stroke-opacity=".12" stroke-dasharray="2 8"/></g>'
svg+='<g data-depth="38">'
for i,(x,y,r,k) in enumerate(nodes):
    if k=="c":
        svg+=f'<circle class="pulse" cx="{x}" cy="{y}" r="{r}" fill="#FF5A1F"/><rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#FF5A1F"/><path d="M{x-14} {y-12}l14 24 14-24" fill="none" stroke="#F6F4EF" stroke-width="5"/>'
    else:
        shape=f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#0B1B3A" transform="rotate(45 {x} {y})"/>' if i%2 else f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F6F4EF" stroke="#0B1B3A" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="{max(r//3,3)}" fill="#FF5A1F"/>'
        svg+=f'<g class="float d{i%3+1}">{shape}</g>'
svg+='</g></svg>'

# ---------- SERVICE ICONS ----------
ico_sf='<svg class="ico" viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="28" cy="28" r="6"/><circle cx="10" cy="14" r="4"/><circle cx="46" cy="14" r="4"/><circle cx="10" cy="44" r="4"/><circle cx="46" cy="44" r="4"/><path d="M13 17l11 8M43 17L32 25M13 41l11-8M43 41L32 31"/></svg>'
ico_sh='<svg class="ico" viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M10 18h36l-3 28H13z"/><path d="M20 18v-3a8 8 0 0116 0v3"/><path d="M22 30l6 6 8-10"/></svg>'
ico_wp='<svg class="ico" viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="6" y="9" width="44" height="38"/><path d="M6 19h44"/><path d="M14 29h14M14 36h20"/><rect x="36" y="27" width="8" height="12"/></svg>'
ico_fs='<svg class="ico" viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M20 18L8 28l12 10M36 18l12 10-12 10"/><path d="M32 12L24 44"/></svg>'

def svc(cls,idx,ico,title,desc,items):
    return f'''<article class="svc {cls} reveal"><div style="display:flex;justify-content:space-between;align-items:flex-start"><span class="idx">{idx}</span>{ico}</div><h3>{title}</h3><p>{desc}</p><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul></article>'''

# ---------- INDEX ----------
index=head("Vector Sol | Technology Implementation & Digital Solutions","Vector Sol helps businesses implement, develop, integrate and scale their technology: Salesforce, Shopify, WordPress and full-stack applications.","index.html","home")
index+=f'''
<section class="hero"><div class="grid-bg" aria-hidden="true"></div><div class="wrap hero-grid">
<div><span class="eyebrow">Technology Implementation &amp; Digital Solutions</span>
<h1>Turning Technology Into <em>Business Possibilities.</em></h1>
<p class="lede">From Salesforce implementation and e-commerce development to custom digital applications, Vector Sol helps businesses build, optimize, and scale their technology ecosystem.</p>
<div class="cta-row"><a class="btn" href="#services"><span>Explore Our Capabilities</span>{ARR}</a><a class="btn ghost" href="#work"><span>View Our Work</span></a></div>
<div class="hero-meta"><span>Salesforce</span><span>Shopify</span><span>WordPress</span><span>Full-Stack</span></div></div>
<div class="hero-art">{svg}</div></div></section>

<section class="section" id="services"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">What we do</span><h2>Technology Solutions. Implemented With Purpose.</h2></div><p class="lede">Four focused disciplines, one implementation mindset: understand the business need, then build the system that serves it.</p></div>
<div class="svc-grid">
{svc("svc-a","A / 01",ico_sf,"Salesforce Solutions","Implementations and customizations that fit how your teams really sell, serve and operate.",["Salesforce CRM Implementation","Custom Salesforce Development","Workflow Automation","CRM Customization","Business Process Optimization","Salesforce Integrations"])}
{svc("svc-b","B / 02",ico_sh,"Shopify Development","Stores built to sell, shaped around your brand and the way you run your catalogue.",["Shopify Store Development","Custom Shopify Themes","E-commerce Customization","Third-party Integrations","Store Optimization"])}
{svc("svc-c","C / 03",ico_wp,"WordPress Development","Corporate websites that are fast, maintainable and easy for your team to manage.",["Corporate Website Development","Custom WordPress Themes","Website Redesign","Plugin Integration","Performance Optimization"])}
{svc("svc-d","D / 04",ico_fs,"Full-Stack Application Development","Custom applications, from the interface to the database, delivered end to end.",["Custom Web Applications","Frontend Development","Backend Development","API Development and Integration","Database Architecture","End-to-End Application Development"])}
</div></div></section>

<section class="section why"><div class="wrap"><span class="eyebrow">Why Vector Sol</span><h2 style="max-width:18ch">Beyond Development. We Build Solutions That Work.</h2>
<ol class="why-list">
<li class="reveal"><span class="n">01</span><h3>Implementation-focused</h3><p>We are built around getting systems live and working, not just designed on paper.</p></li>
<li class="reveal"><span class="n">02</span><h3>Business-first thinking</h3><p>Every technical decision starts from the business outcome it needs to support.</p></li>
<li class="reveal"><span class="n">03</span><h3>Tailored solutions</h3><p>Platforms configured and extended to your processes rather than the other way round.</p></li>
<li class="reveal"><span class="n">04</span><h3>Scalable architecture</h3><p>Foundations that can grow with your operations, integrations and traffic.</p></li>
<li class="reveal"><span class="n">05</span><h3>End-to-end execution</h3><p>From requirements through build and integration to launch, under one roof.</p></li>
</ol></div></section>

<section class="section" id="work"><div class="wrap">
<div class="proj-head"><div><span class="eyebrow">Selected work</span><h2>Ideas Into Implementations.</h2></div><p class="lede" style="margin:0">Explore selected digital experiences and implementations delivered across different industries.</p></div>
<div class="proj-grid">{"".join(proj_card(p,i) for i,p in enumerate(PROJECTS))}</div>
<div class="center"><a class="btn" href="past-implementations.html"><span>Explore All Implementations</span>{ARR}</a></div>
</div></section>
{band()}
'''+FOOT

# ---------- ABOUT ----------
caps=[("Salesforce","CRM implementation, customization, automation and integrations."),("Shopify","Store builds, custom themes, customization and third-party integrations."),("WordPress","Corporate sites, custom themes, redesigns and performance work."),("Full-Stack","Web applications, APIs, backend, frontend and database architecture.")]
about=head("About | Vector Sol","Vector Sol is a technology implementation and development company translating business ideas into practical, scalable digital solutions.","about.html","about")
about+=f'''
<section class="page-hero"><div class="wrap"><span class="eyebrow">About Vector Sol</span><h1>We Connect Business Needs With the Right Technology.</h1></div></section>
<section class="section"><div class="wrap about-grid">
<h2 class="reveal">Practical digital solutions, from idea to implementation.</h2>
<div class="reveal"><p class="lede" style="max-width:none;color:var(--charcoal)">Vector Sol is a technology implementation and development company focused on helping businesses translate ideas into practical digital solutions.</p>
<p>Our work spans CRM implementation, e-commerce platforms, content management systems, and custom application development.</p>
<p>We combine technical execution with an understanding of business requirements to build solutions that are functional, scalable, and aligned with business goals.</p>
<h3 style="margin:2.6rem 0 0">Technology capabilities</h3>
<div class="cap-grid">{"".join(f'<div class="cap"><h4>{t}</h4><p>{d}</p></div>' for t,d in caps)}</div>
<h3 style="margin:2.6rem 0 0">Our approach</h3>
<div class="principles"><div class="principle"><h4>Understand</h4><p>We start with the business need and the people who will use the system.</p></div><div class="principle"><h4>Implement</h4><p>We build and integrate with a focus on what works in practice.</p></div><div class="principle"><h4>Scale</h4><p>We structure solutions so they can grow as your requirements change.</p></div></div>
<h3 style="margin:2.6rem 0 .8rem">Our commitment</h3>
<p>Practical solutions over unnecessary complexity. Clear communication, tailored implementations, and technology that earns its place in your business.</p></div>
</div></section>
{band()}
'''+FOOT

# ---------- WORK ----------
work=head("Past Implementations | Vector Sol","Selected Vector Sol implementations: Boring Foods Company, Star Tree Fractions and Dispazio, across e-commerce, finance talent and retail.","past-implementations.html","work")
work+=f'''
<section class="page-hero"><div class="wrap"><span class="eyebrow">Past Implementations</span><h1>Ideas Into Implementations.</h1><p class="lede">Selected digital experiences delivered across different industries. Each preview below is the live website.</p></div></section>
<div class="wrap">
{"".join(f"""<article class="case"><div class="case-media reveal"><a href="{p['url']}" target="_blank" rel="noopener noreferrer" aria-label="Open {p['name']} in a new tab">{shot(p, i==0)}</a></div>
<div class="reveal"><div class="no">0{i+1} / 03</div><span class="tag">{p['cat']}</span><h2>{p['name']}</h2><p>{p['long']}</p>
<div class="hl-title">Visible on the live site</div><ul class="hl">{''.join(f'<li>{h}</li>' for h in p['hl'])}</ul>
<a class="btn" href="{p['url']}" target="_blank" rel="noopener noreferrer"><span>Visit Website</span><span class="arr" aria-hidden="true">↗</span></a></div></article>""" for i,p in enumerate(PROJECTS))}
<p class="note">Highlights describe features observable on each live website. We do not publish metrics or outcomes here.</p>
</div>
<div style="height:clamp(48px,8vw,96px)"></div>
{band()}
'''+FOOT

# ---------- CONTACT ----------
def fld(id,label,kind="text",req=True,msg="This field is required.",extra=""):
    star=' <span class="req" aria-hidden="true">*</span>' if req else ""
    r=" required" if req else ""
    if kind=="select":
        ctl=f'<select id="{id}" name="{id}"{r} aria-describedby="{id}-e"><option value="">Select a service</option>'+"".join(f'<option>{o}</option>' for o in ["Salesforce","Shopify","WordPress","Full-Stack Development","Other"])+'</select>'
    elif kind=="textarea":
        ctl=f'<textarea id="{id}" name="{id}"{r} aria-describedby="{id}-e"></textarea>'
    else:
        ctl=f'<input id="{id}" name="{id}" type="{kind}"{r} aria-describedby="{id}-e" {extra}>'
    return f'<div class="field"><label for="{id}">{label}{star}</label>{ctl}<div class="err" id="{id}-e">{msg}</div></div>'

contact=head("Contact | Vector Sol","Start a conversation with Vector Sol about Salesforce, Shopify, WordPress or full-stack development. Email Operations@vectorsol.in.","contact.html","contact")
contact+=f'''
<section class="page-hero"><div class="wrap"><span class="eyebrow">Contact</span><h1>Let’s Build Something That Moves Your Business Forward.</h1></div></section>
<section class="section"><div class="wrap contact-grid">
<div class="reveal"><p class="lede">Have a project in mind or looking to improve your existing technology ecosystem? Let’s start a conversation.</p>
<div class="mail-card"><span class="lbl">Email</span><a class="addr" href="mailto:{EMAIL}">{EMAIL}</a><a class="btn light" href="mailto:{EMAIL}"><span>Email Vector Sol</span>{ARR}</a></div></div>
<div class="reveal"><form id="contact-form" novalidate aria-describedby="form-note">
{fld("name","Name",extra='autocomplete="name"',msg="Please enter your name.")}
{fld("email","Business Email","email",extra='autocomplete="email"',msg="Please enter a valid email address.")}
{fld("company","Company Name",extra='autocomplete="organization"',msg="Please enter your company name.")}
{fld("service","Service Required","select",msg="Please choose a service.")}
{fld("message","Project Description","textarea",msg="Please describe your project.")}
<p class="form-note" id="form-note"><strong>How this form works:</strong> this website has no server-side form handling. Submitting opens your email app with your details prefilled, addressed to {EMAIL}. Nothing is sent until you press Send in your email app.</p>
<div id="form-status" class="status" role="status" aria-live="polite"></div>
<div><button class="btn" type="submit"><span>Prepare Email</span>{ARR}</button></div>
</form></div></div></section>
'''+FOOT

for f,c in [("index.html",index),("about.html",about),("past-implementations.html",work),("contact.html",contact)]:
    open(f,"w",encoding="utf-8").write(c)
print("built")
