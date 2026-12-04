# Builds the GitHub Pages site. Run:  python build.py
# Projects live in data/projects.json; everything else is in this file.
# Writes index.html, work/, resume/, contact/, 404.html, sitemap.xml, robots.txt.
import io, json, os, html, datetime

SITE = 'https://abujareedaaslam-dev.github.io'
MAIN = 'https://abujareeda.leadxpertai.com'
NAME = 'Abu Jareeda Aslam'
GITHUB = 'https://github.com/abujareedaaslam-dev'
LINKEDIN = 'https://www.linkedin.com/in/abu-jareeda-aslam-a250582a5'
BOOK = 'https://bookwithaj.leadxpertai.com'
WHATSAPP = 'https://wa.me/923030227777'
EMAIL = 'abujareedaaslamghl@gmail.com'
CERT = 'https://my-certificates.com/certificates/6b120a4e05c98f599ea1a541'
CV = MAIN + '/Abu-Jareeda-Aslam-CV.pdf?v=20261204b'

e = html.escape
projects = json.load(io.open('data/projects.json', encoding='utf-8'))
KINDS = {'ghl': 'GoHighLevel systems', 'ai': 'AI builds', 'web': 'Websites and tools'}
count = {k: sum(p['kind'] == k for p in projects) for k in KINDS}

GH_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48l-.01-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.9 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.56-1.11-4.56-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.64 0 0 .84-.27 2.75 1.02a9.5 9.5 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.37.2 2.39.1 2.64.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85l-.01 2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>'

NAV = [('/work/', 'Work'), ('/resume/', 'Resume'), ('/contact/', 'Contact')]


def page(path, title, desc, body, crumb=None):
    url = SITE + path
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{l}</a>' for h, l in NAV)
    person = {
        '@context': 'https://schema.org', '@type': 'Person', 'name': NAME, 'url': SITE + '/',
        'image': SITE + '/img/og.png', 'jobTitle': 'Certified GoHighLevel Admin, CRM Architect',
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Lahore', 'addressCountry': 'PK'},
        'sameAs': [GITHUB, LINKEDIN, MAIN, 'https://leadxpertai.com'],
    }
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/img/icon-192.png">
<link rel="preload" href="/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
<meta name="theme-color" content="#f5d9cc">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(person)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="{NAME}, home"><img src="/img/mark.webp" alt="" width="44" height="44"><span>abujareedaaslam-dev<i> / portfolio</i></span></a>
<nav aria-label="Main">{nav}</nav>
<a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book a call</a>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span>&copy; {datetime.date.today().year} {NAME} &middot; Lahore, Pakistan</span>
<nav aria-label="Elsewhere"><a href="{GITHUB}" rel="me noopener" target="_blank">GitHub</a><a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a><a href="{MAIN}" rel="me noopener" target="_blank">Full portfolio</a><a href="mailto:{EMAIL}">Email</a></nav>
</div></footer>
</body>
</html>
'''


def head(crumb, h1, lede):
    return f'''<section class="page-head"><div class="wrap">
<p class="mono crumb"><a href="/">Home</a> / {crumb}</p>
<h1 class="display">{h1}</h1>
<p>{lede}</p>
</div></section>'''


def card(p, level='h3'):
    tag, attrs = ('a', f' href="{e(p["href"])}" target="_blank" rel="noopener"') if p.get('href') else ('div', '')
    img = f'<img src="/{p["img"]}" alt="{e(p["title"])}" width="640" height="360" loading="lazy">' if p.get('img') else ''
    chips = ''.join(f'<li>{e(c)}</li>' for c in p['chips'])
    arrow = '<em>open ↗</em>' if p.get('href') else '<span>private</span>'
    return f'''<{tag} class="card" data-kind="{p["kind"]}"{attrs}>
<div class="card-bar"><span>{e(p["badge"])}</span>{arrow}</div>{img}
<div class="card-body"><{level}>{e(p["title"])}</{level}><p>{e(p["text"])}</p><ul class="chips">{chips}</ul></div>
</{tag}>'''


def band():
    return f'''<section class="band"><div class="wrap">
