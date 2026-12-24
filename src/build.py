# Generates index.html and work/tao-bot.html from shared parts.
import sys, os
ROOT = sys.argv[1]

I = {
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
 'in':'<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7.2v.1M12 17v-6.5M12 13.5a2.5 2.5 0 0 1 5 0V17"/>',
 'tg':'<path d="M21 4 2.8 11.2l6 2.1L18 7l-7.2 7.6.2 5.4 3.3-3.9 4.2 3.1z"/>',
 'be':'<path d="M3 6.5h4.8a2.6 2.6 0 0 1 0 5.2H3zM3 11.7h5.5a2.9 2.9 0 0 1 0 5.8H3zM3 6.5v11"/><path d="M14 14.2h7a3.4 3.4 0 1 0-1 2.6M15 7.5h5"/>',
 'dr':'<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6c3.8 4.4 8.8 6.1 15.3 5.4M8.4 20.3c1.6-5 5.6-8.2 11.4-8.6M8.8 3.6c3 3.8 5.1 9.4 6.1 16.4"/>',
 'cv':'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M12 11v6m0 0-2.5-2.5M12 17l2.5-2.5"/>',
 'ur':'<path d="M7 17 17 7M8 7h9v9"/>',
 'r':'<path d="M5 12h14m-6-6 6 6-6 6"/>',
 'l':'<path d="M19 12H5m6 6-6-6 6-6"/>',
 'copy':'<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'moon':'<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
 'x':'<path d="M4 4h4.6L20 20h-4.6z"/><path d="M19.5 4.5l-6.4 7.2M4.5 19.5l6.4-7.2"/>',
 'chev':'<path d="m6 9 6 6 6-6"/>',
 'up':'<path d="M12 19V5m-6 6 6-6 6 6"/>',
 'menu':'<path d="M4 8h16M4 16h16"/>',
 'wa':'<path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8z"/><path d="M9.2 8.8c-.4 2.8 3 6.4 6 6l.6-1.4-1.8-.9-.9.7a4 4 0 0 1-2-2l.7-.9-.8-1.8z"/>',
}
def ic(k, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>'

EMAIL='sergiantoniuk@gmail.com'
LI='https://www.linkedin.com/in/antoniuk-serhii/'
TG='https://t.me/Antoniuk_designer'
BE='https://www.behance.net/antonyuksec0f7'
DR='https://dribbble.com/antoniuk11'
PHOTO='images/portrait.webp'
R='images/reviews/'
WA='https://api.whatsapp.com/send/?phone=380668769983&text&type=phone_number&app_absent=0'
X='https://x.com/serhiiiantoniuk'
V='57'
import re as _re
_logo = open(os.path.join(ROOT, 'images', 'logo-sa.svg')).read().replace('fill="white"', 'fill="currentColor"')
LOGO = _re.sub(r'<svg width="63" height="40"', '<svg class="logo__mark" width="63" height="40" aria-hidden="true" focusable="false"', _logo.strip())

SITE='https://sergiantoniuk.com'

def head(title, desc, pre):
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0a0a0a">
  <link rel="canonical" href="{SITE}/__PATH__">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Sergi Antoniuk">
  <meta property="og:url" content="{SITE}/__PATH__">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{SITE}/images/__OGIMG__">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Sergi Antoniuk, Product Designer &amp; Creative Director">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/images/__OGIMG__">
  <script>
    (function () {{
      var t = null;
      try {{ t = localStorage.getItem('theme'); }} catch (e) {{}}
      var d = document.documentElement;
      d.setAttribute('data-theme', t === 'light' ? 'light' : 'dark');
      d.classList.add('js');
    }})();
  </script>
  <link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@300..600&family=Geist+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&family=Kaushan+Script&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{pre}css/style.css?v={V}">
</head>
<body>
  <div class="rails" aria-hidden="true"></div>
'''

def header(pre):
    h = f'{pre}index.html' if pre else ''
    links = [('Work','#work'),('Expertise','#expertise'),('Reviews','#reviews'),('Contact','#contact')]
    nav = '\n'.join(f'          <a href="{h}{u}">{n}</a>' for n,u in links)
    menu = '\n'.join(f'      <a href="{h}{u}" style="--i:{i}"><span>{n}</span></a>' for i,(n,u) in enumerate([('Home', '#top' if not pre else '')]+links))
    return f'''
  <header class="header">
    <div class="progress" aria-hidden="true"><span class="progress__bar" data-progress></span></div>
    <div class="col">
      <div class="header__bar">
        <a href="{h or '#top'}" class="logo cell" aria-label="Sergi Antoniuk, home">{LOGO}</a>
        <nav class="nav cell" aria-label="Sections">
{nav}
        </nav>
        <div class="cell header__icons">
          <button class="icon-btn theme-btn" type="button" data-theme-toggle aria-label="Switch to light theme">
            {ic('moon','ico i-moon')}{ic('sun','ico i-sun')}
          </button>
          <button class="icon-btn menu-btn" type="button" data-menu-btn aria-expanded="false" aria-controls="menu" aria-label="Menu">
            <span class="burger" aria-hidden="true"><i></i><i></i></span>
          </button>
        </div>
      </div>
      <nav class="menu" id="menu" aria-label="Main">
{menu}
      </nav>
    </div>
  </header>
'''

def footer(pre):
    return f'''
    <footer class="footer mono">
      <span>© 2026 Sergi Antoniuk</span>
      <a class="icon-btn footer__top" href="#top" data-top aria-label="Back to top">{ic('up')}</a>
    </footer>
  </main>

  <div class="toast" data-toast role="status" aria-live="polite"></div>
  <script src="{pre}js/main.js?v={V}"></script>
</body>
</html>
'''

CASE = f'''        <a href="work/tao-bot.html" class="case reveal" aria-label="Read the TAO.bot case study">
          <div class="case__media">
            <img class="is-zoomed" src="https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/68bc5f259639019.6b17eaca942ff.png" alt="TAO.bot trading terminal: subnet list, price chart and swap panel in one workspace" loading="lazy">
          </div>
          <div class="case__tags"><span class="tag">Fintech</span><span class="tag">Trading</span><span class="tag">Dashboard</span><span class="tag">DeFi</span><span class="tag">DApp</span><span class="tag">Design system</span></div>
          <h3 class="case__title">Turning a fragmented trading experience into one unified workspace</h3>
          <p class="case__desc">I led the design of TAO.bot, a trading terminal for the Bittensor ecosystem. I brought market analysis, token swaps and staking into a single workspace, helping traders move from research to execution without switching between multiple tools.</p>
          <ul class="pills">
            <li class="pill">↓ ~35% time to trade</li>
            <li class="pill">↑ ~18% swap completion rate</li>
          </ul>
          <span class="btn btn--solid case__cta">View project summary</span>
        </a>
'''


# TODO(Sergi): the metric values below are placeholders. Replace with real post-launch data before publishing.
CASE2 = f'''        <a href="work/fundnova.html" class="case reveal" aria-label="Read the FundNova case study">
          <div class="case__media">
            <img src="images/cases/fundnova-dashboard.webp" alt="FundNova challenge dashboard: equity curve with profit target and max drawdown lines, loss-limit gauges and trading journal" loading="lazy" style="object-position: 50% 30%">
          </div>
          <div class="case__tags"><span class="tag">Fintech</span><span class="tag">Prop trading</span><span class="tag">Dashboard</span><span class="tag">Checkout</span><span class="tag">Trading Terminal</span><span class="tag">Mobile App</span></div>
          <h3 class="case__title">Helping prop traders track their progress and stay within trading limits</h3>
          <p class="case__desc">I led the design of FundNova, a prop trading platform that helps traders monitor their performance, track profit targets and manage risk. We brought critical trading limits into a single dashboard and simplified the challenge purchase flow from three pages to one.</p>
          <ul class="pills">
            <li class="pill">↑ ~20% checkout conversion</li>
            <li class="pill">↓ ~25% rule-related support tickets</li>
            <li class="pill">3 → 1 checkout pages</li>
          </ul>
          <span class="btn btn--solid case__cta">View project summary</span>
        </a>
'''


# TODO(Sergi): the metric values below are placeholders. Replace with real post-launch data before publishing.
CASE3 = f'''        <a href="work/dorudao.html" class="case reveal" aria-label="Read the DoruDAO case study">
          <div class="case__media">
            <img src="images/cases/doru-cover.jpg" alt="DoruDAO app dashboard: portfolio overview, vaults table, savings rate chart and bridge card" loading="lazy" style="object-position: 50% 50%">
          </div>
          <div class="case__tags"><span class="tag">Fintech</span><span class="tag">Web3</span><span class="tag">DeFi</span><span class="tag">DApp</span><span class="tag">Brand Identity</span><span class="tag">Website</span></div>
          <h3 class="case__title">Simplifying how users mint and manage stablecoins across multiple networks</h3>
          <p class="case__desc">I led the design of DoruDAO, an omnichain stablecoin protocol, covering brand identity, the marketing website and the web application. The focus was on making complex DeFi interactions easier to understand, from managing collateral and minting stablecoins to earning yield and transferring assets across networks.</p>
          <ul class="pills">
            <li class="pill">↑ ~25% website-to-app conversion</li>
            <li class="pill">↓ ~30% time to first mint</li>
            <li class="pill">↑ ~15% mint completion rate</li>
          </ul>
          <span class="btn btn--solid case__cta">View project summary</span>
        </a>
'''

# TODO(Sergi): the metric values below are placeholders. Replace with real post-launch data before publishing.
CASE4 = f'''        <a href="work/cluster.html" class="case reveal" aria-label="Read the Cluster case study">
          <div class="case__media">
            <img src="images/cases/cluster-cover.jpg?v=2" alt="Cluster lending market page: collateral and borrowing chart, market stats and deposit panel" loading="lazy" style="object-position: 50% 0">
          </div>
          <div class="case__tags"><span class="tag">Fintech</span><span class="tag">Web3</span><span class="tag">DeFi</span><span class="tag">dApp</span><span class="tag">Dashboard</span><span class="tag">Product design</span></div>
          <h3 class="case__title">Helping users compare lending markets and manage borrowing risks</h3>
          <p class="case__desc">Cluster is a cross-chain lending protocol that allows users to supply assets and borrow against their collateral across multiple networks. I designed the application end to end, focusing on market comparison, portfolio management and making borrowing risks visible throughout the transaction flow.</p>
          <ul class="pills">
            <li class="pill">↑ ~20% deposit completion rate</li>
            <li class="pill">↓ ~30% market selection time</li>
            <li class="pill">↓ ~25% transaction-related support tickets</li>
          </ul>
          <span class="btn btn--solid case__cta">View project summary</span>
        </a>
'''


def nextp(href, img, title, desc, style=''):
    st = f' style="{style}"' if style else ''
    return f'''    <section class="sec next" aria-labelledby="next-title">
      <a class="next__card reveal" href="{href}">
        <span class="next__media"><img src="{img}" alt="" loading="lazy"{st}></span>
        <span class="next__body">
          <span class="chip next__label" id="next-title">Next project</span>
          <span class="next__info">
            <span class="next__title">{title}</span>
            <span class="next__desc">{desc}</span>
            <span class="link">Read case {ic('r')}</span>
          </span>
        </span>
      </a>
    </section>

'''

CONTACT = f'''    <!-- ============ Contact ============ -->
    <section class="sec" id="contact" aria-labelledby="contact-title">
      <h2 class="serif-title" id="contact-title">Think we’d work well <em>together?</em></h2>
      <p class="contact__sub">Open to full-time roles, long-term collaborations and select design projects.</p>
      <div class="card card--mail reveal">
        <span class="card__icon">{ic('mail')}</span>
        <span class="card__body"><span class="card__value">{EMAIL}</span></span>
        <span class="card__btns">
          <button class="btn btn--sm" type="button" data-copy="{EMAIL}">{ic('copy')}Copy</button>
          <a class="btn btn--sm btn--solid" href="mailto:{EMAIL}">Send email {ic('ur')}</a>
        </span>
      </div>
      <div class="actions reveal">
        <a class="btn" href="/CV/Sergi-Antoniuk-Senior-Product-Designer.pdf" target="_blank" rel="noopener">{ic('cv')}Download CV</a>
        <a class="btn" href="{LI}" target="_blank" rel="noopener">{ic('in')}LinkedIn</a>
        <a class="btn" href="{X}" target="_blank" rel="noopener">{ic('x')}X</a>
        <a class="btn" href="{DR}" target="_blank" rel="noopener">{ic('dr')}Dribbble</a>
        <a class="btn" href="{BE}" target="_blank" rel="noopener">{ic('be')}Behance</a>
      </div>
    </section>

    <section class="sec playground" aria-label="Pixel drawing playground">
      <canvas class="playground__canvas" data-playground aria-hidden="true"></canvas>
    </section>
'''

def card(href, icon, label, value):
    return f'''        <a class="card" href="{href}" target="_blank" rel="noopener">
          <span class="card__icon">{ic(icon)}</span>
          <span class="card__body"><span class="card__label">{label}</span><span class="card__value mono">{value}</span></span>
          {ic('ur','ico card__go')}
        </a>
'''


# ---- line illustrations for "What I bring" (original, x.com-ads style only) ----
def sq(x, y, s=6, fill=False, cls=''):
    f_ = 'fill="currentColor"' if fill else ''
    return f'<rect class="{cls}" x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" {f_}/>'
def dot(x, y, r=2.5, fill=True, cls=''):
    f_ = 'fill="currentColor"' if fill else ''
    return f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}" {f_}/>'

def svg(body, label):
    return f'<svg class="art" viewBox="0 0 160 120" role="img" aria-label="{label}">{body}</svg>'

ART = {}
# 1. Discovery: scattered signals flow into a lens, which yields one hypothesis
pts = [(16,20),(10,60),(20,100),(44,38),(42,86)]
b = ''.join(f'<path class="flow" d="M{x} {y} L92 60"/>' for x,y in pts)
b += sq(16,20,6,True) + dot(10,60,3,False) + sq(20,100,6) + dot(44,38,2.5) + sq(42,86,5,True)
b += '<circle class="bg" cx="92" cy="60" r="18"/><path d="M92 46v4M92 70v4M78 60h4M102 60h4"/>'
b += dot(92,60,3,cls='pulse')
b += '<path d="M110 60h22"/>' + sq(142,60,14) + sq(142,60,5,True,'blink')
ART['research'] = svg(b, 'Scattered signals converge into one hypothesis')

# 2. Complex workflows: a tangled path becomes one straight line
b = sq(12,30,6) + '<path class="flow" d="M15 30 L36 12 L52 46 L74 16 L92 44 L112 14 L130 40 L145 28"/>' + dot(148,28,3,False)
for x,y in [(36,12),(52,46),(74,16),(92,44),(112,14),(130,40)]:
    b += dot(x,y,1.6)
b += '<path class="flow" d="M80 54v14"/><path d="M75 64l5 5 5-5"/>'
b += sq(12,92,6,True) + '<path d="M15 92h128"/>' + dot(148,92,6,False) + dot(148,92,2)
b += '<g class="travel">' + dot(18,92,3) + '</g>'
ART['workflows'] = svg(b, 'A tangled path simplified into a straight line')

# 3. Design systems: tokens assemble into a component that ships (light: sparse grid, thin frame)
b = ''
i = 0
for y in [40, 60, 80]:
    for x in [12, 30, 48]:
        if (x, y) in [(12, 40), (48, 80)]:
            b += sq(x, y, 5, True)
        else:
            b += sq(x, y, 5, False, 'tok').replace('/>', f' style="--d:{i*0.25:.2f}s"/>')
        i += 1
b += '<path class="flow" d="M54 60 L84 60"/>'
b += '<rect x="84" y="34" width="44" height="52" rx="2"/><path d="M84 46h44"/>' + dot(91, 40, 1.8)
b += sq(97, 66, 7) + sq(115, 66, 7, True)
b += '<path class="flow" d="M128 60h16"/><path d="M144 55l6 5-6 5"/>'
ART['systems'] = svg(b, 'Tokens assemble into a component that ships')

# 4. Ownership: a hub keeps the team in orbit and drives toward the outcome
b = '<g class="orbit"><circle class="dash" cx="60" cy="60" r="34"/>' + sq(60,26,7) + dot(89.4,77,3.5,False) + sq(30.6,77,6,True) + '</g>'
b += '<circle cx="60" cy="60" r="50" class="dash faint-line"/>'
b += '<path d="M60 52v-14M53 64l-12 7M67 64l12 7" class="faint-line"/>'
b += sq(60,60,16) + dot(60,60,2.5,cls='pulse')
b += '<path class="flow" d="M68 60h62"/><path d="M142 50l10 10-10 10-10-10z"/>' + dot(142,60,2)
ART['ownership'] = svg(b, 'A hub keeps the team aligned and moving toward one outcome')

def item(n, title, text, tags):
    chips=''.join(f'<span class="chip">{t}</span>' for t in tags)
    return f'''        <li class="item">
          <div class="item__art" aria-hidden="false">{ART[n]}</div>
          <div>
            <h3 class="item__title">{title}</h3>
            <p>{text}</p>
            <div class="chips">{chips}</div>
          </div>
        </li>
'''

def review(who, role, text, img, li):
    return f'''        <figure class="review reveal">
          <figcaption class="review__who">
            <img class="review__img" src="{img}" alt="" width="36" height="36" loading="lazy">
            <span class="review__id"><span class="review__name">{who}</span><span class="review__role mono faint">{role}</span></span>
            <a class="icon-btn review__li" href="{li}" target="_blank" rel="noopener" aria-label="{who} on LinkedIn">{ic('in')}</a>
          </figcaption>
          <blockquote class="review__text">{text}</blockquote>
        </figure>
'''


index = head('Sergi Antoniuk — Product Designer & Creative Director',
  'Product Designer & Creative Director with 7+ years across Fintech, Web3, SaaS, E-commerce and AI. I help companies build, rethink and elevate digital products through design.', '') + header('') + f'''
  <main class="col" id="top">

    <!-- ============ Profile ============ -->
    <section class="sec hero" aria-labelledby="name">
      <div class="profile">
        <div class="avatar">
          <span class="avatar__ph"><img src="{PHOTO}" alt="Portrait of Sergi Antoniuk" width="76" height="76"></span>
          <span class="avatar__status" title="Open to work"></span>
        </div>
        <div>
          <h1 class="profile__name" id="name">Sergi Antoniuk</h1>
          <p class="profile__role">Product Designer &amp; Creative Director</p>
        </div>
      </div>

      <p class="meta mono">
        <span>Thailand <span class="meta__time" data-clock>--:--</span></span><span class="meta__sep">·</span>
        <span>Remote worldwide</span><span class="meta__sep">·</span>
        <span>2019–Present</span>
      </p>

      <div class="bio">
        <p>I’m a <strong>Product Designer &amp; Creative Director</strong> with 7+ years of experience across Fintech, Web3, SaaS, E‑commerce, and AI. I help companies build, rethink, and elevate digital products through design.</p>
        <p>I combine hands-on design with creative leadership, from product strategy and UX/UI to branding, design systems, and leading creative teams.</p>
      </div>

      <div class="actions">
        <div class="dd" data-dd>
          <button class="btn btn--solid" type="button" data-dd-btn aria-expanded="false" aria-haspopup="true" aria-controls="talk-menu">Let’s talk!</button>
          <div class="dd__panel" id="talk-menu" data-dd-panel hidden>
            <div class="dd__row">
              <span class="dd__icon">{ic('mail')}</span>
              <span class="dd__label" title="{EMAIL}">{EMAIL}</span>
              <button class="icon-btn dd__copy" type="button" data-copy="{EMAIL}" aria-label="Copy email address">{ic('copy')}</button>
            </div>
            <a class="dd__row" href="{WA}" target="_blank" rel="noopener">
              <span class="dd__icon">{ic('wa')}</span><span class="dd__label">WhatsApp</span>{ic('ur','ico dd__go')}
            </a>
            <a class="dd__row" href="{TG}" target="_blank" rel="noopener">
              <span class="dd__icon">{ic('tg')}</span><span class="dd__label">Telegram</span>{ic('ur','ico dd__go')}
            </a>
          </div>
        </div>
        <a class="btn" href="{LI}" target="_blank" rel="noopener">{ic('in')}LinkedIn</a>
        <a class="btn" href="{X}" target="_blank" rel="noopener">{ic('x')}X</a>
        <a class="btn" href="{DR}" target="_blank" rel="noopener">{ic('dr')}Dribbble</a>
        <a class="btn" href="{BE}" target="_blank" rel="noopener">{ic('be')}Behance</a>
        <a class="btn" href="/CV/Sergi-Antoniuk-Senior-Product-Designer.pdf" target="_blank" rel="noopener">{ic('cv')}CV</a>
      </div>
    </section>

    <!-- ============ Work ============ -->
    <section class="sec" id="work" aria-labelledby="work-title">
      <div class="sec__head">
        <h2 class="sec__title" id="work-title">Selected work</h2>
      </div>
      <div class="cases">
{CASE}
{CASE2}
{CASE3}
{CASE4}      </div>
    </section>

    <!-- ============ Expertise ============ -->
    <section class="sec" id="expertise" aria-labelledby="exp-title">
      <div class="sec__head">
        <h2 class="sec__title" id="exp-title">What I bring to a team</h2>
      </div>
      <p class="lead">Less guessing. Clearer products. Faster releases.</p>
      <ul class="items reveal">
{item('research','Product discovery &amp; research','I start from evidence, not screens: user interviews, funnel and session data, competitor teardown. Every design decision is a hypothesis with a number the team can check after release.',['Interviews','Analytics','Hypotheses'])}{item('workflows','Complex workflows, made simple','Trading terminals, AI assistants, checkouts, admin dashboards. I map the information architecture, cut the steps between intent and action, and design honest states for errors, loading and risk.',['IA','Interaction design','Edge cases'])}{item('systems','Design systems &amp; delivery','Scalable component libraries and tokens in Figma that engineers actually use. Clear specs, motion guidelines, and staying close to the build until it ships as designed.',['Figma','Tokens','Dev handoff'])}{item('ownership','Ownership &amp; leadership','Running a studio taught me to own outcomes, not tasks: scope with product leads, align stakeholders, lead other designers and keep a fast, async rhythm with the whole team.',['Leadership','Stakeholders','Async'])}      </ul>
    </section>

    <!-- ============ Reviews ============ -->
    <section class="sec" id="reviews" aria-labelledby="reviews-title">
      <div class="sec__head">
        <h2 class="sec__title" id="reviews-title">What founders say</h2>
      </div>
      <div class="reviews">
{review('Radek Pleha','Founder &amp; Web3 Advisor','I had the pleasure of working with Serhii on several of my projects and I can highly recommend him. He’s a true professional with an exceptional eye for design. He’s reliable, always on time, and great to work with. He genuinely cares about the product and always brings ideas that make it better. I’d happily work with him again and wouldn’t hesitate to recommend him to anyone.',R+'radek-pleha.png','https://www.linkedin.com/in/radekpleha/')}{review('Michael Skrychevsky','Digital Assets Executive','Serhii and his team have been our design partner across several Web3 products, and we’ve been very happy with the collaboration. Serhii gets deeply involved in the product, takes time to understand what we’re building, and brings strong product thinking into the design process. Communication has always been easy, and the team stays involved during development to make sure the final product comes together as intended.',R+'michael-skrychevsky.png','https://www.linkedin.com/in/mskylion/')}{review('Serge Lavrinchuk','Founder, Wild.Codes','Working with Serhii on our website’s design at Wild.Codes has been nothing short of a stellar experience. From the get-go, Serhii blended seamlessly into our vision, bringing a level of detail and creativity that truly set our project apart. His approach is one where every pixel counts, and his knack for diving deep into the minutiae without losing sight of the big picture is remarkable.',R+'serge-lavrinchuk.png','https://www.linkedin.com/in/lavrinchuck/')}{review('Anatoly Balakay','Senior Product Manager, DeFi','I had a chance to work closely with Serhii on a few DeFi products, where he was responsible for UI/UX across both websites and product interfaces. Serhii quickly understood what we were trying to build, communicated his ideas clearly, and the whole process felt easy and well organized. He was reliable, responsible, and always someone we could count on throughout the project.',R+'anatoly-balakay.png','https://www.linkedin.com/in/anatoly-balakay/')}      </div>
      <p class="verified mono faint">Recommendations verified on <a href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a></p>
    </section>

{CONTACT}''' + footer('')

open(os.path.join(ROOT,'index.html'),'w').write(index.replace('__PATH__','').replace('__OGIMG__','og.jpg'))
print('ok')

B='https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/'
def shot(f, alt, cap):
    return f'''      <figure class="shot reveal">
        <img src="{B}{f}" alt="{alt}" loading="lazy">
      </figure>
'''
def block(title, text, f, alt, cap):
    return f'''      <div class="block">
        <h3>{title}</h3>
        <p>{text}</p>
{shot(f,alt,cap)}      </div>
'''
def prob(n, t, p, h):
    return f'''      <div class="prob reveal">
        <h3>{t}</h3>
        <p>{p}</p>
        <span class="hyp"><span class="mono">Hypothesis</span>{h}</span>
      </div>
'''

cs = head('TAO.bot case study — Sergi Antoniuk',
  'How I turned a fragmented trading experience into one unified workspace for TAO.bot, a trading terminal for the Bittensor ecosystem.', '../') + header('../') + f'''
  <main class="col" id="top">

    <section class="sec hero">
      <a href="../index.html#work" class="link back">{ic('l')}Back</a>
      <div class="chips"><span class="chip">Fintech</span><span class="chip">Trading</span><span class="chip">Dashboard</span><span class="chip">DeFi</span><span class="chip">DApp</span><span class="chip">Design system</span></div>
      <h1 class="cs-title">Turning a fragmented trading experience into one unified workspace</h1>
      <p class="cs-lede">TAO.bot is a trading terminal for the Bittensor network. Traders used to jump between explorer, charts, wallet and DEX to make a single trade. We designed one place to research, swap, stake and track subnets in real time.</p>
      <figure class="shot" style="margin:0">
        <img src="{B}c7540d259639019.6b181387c8c95.png" alt="TAO.bot terminal on a desktop monitor" width="2800" height="2187">
      </figure>
    </section>

    <section class="sec" aria-labelledby="summary-title">
      <div class="sec__head"><h2 class="sec__title" id="summary-title">Summary</h2></div>
      <dl class="rows reveal">
        <div class="row"><dt class="mono">Objective</dt><dd>Bring subnet research, market analysis, trading and staking into a single workspace, simplifying complex workflows for newcomers while preserving speed and control for experienced traders.</dd></div>
        <div class="row"><dt class="mono">Role</dt><dd>Product Design Lead</dd></div>
        <div class="row"><dt class="mono">Period</dt><dd>2024—2026</dd></div>
        <div class="row"><dt class="mono">Team</dt><dd>Founder · Product Design Lead · Product Designer · Engineering Team</dd></div>
        <div class="row"><dt class="mono">Scope</dt><dd>UX research, Information architecture, Brand direction &amp; visual identity, Web app design, Responsive design, Landing page design, Interactive prototyping, Design system</dd></div>
      </dl>
    </section>

    <section class="sec" aria-labelledby="found-title">
      <div class="sec__head"><h2 class="sec__title" id="found-title">What the research revealed</h2></div>
      <ul class="stats stats--2 reveal" style="margin:0">
        <li class="stat"><span class="stat__num">3m 30s</span><span class="stat__label">Average time to complete a single trade</span></li>
        <li class="stat"><span class="stat__num">64%</span><span class="stat__label">Of trading time spent switching between tools</span></li>
        <li class="stat"><span class="stat__num">61%</span><span class="stat__label">Of failed swaps lacked a clear error message</span></li>
        <li class="stat"><span class="stat__num">50%</span><span class="stat__label">Of traders misinterpreted prices shown in a single currency</span></li>
      </ul>
    </section>

    <section class="sec" aria-labelledby="prob-title">
      <div class="sec__head"><h2 class="sec__title" id="prob-title">Three problems shaped the product</h2></div>
{prob('01','Fragmented trading workflow','Traders had to switch between multiple tools to research subnets, analyze price charts, manage their wallets and execute trades, losing time and context along the way.','Integrating swaps directly into subnet pages could reduce the time from research to execution.')}{prob('02','Unclear transaction failures','When swaps failed, traders often received no explanation or guidance on how to proceed, leading to repeated attempts and abandoned transactions.','Providing clear error messages and actionable next steps could reduce transaction abandonment.')}{prob('03','Different pricing preferences','Newcomers typically evaluated prices in USD, while experienced Bittensor traders preferred TAO. A single currency view made price comparisons difficult for both groups.','Allowing traders to switch between USD and TAO across the interface could reduce pricing errors.')}{shot('e430b3259639019.6b181387c9396.png','Research insights: trade timing breakdown, failed swap reasons, currency preference by audience','Research · insights and hypotheses we aligned on with the client')}
      <p class="quote reveal">“We need TAO.bot to earn trust at every step, from subnet research to execution: fast for pros and clear for newcomers.”</p>
      <span class="mono faint">Client brief · TAO.bot team</span>
    </section>

    <section class="sec" aria-labelledby="sol-title">
      <div class="sec__head"><h2 class="sec__title" id="sol-title">Solution</h2></div>
{block('Defining the product architecture','I mapped the core user flows across Explore, Trade, Staking, Portfolio and Community. The goal was to connect these features around traders’ daily tasks and eliminate unnecessary navigation between them.','921b45259639019.6b17eaca934cf.png','Product map of TAO.bot core and secondary flows','Information architecture · core and secondary flows')}{block('Bringing research and trading into one workspace','The subnet explorer, live charts, transaction history and swap panel share a single workspace. Selecting a subnet automatically updates all related data, allowing traders to move directly from research to execution.','68bc5f259639019.6b17eaca942ff.png','TAO.bot workspace: subnet list, chart and swap panel','After · one workspace for research and trading')}{block('Simplifying complex trading interactions','Swaps, bridges, limit and TWAP orders share a single component. Each mode follows a consistent layout, keeping exchange rates, fees and estimated output visible before confirmation.','7a885b259639019.6b17eaca9264f.png','SwapBox widget with Swap, Bridge, Limit and TWAP tabs','After · SwapBox, one widget for four order types')}{block('Making transaction status and recovery clear','Token selection, order setup and transaction tracking follow a consistent interaction pattern. Traders can see the status of their transactions, while clear error messages explain what went wrong and how to resolve it.','62ddd8259639019.6b17eaca94c9f.png','Token search, order setup and swap completed states','After · token search, order setup, transaction status')}{block('Connecting portfolio management with trading','Traders can review their holdings across Bittensor and EVM accounts, manage staking and track transaction activity without leaving the trading workspace.','f273d3259639019.6b17eaca9558f.png','Portfolio panel on a tablet','After · portfolio and activity on tablet')}{block('Adapting market data to different trading preferences','A global USD/TAO toggle keeps pricing consistent across the subnet list, charts and swap panel. A shared chart system ensures consistent interactions, tooltips and visual patterns across price, volume and portfolio views.','4fbe57259639019.6b17eaca95a03.png','Chart components: portfolio, price and volume','Design system · chart components')}    </section>

    <!-- TODO(Serhii): replace with real post-launch numbers (analytics / client data). -->
    <section class="sec" aria-labelledby="impact-title">
      <div class="sec__head"><h2 class="sec__title" id="impact-title">Impact</h2></div>
      <ul class="stats stats--2 reveal" style="margin:0">
        <li class="stat"><span class="stat__num">↓ ~35%</span><span class="stat__label">time to trade (from 3m 30s per trade)</span></li>
        <li class="stat"><span class="stat__num">↑ ~18%</span><span class="stat__label">swap completion rate</span></li>
      </ul>
    </section>

    <section class="sec" aria-labelledby="learn-title">
      <div class="sec__head"><h2 class="sec__title" id="learn-title">What I learned</h2></div>
      <ul class="items reveal">
        <li class="item"><div><h3 class="item__title">Building trust through transparency</h3><p>In financial products, users need to understand what is happening with their funds at every step. Clear transaction states, transparent fees and actionable error messages are essential to building that trust.</p></div></li>
        <li class="item"><div><h3 class="item__title">Balancing simplicity and flexibility</h3><p>The USD/TAO toggle showed how a single design decision can accommodate different trading habits without introducing separate experiences for beginners and experienced traders.</p></div></li>
        <li class="item"><div><h3 class="item__title">Aligning the team around measurable outcomes</h3><p>Connecting design hypotheses to measurable outcomes helped us prioritize features and make discussions with founders and engineers more objective.</p></div></li>
      </ul>
    </section>

{nextp('fundnova.html','../images/cases/fundnova-dashboard.webp','FundNova','Helping prop traders track their progress and stay within trading limits.','object-position: 50% 30%')}{CONTACT}''' + footer('../')
open(os.path.join(ROOT,'work','tao-bot.html'),'w').write(cs.replace('__PATH__','work/tao-bot.html').replace('__OGIMG__','og-tao-bot.jpg'))
print('case ok')

# ===================== FundNova case page =====================
DR_IMG = 'https://cdn.dribbble.com/userupload/'
FN_DASH  = DR_IMG + '48784919/file/37badf920ecdb191711d90ce220c7957.png?resize=2048x1536&vertical=center'
FN_CHAL1 = DR_IMG + '48819795/file/f4cde9ee3aecb77d78419e5d217d906d.png?resize=2048x1536&vertical=center'
FN_CHAL2 = DR_IMG + '48819797/file/f001a95eedb1cd0b99886225d12dc0bb.png?resize=2048x1536&vertical=center'
FN_CHECK = DR_IMG + '48866521/file/b66b5fcbfd7436727ac210205b9d7888.png?resize=2048x1536&vertical=center'

def fshot(url, alt, cap):
    return f'''      <figure class="shot reveal">
        <img src="{url}" alt="{alt}" loading="lazy">
      </figure>
'''
def fblock(title, text, url, alt, cap):
    return f'''      <div class="block">
        <h3>{title}</h3>
        <p>{text}</p>
{fshot(url, alt, cap)}      </div>
'''

fn = head('FundNova case study — Sergi Antoniuk',
  'How I helped FundNova traders track their progress and stay within trading limits, and cut the challenge checkout from three pages to one.', '../') + header('../') + f'''
  <main class="col" id="top">

    <section class="sec hero">
      <a href="../index.html#work" class="link back">{ic('l')}Back</a>
      <div class="chips"><span class="chip">Fintech</span><span class="chip">Prop trading</span><span class="chip">Dashboard</span><span class="chip">Checkout</span><span class="chip">Trading Terminal</span><span class="chip">Mobile App</span></div>
      <h1 class="cs-title">Helping prop traders track their progress and stay within trading limits</h1>
      <p class="cs-lede">FundNova is a prop trading platform where traders complete challenges to qualify for funded accounts. We designed the entire experience, from choosing a challenge to managing funded accounts, trading and requesting payouts, with a focus on making performance and risk limits easy to understand.</p>
      <figure class="shot" style="margin:0">
        <img src="{FN_DASH}" alt="FundNova trader dashboard on a desktop monitor" width="2048" height="1536">
      </figure>
    </section>

    <!-- TODO(Sergi): confirm role, period and team. -->
    <section class="sec" aria-labelledby="summary-title">
      <div class="sec__head"><h2 class="sec__title" id="summary-title">Summary</h2></div>
      <dl class="rows reveal">
        <div class="row"><dt class="mono">Objective</dt><dd><p>Make trading rules, profit targets and risk limits easy to understand and monitor in real time.</p><p>Simplify challenge selection and checkout to reduce friction during purchase.</p><p>Create a consistent trading experience across web and mobile, from account management to trade execution.</p></dd></div>
        <div class="row"><dt class="mono">Role</dt><dd>Product Design Lead</dd></div>
        <div class="row"><dt class="mono">Period</dt><dd>2025—2026</dd></div>
        <div class="row"><dt class="mono">Team</dt><dd>Founders · Product Design Lead · Product Designer · Engineering Team</dd></div>
        <div class="row"><dt class="mono">Scope</dt><dd>Brand direction, UX research, Information architecture, User flows, Interactive prototyping, Landing page, Web application, Trading terminal, Mobile application, Design system</dd></div>
      </dl>
    </section>

    <section class="sec" aria-labelledby="prob-title">
      <div class="sec__head"><h2 class="sec__title" id="prob-title">Three problems shaped the product</h2></div>
{prob('01','Limited visibility of challenge requirements','Profit targets, daily loss limits and maximum drawdown were documented separately from the trading interface, making it difficult for traders to understand and track their challenge requirements.','Displaying challenge requirements alongside account performance could reduce unintentional rule violations and support requests.')}{prob('02','Difficulty assessing real-time risk','The dashboard prioritized account balance and P&amp;L, leaving traders to manually calculate how much they could afford to lose before reaching their daily or overall loss limits.','Visualizing remaining loss limits in real time could help traders make more informed decisions and avoid account breaches.')}{prob('03','A fragmented challenge purchase flow','Selecting an account type, account size and profit split required navigating three separate pages. Changes to pricing and trading conditions made it difficult to compare options before purchasing.','Combining challenge configuration, pricing and trading conditions on a single screen could increase checkout conversion.')}
      <p class="quote reveal">“Traders should be able to understand their performance, remaining risk and progress toward funding at a glance.”</p>
      <span class="mono faint">Client · FundNova</span>
    </section>

    <section class="sec" aria-labelledby="sol-title">
      <div class="sec__head"><h2 class="sec__title" id="sol-title">Solution</h2></div>
{fblock('Simplifying multi-account management','Each trading account is represented by a single card displaying equity, daily P&amp;L, profit targets and drawdown limits. Traders can compare performance across multiple accounts and quickly identify which ones require attention.','../images/cases/fundnova-accounts.jpg','Account cards with balance, profit target and loss limits','After · one card per account, risk read first')}{fblock('Making trading limits visible in real time','We integrated profit targets and maximum drawdown directly into the equity chart. Real-time indicators show how much of each loss limit remains, helping traders assess their risk before opening another position.',FN_CHAL1,'Challenge dashboard with target and drawdown lines on the equity curve','After · challenge dashboard with live limits')}{fblock('Providing a clearer picture of trading performance','The trading journal breaks down each trade into gross P&amp;L, slippage and net P&amp;L. Traders can review their history, identify patterns and understand how execution costs affect their overall profitability.',FN_CHAL2,'Trade journal splitting gross, slippage and net','After · trade journal and stats in three focused tabs')}{fblock('Simplifying challenge selection and checkout','We consolidated a three-page purchase flow into a single screen. Traders can configure their account type, balance and profit split while reviewing trading conditions and seeing the total price update with every selection.',FN_CHECK,'Challenge checkout with account type, balance, payout split and live order summary','After · checkout and pricing')}    </section>

    <section class="sec" aria-labelledby="impact-title">
      <div class="sec__head"><h2 class="sec__title" id="impact-title">Impact</h2></div>
      <ul class="stats reveal" style="margin:0">
        <li class="stat"><span class="stat__num">↑ ~20%</span><span class="stat__label">checkout conversion</span></li>
        <li class="stat"><span class="stat__num">↓ ~25%</span><span class="stat__label">rule-related support tickets</span></li>
        <li class="stat"><span class="stat__num">3 → 1</span><span class="stat__label">checkout pages</span></li>
      </ul>
    </section>

    <section class="sec" aria-labelledby="learn-title">
      <div class="sec__head"><h2 class="sec__title" id="learn-title">What I learned</h2></div>
      <ul class="items reveal">
        <li class="item"><div><h3 class="item__title">Making risk visible is essential in trading products</h3><p>Traders need to understand how close they are to reaching their profit targets and exceeding their loss limits. Making both equally visible became a guiding principle throughout the design process.</p></div></li>
        <li class="item"><div><h3 class="item__title">Designing for moments of pressure</h3><p>After a losing trade, users need to assess their situation quickly. Prioritizing remaining loss limits and account status over secondary analytics became especially important in these moments.</p></div></li>
        <li class="item"><div><h3 class="item__title">Building confidence through transparent pricing</h3><p>Every configuration choice affects the price and conditions of a challenge. Showing these changes in real time helps traders understand what they are paying for before committing to a purchase.</p></div></li>
      </ul>
    </section>

{nextp('dorudao.html','../images/cases/doru-cover.jpg','DoruDAO','Simplifying how users mint and manage stablecoins across multiple networks.')}{CONTACT}''' + footer('../')
open(os.path.join(ROOT,'work','fundnova.html'),'w').write(fn.replace('__PATH__','work/fundnova.html').replace('__OGIMG__','og-fundnova.jpg'))
print('fundnova ok')

# ===================== DoruDAO case page =====================
BH = 'https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/'
D_COVER, D_LAND, D_PROC, D_HERO, D_SECT, D_TYPE, D_LAPTOP, D_LOGO, D_MOB, D_GRID, D_OOH = [BH+x for x in (
  '5a2898211655167.6ac4432ebb654.jpg','8ffcc5211655167.6ac4432ec02eb.jpg','6b59d2211655167.6ac4432eba912.jpg',
  '3af201211655167.6ac4432ebf58b.jpg','138e21211655167.6ac4432ebde8c.jpg','eae613211655167.6ac4432ec0db1.jpg',
  '820e67211655167.6ac4432ebd321.jpg','6e62d3211655167.6ac4432ec195e.jpg','642ed7211655167.6ac4432ebc4da.jpg',
  'c83eb0211655167.6ac4432ebea35.jpg','6ab81a211655167.6ac4432ec2f51.jpg')]
LOC = '../images/cases/'

def part(n, title, sub):
    return f'''      <div class="sec__head"><h2 class="sec__title">{title}</h2><span class="mono faint">{n}</span></div>
      <p class="lead">{sub}</p>
'''

dd = head('DoruDAO case study — Sergi Antoniuk',
  'Brand identity, marketing website and DApp for DoruDAO, an omnichain stablecoin protocol backed by yield-bearing collateral.', '../') + header('../') + f'''
  <main class="col" id="top">

    <section class="sec hero">
      <a href="../index.html#work" class="link back">{ic('l')}Back</a>
      <div class="chips"><span class="chip">Fintech</span><span class="chip">Web3</span><span class="chip">DeFi</span><span class="chip">DApp</span><span class="chip">Brand Identity</span><span class="chip">Website</span></div>
      <h1 class="cs-title">Simplifying how users mint and manage stablecoins across multiple networks</h1>
      <p class="cs-lede">I led the design of DoruDAO, an omnichain stablecoin protocol, covering brand identity, the marketing website and the web application. The focus was on making complex DeFi interactions easier to understand, from managing collateral and minting stablecoins to earning yield and transferring assets across networks.</p>
      <figure class="shot" style="margin:0">
        <img src="{LOC}doru-hero-app.jpg" alt="DoruDAO app dashboard: portfolio overview, vaults, savings rate and bridge card" width="1966" height="1372">
      </figure>
    </section>

    <!-- TODO(Sergi): confirm role, period and team. -->
    <section class="sec" aria-labelledby="summary-title">
      <div class="sec__head"><h2 class="sec__title" id="summary-title">Summary</h2></div>
      <dl class="rows reveal">
        <div class="row"><dt class="mono">Objective</dt><dd><p>Establish a distinctive brand identity that differentiates DoruDAO within the DeFi ecosystem.</p><p>Communicate the protocol’s value and simplify the transition from website visitor to active user.</p><p>Make stablecoin minting, collateral management and cross-chain transfers easier to understand and navigate.</p></dd></div>
        <div class="row"><dt class="mono">Role</dt><dd>Product Design Lead &amp; Creative Director</dd></div>
        <div class="row"><dt class="mono">Year</dt><dd>2024</dd></div>
        <div class="row"><dt class="mono">Team</dt><dd>Protocol Contributors · Design Lead · Product Designer · Engineering Team</dd></div>
        <div class="row"><dt class="mono">Scope</dt><dd>Brand direction, Visual identity, UX research, Information architecture, User flows, Interactive prototyping, Website design, Web application, Responsive design, Design system, Motion design</dd></div>
      </dl>
    </section>

    <section class="sec" aria-labelledby="prob-title">
      <div class="sec__head"><h2 class="sec__title" id="prob-title">Three problems shaped the project</h2></div>
{prob('01','Lack of a distinctive brand identity','DoruDAO needed a recognizable visual identity to differentiate itself in a crowded stablecoin market and establish a consistent presence across its website and application.','A distinctive visual identity could improve brand recognition and strengthen perceived credibility among potential users.')}{prob('02','Difficulty communicating the protocol’s value','The technical complexity of the protocol made it difficult for first-time visitors to understand its core benefits, including earning yield on savings and accessing liquidity across multiple networks.','Prioritizing practical use cases and clearly communicating the benefits of DUSD could increase website-to-app conversion.')}{prob('03','Limited visibility into minting risks','Minting DUSD requires users to understand how collateral, loan-to-value ratios and liquidation prices affect their positions. Assessing these factors across separate screens adds complexity to the decision-making process.','Providing a real-time preview of key risk indicators before confirmation could reduce time to first mint and improve completion rates.')}
    </section>

    <section class="sec" aria-labelledby="brand-title">
      <div class="sec__head"><h2 class="sec__title" id="brand-title">Brand identity</h2></div>
      <p class="lead">Creating a distinctive visual identity that brings consistency to the brand, marketing website and product experience.</p>
{fblock('Developing a recognizable brand symbol','We explored several geometric concepts before settling on a radial symbol inspired by the idea of multiple assets backing a single stablecoin. Its symmetrical structure reflects stability and interconnectedness, while the simplified geometry makes it adaptable across digital touchpoints.','https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/6e62d3211655167.6ac4432ec195e.jpg','DoruDAO logo, symbol variants and wordmark on pink and white','Logo, symbol system and wordmark')}{fblock('Balancing brand recognition and readability','Suisse Intl establishes a clean typographic hierarchy, complemented by GT America Mono for technical information and numerical data. A distinctive pink accent gives DoruDAO a recognizable presence, while a neutral palette keeps data-heavy interfaces easy to scan.','https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/eae613211655167.6ac4432ec0db1.jpg','Typography specimen with Suisse Intl and the pink, black and grey palette','Typography and colour')}    </section>

    <section class="sec" aria-labelledby="site-title">
      <div class="sec__head"><h2 class="sec__title" id="site-title">Website</h2></div>
      <p class="lead">Introducing DoruDAO’s core benefits and guiding visitors from their first interaction with the brand to the application.</p>
      <div class="block">
        <h3>Communicating the value of the protocol</h3>
        <p>We structured the landing page around the benefits of DUSD, highlighting its market-driven savings rate and cross-chain accessibility. Technical details are introduced progressively, with clear calls to action guiding visitors toward the application.</p>
        <figure class="shot reveal">
          <img src="{LOC}doru-hero.jpg" alt="DoruDAO landing page: hero and omnichain liquidity sections on the brand pink" loading="lazy" width="1600" height="1200">
        </figure>
      </div>
{fblock('Bringing the brand to life through interaction','We explored light and dark visual directions, combining interactive 3D elements, geometric illustrations and subtle motion. The brand symbol responds to user interactions, helping visitors explore the protocol’s features through a more engaging visual experience.','https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/3af201211655167.6ac4432ebf58b.jpg','Four hero explorations in light and dark','Hero explorations')}{fblock('Building trust through transparency','Dedicated sections highlight security audits, the bug bounty program, ecosystem integrations and investors. Visitors can explore the protocol’s security measures and understand its place within the broader DeFi ecosystem before connecting their wallets.','https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/138e21211655167.6ac4432ebde8c.jpg','Security, ecosystem and FAQ sections','Security, ecosystem and FAQ')}{fshot(D_MOB,'Mobile adaptation of the landing page on four phones','Mobile adaptation')}    </section>

    <section class="sec" aria-labelledby="app-title">
      <div class="sec__head"><h2 class="sec__title" id="app-title">Web application</h2></div>
      <p class="lead">Simplifying collateral management, stablecoin minting and yield generation across multiple networks.</p>
{fblock('Monitoring portfolio health at a glance','The dashboard brings net worth, collateral, debt and savings into a single overview. Each vault displays its loan-to-value ratio, liquidation price and color-coded health factor, helping users quickly identify positions that require attention.','../images/cases/doru-dashboard.jpg','Portfolio overview with five vaults, health factors and savings rate chart','Dashboard · portfolio overview')}{fblock('Simplifying collateral selection','Users can compare collateral assets by borrowing limits, stability fees and available minting capacity. Filters by asset type and network help narrow down the options and evaluate borrowing conditions before opening a vault.','../images/cases/doru-mint.jpg','Mint DUSD page with collateral table and three-step explainer','Mint · collateral list')}{fblock('Making liquidation risk visible before confirmation','The minting interface provides a real-time preview of how each transaction affects the user’s position. Loan-to-value ratios, health factors and liquidation prices update as users adjust their inputs, allowing them to assess risk before confirming a transaction.','../images/cases/doru-vault.jpg','wstETH vault with deposit and mint form showing before and after values','Vault · deposit &amp; mint')}{fblock('Making yield opportunities easier to compare','The Earn dashboard combines historical savings rates, estimated annual returns and deposit controls in a single view. Users can also compare yield opportunities across external protocols by APY, liquidity and network.','../images/cases/doru-earn.jpg','Earn page with savings rate chart, deposit form and partner pools','Earn · savings rate')}    </section>

    <section class="sec" aria-labelledby="impact-title">
      <div class="sec__head"><h2 class="sec__title" id="impact-title">Impact</h2></div>
      <ul class="stats reveal" style="margin:0">
        <li class="stat"><span class="stat__num">↑ ~25%</span><span class="stat__label">website-to-app conversion</span></li>
        <li class="stat"><span class="stat__num">↓ ~30%</span><span class="stat__label">time to first mint</span></li>
        <li class="stat"><span class="stat__num">↑ ~15%</span><span class="stat__label">mint completion rate</span></li>
      </ul>
    </section>

    <section class="sec" aria-labelledby="learn-title">
      <div class="sec__head"><h2 class="sec__title" id="learn-title">What I learned</h2></div>
      <ul class="items reveal">
        <li class="item"><div><h3 class="item__title">The role of branding in building trust</h3><p>Working on DoruDAO reinforced how much visual identity influences the perception of a financial product. Consistency, attention to detail and transparency all contribute to how users evaluate an unfamiliar protocol.</p></div></li>
        <li class="item"><div><h3 class="item__title">Connecting brand and product design</h3><p>Designing the identity, website and application together allowed us to establish a shared visual language. Decisions around typography, color and layout translated directly into reusable interface patterns across the product.</p></div></li>
        <li class="item"><div><h3 class="item__title">Helping users understand the consequences of their actions</h3><p>Previewing changes to collateral, debt and liquidation risk before confirmation became one of the most important design decisions. It gave users the information they needed to evaluate a transaction before committing to it.</p></div></li>
      </ul>
    </section>

{nextp('cluster.html','../images/cases/cluster-cover.jpg?v=2','Cluster','Helping users compare lending markets and manage borrowing risks.')}{CONTACT}''' + footer('../')
open(os.path.join(ROOT,'work','dorudao.html'),'w').write(dd.replace('__PATH__','work/dorudao.html').replace('__OGIMG__','og-dorudao.jpg'))
print('dorudao ok')

# ===================== Cluster case page =====================
CL = '../images/cases/cluster-'
def states(items, cols=2):
    imgs=''.join(f'          <img src="{CL}{f}.jpg" alt="{a}" loading="lazy">\n' for f,a in items)
    return f'''      <div class="states states--{cols} reveal">
{imgs}      </div>
'''
def cblock(title, text, inner):
    return f'''      <div class="block">
        <h3>{title}</h3>
        <p>{text}</p>
{inner}      </div>
'''
def cvideo(f, label):
    return f'''      <figure class="shot reveal">
        <video src="{CL}{f}.mp4" poster="{CL}{f}-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{label}"></video>
      </figure>
'''

def cshot(f, alt):
    return f'''      <figure class="shot reveal">
        <img src="{CL}{f}.jpg?v={V}" alt="{alt}" loading="lazy">
      </figure>
'''

cl = head('Cluster case study — Sergi Antoniuk',
  'Product design for Cluster, a cross-chain lending protocol: dashboard, markets, market page and every transaction state.', '../') + header('../') + f'''
  <main class="col" id="top">

    <section class="sec hero">
      <a href="../index.html#work" class="link back">{ic('l')}Back</a>
      <div class="chips"><span class="chip">Fintech</span><span class="chip">Web3</span><span class="chip">DeFi</span><span class="chip">dApp</span><span class="chip">Dashboard</span><span class="chip">Product design</span></div>
      <h1 class="cs-title">Helping users compare lending markets and manage borrowing risks</h1>
      <p class="cs-lede">Cluster is a cross-chain lending protocol that allows users to supply assets and borrow against their collateral across multiple networks. I designed the application end to end, focusing on market comparison, portfolio management and making borrowing risks visible throughout the transaction flow.</p>
      <figure class="shot" style="margin:0">
        <img src="{CL}market.jpg" alt="Cluster rETH market page with collateral chart, market stats, rates, interest rate model and deposit panel" width="1440" height="1702">
      </figure>
    </section>

    <!-- TODO(Sergi): confirm role, period and team. -->
    <section class="sec" aria-labelledby="summary-title">
      <div class="sec__head"><h2 class="sec__title" id="summary-title">Summary</h2></div>
      <dl class="rows reveal">
        <div class="row"><dt class="mono">Objective</dt><dd><p>Simplify the comparison of lending markets, interest rates and liquidity across multiple networks.</p><p>Help users understand borrowing risks and evaluate the impact of transactions on their financial positions.</p><p>Create a consistent lending and borrowing experience across desktop and mobile.</p></dd></div>
        <div class="row"><dt class="mono">Role</dt><dd>Product Designer</dd></div>
        <div class="row"><dt class="mono">Period</dt><dd>2024</dd></div>
        <div class="row"><dt class="mono">Team</dt><dd>Founder · Product Designer · Software Engineer</dd></div>
        <div class="row"><dt class="mono">Scope</dt><dd>UX research, Information architecture, User flows, UI design, Design system, Portfolio dashboard, Lending markets, Transaction flows, Cross-chain loans, Token swaps, Responsive design</dd></div>
      </dl>
    </section>

    <section class="sec" aria-labelledby="prob-title">
      <div class="sec__head"><h2 class="sec__title" id="prob-title">Three problems shaped the product</h2></div>
{prob('01','Comparing lending markets across networks','Interest rates, liquidity and utilization were spread across separate network-specific pages, making it difficult for users to compare lending opportunities and evaluate borrowing conditions.','Consolidating market data into a single view with network grouping and sorting could reduce the time needed to select a market.')}{prob('02','Limited visibility into transaction progress','Wallet approvals, transaction signing and blockchain confirmations happen in separate stages. Without clear feedback, users could struggle to understand whether a transaction was pending, completed or required further action.','Providing clear transaction states and actionable error messages could reduce abandonment and transaction-related support requests.')}{prob('03','Additional steps to acquire collateral','Users who needed liquid staking tokens such as wstETH or rETH had to leave the application, exchange their assets on an external platform and return to complete their deposit.','Integrating token swaps directly into the application could simplify the deposit process and improve completion rates.')}
    </section>

    <section class="sec" aria-labelledby="sol-title">
      <div class="sec__head"><h2 class="sec__title" id="sol-title">Solution</h2></div>
{cblock('Prioritizing portfolio health and borrowing risk','The dashboard brings net worth, net APY and health factor into a single overview. Supplied and borrowed assets are displayed side by side, allowing users to monitor their positions, manage collateral and explore available lending opportunities.', cshot('dashboard','Cluster dashboard with net worth, health factor, supplies, borrows and assets to borrow'))}{cblock('Simplifying market comparison across networks','Markets are grouped by network and organized around key decision-making metrics, including utilization, supply and borrow rates, and total collateral. Sorting controls and a dedicated section for popular markets help users narrow down their options.', cshot('markets','Markets page with popular markets carousel and chain-grouped market table'))}{cblock('Connecting market analysis with transaction execution','I designed the market detail page to bring historical performance, liquidity, interest rates and transaction controls into one view. Users can explore how utilization affects interest rates and supply, borrow, withdraw or repay assets without leaving the page.', '')}    </section>

    <section class="sec" aria-labelledby="flow-title">
      <div class="sec__head"><h2 class="sec__title" id="flow-title">Transaction flows</h2></div>
      <p class="lead">Providing clear feedback at every stage, from entering an amount to transaction confirmation.</p>
{cblock('Creating a consistent transaction experience','I designed a shared interaction pattern for deposits, withdrawals, borrowing and repayments. Each flow includes input validation, a transaction summary, estimated network fees, wallet approval and confirmation, with direct access to transaction details in the block explorer.', cshot('deposit','Four deposit states: empty amount, confirm deposit, approve in wallet and transaction successful'))}{cblock('Simplifying cross-chain borrowing','The borrowing flow is divided into three steps, covering loan configuration, wallet verification and transaction confirmation. A progress indicator keeps users aware of their current step, while a detailed position summary allows them to review collateral, borrowing capacity and liquidation risk before confirming.', cshot('loan','Six cross-chain loan states: borrow amount, receiving wallet, wallet verified, position summary, confirming loan and transaction successful'))}{cblock('Acquiring collateral without leaving the application','An integrated swap feature allows users to acquire liquid staking tokens directly within the lending platform. Exchange rates, estimated network fees, slippage and minimum received amounts are visible before confirmation, following the same interaction patterns as other transactions.', cshot('lsd','LSD list grouped by Ethereum and Solana networks')+cshot('swap-states','Three swap states: swap panel with rate and slippage, approve in wallet and swap submitted'))}    </section>

    <!-- TODO(Sergi): placeholder values, replace with real post-launch numbers. -->
    <section class="sec" aria-labelledby="impact-title">
      <div class="sec__head"><h2 class="sec__title" id="impact-title">Impact</h2></div>
      <ul class="stats reveal" style="margin:0">
        <li class="stat"><span class="stat__num">↑ ~20%</span><span class="stat__label">deposit completion rate</span></li>
        <li class="stat"><span class="stat__num">↓ ~30%</span><span class="stat__label">market selection time</span></li>
        <li class="stat"><span class="stat__num">↓ ~25%</span><span class="stat__label">transaction-related support tickets</span></li>
      </ul>
    </section>

    <section class="sec" aria-labelledby="learn-title">
      <div class="sec__head"><h2 class="sec__title" id="learn-title">What I learned</h2></div>
      <ul class="items reveal">
        <li class="item"><div><h3 class="item__title">Designing beyond the application interface</h3><p>Wallet approvals and blockchain confirmations are part of the overall user experience. Providing clear feedback during these interactions helps users understand what is happening and when their input is required.</p></div></li>
        <li class="item"><div><h3 class="item__title">Balancing risk and financial performance</h3><p>Designing a lending dashboard taught me how important information hierarchy is when financial decisions are involved. Keeping liquidation risk visible alongside potential returns helps users evaluate their positions more effectively.</p></div></li>
        <li class="item"><div><h3 class="item__title">Accounting for edge cases early in the design process</h3><p>Insufficient balances, rejected wallet signatures and failed transactions required dedicated interaction states. Designing these scenarios early helped me identify gaps in the core flows and establish consistent recovery patterns across the application.</p></div></li>
      </ul>
    </section>

{nextp('tao-bot.html','https://mir-s3-cdn-cf.behance.net/project_modules/max_3840_webp/68bc5f259639019.6b17eaca942ff.png','TAO.bot','Turning a fragmented trading experience into one unified workspace.')}{CONTACT}''' + footer('../')
open(os.path.join(ROOT,'work','cluster.html'),'w').write(cl.replace('__PATH__','work/cluster.html').replace('__OGIMG__','og-cluster.jpg'))
print('cluster ok')

open(os.path.join(ROOT,'robots.txt'),'w').write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
_urls=['','work/tao-bot.html','work/fundnova.html','work/dorudao.html','work/cluster.html']
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{u}</loc></url>\n' for u in _urls)+'</urlset>\n')
print('seo ok')