<p class="mono">Next step</p>
<h2 class="display">Leads in an inbox are not a system.</h2>
<p>Thirty minutes on your lead flow, end to end. You leave knowing exactly where it leaks, whether or not we work together.</p>
<div class="acts"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book a call</a><a class="btn line" href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp me ↗</a></div>
</div></section>'''


# --- home ------------------------------------------------------------------------
pick = [next(p for p in projects if p['title'] == t) for t in [
    'CRM & Pipeline Automation', 'A2P 10DLC & Trust Center Compliance', 'API & Webhook Integrations',
    'LeadXpert AI Team', 'GHL Builder', 'Lead Mailer']]
home = f'''<section class="hero"><div class="wrap">
<div>
<p class="mono">Certified GoHighLevel Admin &middot; Lahore, Pakistan</p>
<h1 class="display">CRM systems.<br>AI employees.<br><span class="flame">Shipped code.</span></h1>
<p class="lede">I&rsquo;m {NAME}. I build the GoHighLevel machine behind the revenue: funnels, pipelines, follow up and integrations that carry a lead from first click to paid client without anyone chasing it. Then I write the tools around it.</p>
<div class="acts"><a class="btn" href="/work/">See all {len(projects)} projects</a><a class="btn line" href="{GITHUB}" target="_blank" rel="me noopener">{GH_ICON} GitHub profile</a></div>
</div>
<figure><img src="/img/emblem.webp" alt="{NAME} emblem: Certified GoHighLevel Admin, Claude AI automation" width="720" height="720" fetchpriority="high"></figure>
</div></section>

<section class="figures" aria-label="What is on this site"><div class="wrap">
<div><b>{len(projects)}</b><span>Projects on this site</span></div>
<div><b class="flame">{count["ghl"]:02d}</b><span>GoHighLevel systems</span></div>
<div><b>{count["ai"]:02d}</b><span>AI builds</span></div>
<div><b>{count["web"]:02d}</b><span>Websites and tools</span></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><p class="mono">01 &middot; What I do</p><h2 class="display">Four kinds of <span class="flame">work</span></h2></div></div>
<div class="does">
<div><span class="n">01</span><h3>Full GoHighLevel builds</h3><p>Sub accounts, pipelines, funnels and workflows, all launch ready and documented so your team can run them.</p></div>
<div><span class="n">02</span><h3>Follow up that closes</h3><p>Instant follow up over SMS, email and AI chat, then booking, reminders, checkout and pipeline handoff. One lead, zero manual steps.</p></div>
<div><span class="n">03</span><h3>Vibe coding</h3><p>I describe the system, build it with AI, read what it wrote and ship it. Custom code, chatbots and agents.</p></div>
<div><span class="n">04</span><h3>AI employees</h3><p>A team of AI desks that research, write, post and report on a schedule, with a human in charge.</p></div>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><p class="mono">02 &middot; Selected work</p><h2 class="display">Six of the <span class="flame">{len(projects)}</span></h2></div><a class="more" href="/work/">All projects →</a></div>
<div class="cards">{''.join(card(p) for p in pick)}</div>
</div></section>

<section class="sec"><div class="wrap two">
<div><p class="mono">03 &middot; About</p><h2 class="display" style="font-size:clamp(2.2rem,5vw,3.6rem);margin-top:12px">The short <span class="flame">version</span></h2></div>
<div class="prose">
<p>I&rsquo;m a <b>Certified GoHighLevel Admin</b> and I lead every GoHighLevel system at the company I work for, from new client onboarding to quality control, so build standards hold across every account.</p>
<p>I use <b>AI assisted development with Claude</b> (five Claude Academy course badges from Anthropic) to build faster. Most of the tools on this site were made that way, including a team of AI employees that runs my own agency&rsquo;s daily operations.</p>
<p><a class="more" href="/resume/">Read the resume →</a> &nbsp; <a class="more" href="{MAIN}" target="_blank" rel="noopener">Full portfolio and case studies ↗</a></p>
</div>
</div></section>
{band()}'''

# --- work ------------------------------------------------------------------------
buttons = f'<button type="button" data-f="all" aria-pressed="true">All ({len(projects)})</button>' + ''.join(
    f'<button type="button" data-f="{k}" aria-pressed="false">{v} ({count[k]})</button>' for k, v in KINDS.items())
work = head('Work', f'{len(projects)} things I <span class="flame">built</span>',
            'GoHighLevel systems running on live client traffic, AI builds that run my own agency, and websites and tools. Cards marked private have no public link.') + f'''
<section class="sec"><div class="wrap">
<div class="filter" role="group" aria-label="Filter projects">{buttons}</div>
<div class="cards">{''.join(card(p, 'h2') for p in projects)}</div>
</div></section>
{band()}
<script>
document.querySelectorAll('.filter button').forEach(function (b) {{
  b.onclick = function () {{
    document.querySelectorAll('.filter button').forEach(function (x) {{ x.setAttribute('aria-pressed', x === b) }})
    document.querySelectorAll('.card').forEach(function (c) {{ c.classList.toggle('hide', b.dataset.f !== 'all' && c.dataset.kind !== b.dataset.f) }})
  }}
}})
</script>'''

# --- resume ----------------------------------------------------------------------
def row(when, title, org='', text='', items=(), extra=''):
    lis = ''.join(f'<li>{i}</li>' for i in items)
    return f'''<div class="row"><p class="when">{when}</p><div>{extra}<h3>{title}</h3>{f'<p class="org">{org}</p>' if org else ''}{f'<p>{text}</p>' if text else ''}{f'<ul>{lis}</ul>' if lis else ''}</div></div>'''

exp = ''.join([
    row('May 2026 to Present', 'Team Lead, GoHighLevel Expert', 'Grow Higher Marketing and Consulting',
        'Lahore, Pakistan, onsite. Own every GoHighLevel system, automation and client account across the company.',
        ['Build high converting websites, landing pages and complete funnel systems with AI assisted development.',
         'Architect CRM automation end to end: workflows, nurture sequences, calendar and payment flows.',
         'Run new client onboarding and mentor the team so build quality holds on every project.']),
    row('Apr 2026 to May 2026', 'Junior GoHighLevel CRM Expert', 'Grow Higher Marketing and Consulting',
        'Lahore, Pakistan, onsite. Built and optimised the automation layer behind live client campaigns.',
        ['Built and optimised automation workflows including email and SMS campaigns.',
         'Designed sales funnels and landing pages for live client campaigns.',
         'Integrated third party tools and managed multiple sales pipelines.']),
    row('Oct 2025 to Jan 2026', 'GoHighLevel Expert (Freelance)', 'Independent',
        'Remote. Delivered complete GoHighLevel setups for agencies: funnels, CRM workflows, calendars and integrations.',
        ['Connected Zapier and Make.com so every tool in the stack moved data on its own.',
         'Built AI chatbot solutions for client sub accounts.',
         'Organised agency sub accounts for scalable operations.']),
    row('Jun 2023 to Aug 2023', 'CRM Intern', 'The Monal Group',
        'Lahore, Pakistan, onsite. Supported customer relationship processes and client facing operations.'),
])
certs = ''.join([
    row('Dec 2026', 'HighLevel Admin Certification', 'HighLevel University',
        f'GoHighLevel&rsquo;s own admin exam, passed. Credential ID 6b120a4e05c98f599ea1a541. <a href="{CERT}" target="_blank" rel="noopener">Verify the certificate</a>.',
        extra=f'<a href="{CERT}" target="_blank" rel="noopener"><img class="badge-img" src="/img/highlevel-certified-admin.png" alt="HighLevel Admin Certification badge" width="150" height="150" loading="lazy"></a>'),
    row('Nov 2026', 'Claude Academy course badges', 'Anthropic',
        'Course completions, not a certification: Model Context Protocol, Evals, Claude Code in Action, Claude Code 101, Claude Platform 101.'),
])
edu = ''.join([
    row('Sep 2026 to Sep 2027', 'BSc (Hons) Business', 'University of Greater Manchester'),
    row('2020 to 2023', 'Pearson BTEC Level 5', 'Ivy College of Management and Sciences', 'HND, awarded by Pearson.'),
    row('Aug 2018 to Mar 2020', 'Intermediate', 'Forman Christian College'),
    row('2017 to 2018', 'Matriculation', 'Aims High The School System, Model Town, Lahore'),
])
SKILLS = {
    'GoHighLevel': ['GoHighLevel', 'CRM Automation', 'Sales Funnels', 'Workflow Builder', 'Sub Account Architecture'],
    'Automation & Integrations': ['Zapier', 'Make.com', 'API Integrations', 'Calendars & Booking', 'Payment Automation'],
    'Deliverability & Compliance': ['A2P 10DLC', 'Trust Center', 'SHAKEN/STIR', 'CNAM Caller ID', 'STOP / HELP Handling'],
    'AI & Development': ['AI Agents', 'AI Chatbots', 'AI Assisted Development', 'Next.js', 'TypeScript'],
    'Growth & Delivery': ['Email & SMS Campaigns', 'Lead Generation', 'Landing Pages', 'Onboarding', 'Team Leadership'],
}
skills = ''.join(f'<div><h3>{e(k)}</h3><ul class="chips">{"".join(f"<li>{e(i)}</li>" for i in v)}</ul></div>' for k, v in SKILLS.items())

def block(n, label, h2, inner):
    return f'<section class="sec"><div class="wrap"><div class="sec-head"><div><p class="mono">{n} &middot; {label}</p><h2 class="display">{h2}</h2></div></div>{inner}</div></section>'

resume = head('Resume', 'Resume, on one <span class="flame">page</span>',
              'Certified GoHighLevel Admin and team lead in Lahore. Experience, credentials you can verify, education and skills.') + \
    block('01', 'Experience', 'Where I have <span class="flame">worked</span>', f'<div class="rows">{exp}</div>') + \
    block('02', 'Credentials', 'What I can <span class="flame">prove</span>', f'<div class="rows">{certs}</div>') + \
    block('03', 'Education', 'Where I <span class="flame">studied</span>', f'<div class="rows">{edu}</div>') + \
    block('04', 'Skills', 'What I work <span class="flame">with</span>', f'<div class="skills">{skills}</div><p style="margin-top:32px"><a class="btn" href="{CV}" target="_blank" rel="noopener">Download CV (PDF)</a></p>') + band()

# --- contact ---------------------------------------------------------------------
LINKS = [
    ('Book a call', 'bookwithaj.leadxpertai.com', BOOK, 'plain'),
    ('WhatsApp', '+92 303 0227777', WHATSAPP, ''),
    ('Email', EMAIL, 'mailto:' + EMAIL, 'plain'),
    ('GitHub', 'abujareedaaslam-dev', GITHUB, 'plain'),
    ('LinkedIn', NAME, LINKEDIN, ''),
    ('Full portfolio', 'abujareeda.leadxpertai.com', MAIN, 'plain'),
    ('Company', 'leadxpertai.com', 'https://leadxpertai.com', 'plain'),
]
links = ''.join(f'<li><a href="{h}"{"" if h.startswith("mailto") else " target=\"_blank\" rel=\"me noopener\""}><small>{l}</small><span class="{c}">{e(v)}</span><b aria-hidden="true">↗</b></a></li>' for l, v, h, c in LINKS)
contact = head('Contact', 'Let&rsquo;s find the <span class="flame">leak</span>',
               'If leads are landing in an inbox and follow up depends on someone remembering, there is a system waiting to be built.') + f'''
<section class="sec"><div class="wrap">
<div class="prose" style="margin-bottom:44px"><p>I map the current lead flow end to end, build it inside GoHighLevel, register it for A2P so the messages actually land, launch it on live traffic and hand it over documented: named folders, numbered workflows and labelled sources, so your team can run it without me in the room.</p></div>
<ul class="links">{links}</ul>
</div></section>'''

lost = head('404', 'Nothing at this <span class="flame">address</span>', 'The page moved or never existed.') + \
    '<section class="sec"><div class="wrap"><a class="btn" href="/">Back to the home page</a> <a class="btn line" href="/work/">See the work</a></div></section>'

PAGES = [
    ('/', f'{NAME} | Certified GoHighLevel Admin, CRM Architect and Vibe Coder',
     f'{NAME}: Certified GoHighLevel Admin in Lahore. {len(projects)} projects on GitHub Pages: GoHighLevel CRM systems, AI employee teams, websites and tools.', home),
    ('/work/', f'Work: {len(projects)} GoHighLevel, AI and Web Builds | {NAME}',
     f'{count["ghl"]} GoHighLevel systems, {count["ai"]} AI builds and {count["web"]} websites and tools built by {NAME}, with the stack behind each one.', work),
    ('/resume/', f'Resume | {NAME}, Certified GoHighLevel Admin',
     f'Resume of {NAME}: GoHighLevel team lead in Lahore, HighLevel Admin Certification with a public verify link, education and skills.', resume),
    ('/contact/', f'Contact {NAME} | Book a GoHighLevel Call',
     f'Book a call with {NAME}, or reach him on WhatsApp, email, GitHub and LinkedIn.', contact),
]
for path, title, desc, body in PAGES:
    out = (path.strip('/') + '/' if path != '/' else '') + 'index.html'
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    io.open(out, 'w', encoding='utf-8', newline='\n').write(page(path, title, desc, body))
    print(out, f'{os.path.getsize(out) / 1024:.1f}KB')
io.open('404.html', 'w', encoding='utf-8', newline='\n').write(page('/404.html', f'Page not found | {NAME}', 'Page not found.', lost))
today = datetime.date.today().isoformat()
io.open('sitemap.xml', 'w', encoding='utf-8', newline='\n').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n' for p, *_ in PAGES) + '</urlset>\n')
io.open('robots.txt', 'w', encoding='utf-8', newline='\n').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
