#!/usr/bin/env python3
"""Writes the site's HTML pages from a shared shell so header and footer stay identical.
Run from anywhere: python3 tools/build.py"""
import os, datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
SITE = 'https://ryanhaecker88.github.io/methexis-institute/'   # the address the site is served from
BASE = '/methexis-institute/'   # the path it is served under; '/' once it has a domain of its own
PREVIEW = True   # True asks search engines to leave this copy alone; set False when it becomes the official site
YEAR = datetime.date.today().year
EMAIL = 'info@methexisinstitute.org'

MARK = '''<svg class="brand__mark" viewBox="0 0 40 40" aria-hidden="true" focusable="false">
  <g fill="none" stroke="currentColor" stroke-width="1.3">
    <circle cx="20" cy="20" r="17.5"/>
    <ellipse cx="20" cy="20" rx="17.5" ry="6.5" transform="rotate(-22 20 20)"/>
    <ellipse cx="20" cy="20" rx="6.5" ry="17.5" transform="rotate(28 20 20)"/>
    <ellipse cx="20" cy="20" rx="12" ry="17.5" transform="rotate(-62 20 20)"/>
  </g>
  <circle cx="20" cy="20" r="2.3" fill="currentColor"/>
</svg>'''

LOGO = '<img class="brand__logo" src="img/logo-mark.png" srcset="img/logo-mark@2x.png 2x, img/logo-mark@3x.png 3x" width="43" height="48" alt="">'

NAV = [('about.html', 'About'), ('research.html', 'Research'), ('outreach.html', 'Outreach'), ('network.html', 'Trinitarian Ontology Network'), ('theatre.html', 'Theatre Troupe')]

def shell(*, path, title, description, body, current=None, home=False):
    links = ''.join(
        '\n        <a href="{}"{}>{}</a>'.format(href, ' aria-current="page"' if href == current else '', label)
        for href, label in NAV)
    return f'''<!doctype html>
<html lang="en-GB" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#4682B4">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Methexis Institute">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{SITE}{'' if path == 'index.html' else path}">
  <meta property="og:image" content="{SITE}img/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@MethexisATX">
  <link rel="icon" href="img/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="img/favicon-192.png" sizes="192x192" type="image/png">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
  <link rel="preload" href="fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/eb-garamond-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="css/styles.css?v=2">
  {'<script src="js/hierarchy.js" defer></script>' if home else ''}
  <script src="js/site.js" defer></script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap site-header__inner">
      <a class="brand" href="index.html" aria-label="Methexis Institute, home">
        {LOGO}
        <span class="brand__name">Methexis Institute<small>Theology &amp; Philosophy</small></span>
      </a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
      <nav class="nav" id="nav" aria-label="Site">{links}
        <a class="button button--small" href="donate.html"{' aria-current="page"' if current == 'donate.html' else ''}>Donate</a>
      </nav>
    </div>
  </header>

  <main id="main">
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <a class="brand" href="index.html">{MARK}<span class="brand__name">Methexis Institute<small>Austin, Texas</small></span></a>
          <p style="margin-top:1.2rem;max-width:36ch">An independent, non-denominational research institute for the advanced study of theology and philosophy.</p>
        </div>
        <div>
          <h4>Contact</h4>
          <ul>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li>Austin, Texas</li>
            <li><a href="donate.html">Donate</a></li>
          </ul>
        </div>
        <div>
          <h4>Follow</h4>
          <ul>
            <li><a href="https://www.youtube.com/@MethexisInstitute" rel="noopener">YouTube</a></li>
            <li><a href="https://www.x.com/MethexisATX" rel="noopener">X</a></li>
            <li><a href="https://www.instagram.com/methexisatx/" rel="noopener">Instagram</a></li>
            <li><a href="https://www.facebook.com/MethexisATX/" rel="noopener">Facebook</a></li>
          </ul>
        </div>
      </div>
      <div class="small">
        <span>&copy; <span class="year">{YEAR}</span> Methexis Institute. A 501(c)(3) non-profit charity.</span>
        <span>Set in Cormorant Garamond and EB Garamond, both under the SIL Open Font Licence.</span>
      </div>
    </div>
  </footer>
</body>
</html>
'''

# ---------------------------------------------------------------------------
# shared fragments
# ---------------------------------------------------------------------------

DIRECTORS = [
    ('RH', 'Ryan Haecker', 'President, Director and Fellow',
     'A theologian and philosopher working in systematic and historical theology on the theological questions raised by logic, science and technology. He is a Fellow of the American Academy in Rome, the author of two books and more than fifty articles, and the editor of <em>New Trinitarian Ontologies</em> (Cascade).'),
    ('MB', 'Matthew Boulter', 'Director and Fellow',
     'An Episcopal priest and philosopher based in Austin, with a doctorate in medieval philosophy on Joseph Ratzinger\u2019s reading of Bonaventure. He hosts the podcast <em>Slain by Love</em>.'),
]
ADVISORS = [
    ('JM', 'John Milbank', 'Chair of the Board of Advisors',
     'Professor Emeritus of Religion, Politics and Ethics at the University of Nottingham, where he is President of the Centre of Theology and Philosophy and of the Centre for Social Renewal; formerly of Lancaster, Cambridge and Virginia, and a founder of the Radical Orthodoxy movement.'),
    ('CC', 'Conor Cunningham', 'Advisor',
     'Associate Professor in Theology and Philosophy at the University of Nottingham, formerly a Fellow of the Center of Theological Inquiry at Princeton; writer and presenter of the BBC documentary <em>Did Darwin Kill God?</em> and co-editor of three book series.'),
    ('DB', 'Daniel Bonevac', 'Advisor',
     'Professor of Philosophy at the University of Texas at Austin, working in metaphysics, logic and ethics. His book <em>Reduction in the Abstract Sciences</em> won the Johnsonian Prize, and his lectures reach a wide audience through his educational channel.'),
    ('AB', 'Anthony Baker', 'Advisor',
     'Clinton S. Quin Professor of Systematic Theology at the Seminary of the Southwest in Austin, where he has taught since 2004, and the author of <em>Leaving Emmaus</em> and <em>Diagonal Advance</em>.'),
    ('NJ', 'Nathan Jennings', 'Advisor',
     'J. Milton Richardson Professor of Liturgics and Anglican Studies at the Seminary of the Southwest, writing on liturgical theology and Christian Platonism; educated at the University of Texas, Yale Divinity School and the University of Virginia.'),
]

PHOTOS = {   # portraits in img/people/, shown in the round in place of the initials
    'Ryan Haecker': 'img/people/ryan-haecker.jpg',
    'Matthew Boulter': 'img/people/matthew-boulter.jpg',
    'John Milbank': 'img/people/john-milbank.jpg',
    'Conor Cunningham': 'img/people/conor-cunningham.jpg',
    'Daniel Bonevac': 'img/people/daniel-bonevac.jpg',
}

def person(initials, name, role, bio):
    mark = (f'<img src="{PHOTOS[name]}" alt="" width="264" height="264" loading="lazy" decoding="async">'
            if name in PHOTOS else initials)
    return f'''        <article class="person">
          <div class="person__mark" aria-hidden="true">{mark}</div>
          <div>
            <h3>{name}</h3>
            <p class="role">{role}</p>
            <p>{bio}</p>
          </div>
        </article>'''

def people_group(heading, people):
    return f'''      <div class="people-group">
        <h3>{heading}</h3>
        <div class="people">
{chr(10).join(person(*p) for p in people)}
        </div>
      </div>'''

UNITS = [
    ('I', 'Trinitarian Ontology', 'research.html#trinitarian-ontology',
     'An account of being in which relation comes first. Where classical metaphysics began from isolated, self-subsistent substances, Trinitarian ontology reads unity and difference, identity and otherness, after the pattern of the divine persons, so that created things receive their existence by sharing in the divine life and reciprocal love belongs to the ground of what is.'),
    ('II', 'Jesuit Cybernetic Culture Research Unit', 'research.html#jccru',
     'Ignatian spirituality, systems theory and the philosophy of technology, read together. From the combinatorial machines of Athanasius Kircher to the evolutionary convergence of Teilhard de Chardin, the Jesuit tradition treated communication and control as matters of discernment; the unit brings that inheritance to bear on artificial intelligence, media and digital culture.'),
    ('III', 'Speculative Angelology', 'research.html#speculative-angelology',
     'The nature, order and mediating work of incorporeal intelligences, from the Dionysian hierarchies to the scholastic treatises on immaterial substance, set beside contemporary questions in information theory, the philosophy of mind and speculative realism.'),
]

def unit_cards():
    return '\n'.join(f'''        <article class="unit">
          <div class="unit__numeral" aria-hidden="true">{n}</div>
          <h3>{title}</h3>
          <p>{text}</p>
          <a href="{href}">Read about the unit</a>
        </article>''' for n, title, href, text in UNITS)

SUPPORT_BAND = f'''    <section class="section section--steel" id="support" aria-labelledby="support-h">
      <div class="wrap support-band">
        <div>
          <p class="label">Support</p>
          <h2 id="support-h" style="margin-top:0.8rem">Fund the work the universities will not</h2>
          <p class="lede" style="margin-top:1rem">The Institute exists to sponsor critical but underfunded research. Gifts may be unrestricted, in support of its general purposes, or restricted to a named fellow or project.</p>
          <div class="actions">
            <a class="button button--ivory" href="donate.html">Ways to give</a>
            <a class="button button--onsteel" href="mailto:{EMAIL}?subject=Supporting%20the%20Methexis%20Institute">Write to us</a>
          </div>
        </div>
        <div>
          <p class="fine">The Methexis Institute is a 501(c)(3) non-profit charity. Gifts are deductible to the extent the law allows; the Institute will acknowledge every gift in writing.</p>
          <p class="fine">Restricted gifts are held for the scholar or project you name and are reported to you as the work proceeds.</p>
        </div>
      </div>
    </section>'''

# ---------------------------------------------------------------------------
# pages
# ---------------------------------------------------------------------------

HOME = f'''    <section class="hero" aria-labelledby="hero-h">
      <div class="wrap hero__inner">
        <div>
          <p class="label">Austin, Texas</p>
          <h1 id="hero-h">Methexis Institute</h1>
          <p class="hero__greek">μέθεξις <span>participation</span></p>
          <div class="hero__strap"><p>The advanced study of theology and philosophy, undertaken together rather than apart.</p></div>
          <div class="actions">
            <a class="button button--ivory" href="research.html">The research units</a>
            <a class="button button--onsteel" href="outreach.html#forbidden-books">Join a reading group</a>
          </div>
        </div>
        <div class="rig">
          <canvas class="rig__canvas" id="rig" role="img" aria-label="An armillary sphere of nine turning rings about a still centre, after the nine orders of the celestial hierarchy. Drag to turn it."></canvas>
          <img class="rig__still" src="img/rig-still.png" srcset="img/rig-still.png 1x, img/rig-still@2x.png 2x" width="680" height="680" alt="An armillary sphere of nine rings about a still centre, drawn in fine gold lines on steel blue." decoding="async">
          <div class="rig__foot">
            <p class="rig__caption"><em>The nine orders.</em> Three triads turning about a still centre, after the celestial hierarchy of Dionysius. Drag to turn it.</p>
            <button class="button button--onsteel button--small pause" type="button" aria-pressed="false">Pause</button>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="participation" aria-labelledby="participation-h">
      <div class="wrap two-col">
        <div class="prose prose--drop">
          <p class="label">§ I &nbsp; On the name</p>
          <h2 id="participation-h" style="margin:0.8rem 0 1.4rem">A word taken from Plato</h2>
          <p>Methexis is Plato\u2019s word for participation: the relation by which a particular thing shares in the form that makes it what it is, so that a just act is just by partaking of justice itself. The Neoplatonists made participation the structure of reality as a whole, a descending order in which each level receives what it is from the one above; and Christian thinkers from Dionysius to Aquinas took the word further still, describing creation itself as a participation in the divine.</p>
          <p>The Institute takes its name from this idea, and from a conviction that follows from it: that theology and philosophy participate in one another. Their separation is a relic of the late-medieval university, which cut the method of philosophy loose from its highest idea, and neither discipline has been the better for it. The main currents of Western culture cannot be understood without both the Hebraic and the Hellenic inheritance, and the influence of the world\u2019s religions cannot be reckoned with unless the ideas that formed them are interrogated in earnest.</p>
        </div>
        <aside class="aside" aria-label="Definition of methexis">
          <div class="headword">μέθεξις<small>methexis, noun</small></div>
          <p>Participation; a sharing in. In Plato, the relation of a particular to the form it partakes of (<em>metechein</em>, to have a share in), examined at length in the <em>Parmenides</em>. In the Christian Platonists, the manner in which creatures have their being from God without being God.</p>
          <p class="ref">Hence the Institute\u2019s method: to draw out the theological reach of philosophy and the philosophical reason of theology, in conversation with the leading currents of contemporary thought.</p>
        </aside>
      </div>
    </section>

    <section class="section section--tint" id="approach" aria-labelledby="approach-h">
      <div class="wrap">
        <div class="section__head">
          <p class="label">§ II &nbsp; The Institute</p>
          <h2 id="approach-h">Independent, non-denominational, non-profit</h2>
          <p class="lede">For many years the progress of theology and philosophy has depended on the priorities of universities and grant-making bodies. The Institute was founded to offer another route.</p>
        </div>
        <div class="actions" style="margin-top:0"><a class="button button--ghost" href="about.html">About the Institute</a></div>
      </div>
    </section>

    <section class="section" id="programme" aria-labelledby="programme-h">
      <div class="wrap">
        <div class="section__head section__head--row">
          <div>
            <p class="label">§ III &nbsp; Programme</p>
            <h2 id="programme-h">Reading, conferring, discussing</h2>
          </div>
          <a class="button button--ghost" href="outreach.html">Outreach</a>
        </div>
        <div class="events">
          <article class="event">
            <p class="when">Every Sunday · 1 pm Central</p>
            <h3>Forbidden Books</h3>
            <p>A student-led reading group for the advanced study of theology and philosophy, meeting weekly in Austin and online. Recent readings have ranged from Evagrius of Pontus and Solovyov to Foucault and von Balthasar.</p>
            <p class="meta">Hybrid: in person and online. Write for the location and the link.</p>
            <a class="more" href="outreach.html#forbidden-books">The reading list</a>
          </article>
          <article class="event">
            <p class="when">9 to 11 October 2026 · Villanova</p>
            <h3>The JCCRU at PMR 2026</h3>
            <p>A panel of the Patristics, Medieval and Renaissance Conference at Villanova University, recovering the theological ancestry of cybernetics from the Jesuit tradition in the light of Trinitarian ontology.</p>
            <p class="meta">Online and in person. Panel schedule to be announced.</p>
            <a class="more" href="research.html#jccru">About the panel</a>
          </article>
          <article class="event event--recent">
            <p class="when">Held 11 July 2026 · Austin</p>
            <h3>David Bentley Hart</h3>
            <p>A discussion of <em>All Things Are Full of Gods</em> with its author, held online and in person at the Seminary of the Southwest.</p>
            <p class="meta">A recording will be made available through the Institute\u2019s channel.</p>
            <a class="more" href="outreach.html#conversations">About the event</a>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--tint" id="people" aria-labelledby="people-h">
      <div class="wrap">
        <div class="section__head section__head--row">
          <div>
            <p class="label">§ IV &nbsp; People</p>
            <h2 id="people-h">Directors and advisors</h2>
          </div>
          <a class="button button--ghost" href="about.html#people">Everyone</a>
        </div>
{people_group('Directors', DIRECTORS)}
{people_group('Board of Advisors', ADVISORS[:3])}
      </div>
    </section>

{SUPPORT_BAND}
'''

ABOUT = f'''    <section class="page-head">
      <div class="wrap">
        <p class="label">About</p>
        <h1>A new institute for an old conversation</h1>
        <p class="lede">The Methexis Institute is an Austin-based research institute that promotes the advanced study of theology and philosophy, on the conviction that the two cannot be understood apart.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="purpose-h">
      <div class="wrap two-col">
        <div class="prose prose--drop">
          <p class="label">Our purpose</p>
          <h2 id="purpose-h" style="margin:0.8rem 0 1.4rem">Bridging a division that was never in the subject</h2>
          <p>Theology and philosophy were divided by the late-medieval university, which separated the method of philosophy from its highest idea. The division has become so familiar that it can seem to lie in the things themselves, but it does not. The Institute was founded to bridge it: to explore the theological potential of philosophy and the philosophical rationale of theology, and to draw out the deeper meaning of each in conversation with the leading currents of contemporary thought.</p>
          <p>We do not think the main currents of Western culture can be comprehended without knowledge of both the Hebraic and the Hellenic traditions, nor the influence of the major world religions grappled with unless the seminal ideas that continue to shape our world are interrogated directly. That is the work the Institute exists to sponsor.</p>
          <h2 style="margin:2.4rem 0 1.2rem">A new initiative</h2>
          <p>For many years the progress of theology and philosophy has been held back by the priorities of universities and grant-making institutions. The Institute proposes another way: an independent, non-denominational and non-profit corporation designed to sponsor critical yet underfunded currents of academic research in both disciplines. Its sponsorship takes three forms: raising funds, hosting events, and publicising the scholarly work and public engagement of its research fellows, advisors and associates.</p>
          <h2 style="margin:2.4rem 0 1.2rem">Our aim</h2>
          <p>We are building a hybrid platform through which our directors and fellows can raise support for innovative research. The short-term goal is a fair and financially sustainable Institute able to collect and distribute funding for critical yet underfunded scholarship. To that end we solicit unrestricted donations in support of the Institute\u2019s general purposes, and restricted donations made on behalf of specific members and research projects.</p>
        </div>
        <div>
          <aside class="aside">
            <div class="headword">At a glance</div>
            <dl class="facts" style="margin-top:1rem">
              <dt>Founded</dt><dd>Austin, Texas, as an independent research institute</dd>
              <dt>Status</dt><dd>501(c)(3) non-profit charity; non-denominational</dd>
              <dt>Fields</dt><dd>Theology and philosophy, studied together</dd>
              <dt>Work</dt><dd>Fundraising, events, and the publication and promotion of fellows\u2019 research</dd>
              <dt>Units</dt><dd>Trinitarian Ontology; the Jesuit Cybernetic Culture Research Unit; Speculative Angelology</dd>
              <dt>Contact</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
            </dl>
          </aside>
          <aside class="aside" style="margin-top:1.5rem">
            <div class="headword">Support the work</div>
            <p>The Institute is funded by gifts. Unrestricted gifts sustain its general purposes; restricted gifts follow a named scholar or project.</p>
            <div class="actions" style="margin-top:1rem"><a class="button" href="donate.html">Ways to give</a></div>
          </aside>
        </div>
      </div>
    </section>

    <section class="section section--tint" id="people" aria-labelledby="people-h">
      <div class="wrap">
        <div class="section__head">
          <p class="label">People</p>
          <h2 id="people-h">Directors, advisors and fellows</h2>
        </div>
{people_group('Directors', DIRECTORS)}
{people_group('Board of Advisors', ADVISORS)}
        <div class="people-group">
          <h3>Fellows</h3>
          <p>The Institute appoints research fellows whose projects it helps to fund and to publicise. The directors serve as its first fellows; further appointments will be announced here. Scholars interested in a fellowship are invited to <a href="mailto:{EMAIL}?subject=Fellowship%20enquiry">write to the Institute</a>.</p>
        </div>
      </div>
    </section>

{SUPPORT_BAND}'''

TOPICS = [
    ('Neo-Llullist computing', 'The concealed theological lineage of computation, from Ramon Llull and Athanasius Kircher to the grammar of the modern computer.'),
    ('Ignatian spirituality and spiritual organology', 'The <em>Spiritual Exercises</em> read as a practice for the automation of reflection, and what a Jesuit spiritual organology might be.'),
    ('Christogenesis beyond the Omega Point', 'Teilhard de Chardin\u2019s pneumatic account of evolution set against inhuman and accelerationist teleologies.'),
    ('Critiques of post-Heideggerian cybernetics', 'Stiegler, Hui, Plant, Fisher, Land and Negarestani re-read with the help of the ressourcement theologians: Przywara, de Lubac, von Balthasar.'),
    ('Trinitarian ontologies of computers', 'A hyperdigital grammar, a digital analogy of being, and the theological foundations of a Trinitarian ontology of the machine.'),
    ('The cybernetic crisis and the future of philosophy', 'Whether computational automation seals the end of philosophy or opens a new religious turn in cybernetic theory.'),
]

# Research outputs, drawn from the President's curriculum vitae (September 2026).
# Each entry: (year label, html). Titles keep their published form.
def tag(t):
    return f'<span class="tag">{t}</span>'

TO_PUBS = {
    'Books and edited volumes': [
        ('2026', '<em>Restoring Reason: Origen’s Theology of Logic</em> (Verlag Karl Alber, 2026).'),
        ('2025', '<em>New Trinitarian Ontologies</em>, vol. 1, proceedings of the New Trinitarian Ontologies Conference and Symposium, ed. John Milbank, Ryan Haecker and Jonathan Lyonhart (Eugene, OR: Cascade, 2025).'),
        ('', '<em>Analogy and Dialectic: The Logic and Grammar of the Trinity</em>. ' + tag('in preparation')),
    ],
    'Chapters and articles': [
        ('2026', '‘Hegel’s Dialectical Syllogism: A Contribution to Theology of Logic’, <em>Logica Universalis</em> (2026), proceedings of the 3rd World Congress of Logic and Religion. <a href="https://doi.org/10.1007/s11787-026-00419-4" rel="noopener">doi:10.1007/s11787-026-00419-4</a>'),
        ('2026', '‘Origen’s Logic: Analytical or Dialectical?’, in <em>Origen’s Philosophical Engagement</em>, ed. Ilaria Ramelli, <em>Studia Patristica</em>, proceedings of the 19th International Conference on Patristic Studies, Oxford (Leuven: Peeters, 2026).'),
        ('2025', '‘The Light of Christian Gnosis: Logic, Dialectic, and the Divine Intellect in Origen of Alexandria’, in <em>Human and Divine Nous from Ancient to Byzantine and Renaissance Philosophy and Religion</em>, ed. Ilaria Ramelli (Leiden: Brill, 2025). ' + tag('forthcoming')),
        ('2025', '‘Prolegomenon to New Trinitarian Ontologies’, in <em>New Trinitarian Ontologies</em>, vol. 1 (Cascade, 2025).'),
        ('2024', '‘The Novelty of Trinitarian Ontology: In Response to Thomas Joseph White and John Betz’, in <em>Trinitarian Ontologies: Towards a Trinitarian Transformation of Philosophy</em>, ed. Eduard Fiedler and Pavel Frývaldský (Verlag Karl Alber, 2024).'),
        ('2024', '‘Gothic Fireflies: The Trinitarian Grammar of Analogy in Pseudo-Dionysius the Areopagite’, <em>Analogia</em> 18 (2024), special issue on Dionysius the Areopagite, ed. Sam Bennett. <a href="https://analogiajournal.com/volume/volumes-18-20-dionysius-the-areopagite/" rel="noopener">analogiajournal.com</a>'),
        ('2021', '‘Triadic Circles: On the Trinity as the Structure of the System in Origen’s <em>On First Principles</em>’, <em>Studia Patristica</em> CXI, proceedings of the 18th International Conference on Patristic Studies, vol. 8: Origen, ed. Markus Vinzent (Leuven: Peeters, 2021), pp. 91 - 100.'),
        ('2021', '‘The First Principles of Origen’s Logic: An Introduction to Origen’s Theology of Logic’, in <em>Prokopé: Origen and the Origenian Tradition on Progress</em>, ed. Maria Fallica, Early Christianity in the Context of Antiquity (Peter Lang, 2021), pp. 67 - 83. <a href="https://www.peterlang.com/document/1275681" rel="noopener">peterlang.com</a>'),
        ('2018', '‘The Logic of the Logos: A New Theology of Logic’, <em>Proceedings of the Seventh World Conference on Metaphysics</em> (2018), pp. 669 - 673.'),
    ],
    'Papers and convenings': [
        ('2026', 'Keynote, World Congress of Logic and Religion, University of British Columbia, Vancouver, September 2026: ‘Origen Against Paradox: A Theological Analysis of the Liar’s Paradox in Titus 1:12’.'),
        ('2025', 'Nicaea and the Church of the Third Millennium, International Orthodox Theological Association and the Angelicum, Rome, June 2025: ‘From God to God: Trinitarian Ontology in Gregory of Nyssa’.'),
        ('2024', 'International Conference on Patristic Studies XIX, University of Oxford, August 2024: ‘Restoring Reason: Theology of Logic in Origen of Alexandria’ (invited); D Society, Faculty of Divinity, University of Cambridge, January 2024: ‘Theology of Logic: A New Introduction to Absolute Knowing’ (invited).'),
        ('2023', 'Persons from the Trinity: Trinitarian Ontology and Personalism, Charles University, Prague, April 2023, and the Relational Ontologies Research Network, Pontifical University of the Holy Cross, Rome, November 2023: ‘The Novelty of Trinitarian Ontology’ (invited).'),
        ('2019 - 2023', 'Convenor of the New Trinitarian Ontologies conference (University of Cambridge, September 2019) and symposium (March 2020), and of the New Trinitarian Ontologies panels of the European Academy of Religion (Bologna 2020, Münster 2021, St Andrews 2023).'),
    ],
}

JCCRU_PUBS = {
    'Books': [
        ('', '<em>Jesuit Cybernetics: The Religious Origins and Destiny of Cybernetic Theory</em>. ' + tag('in preparation')),
    ],
    'Chapters and articles': [
        ('2026', '‘Jesuit Cybernetics: The Hyperpersonality of Cosmotechnics’, in <em>Doing Theology Digitally</em>, ed. Annika Krahn, Ralf-Peter Reimann, Frank Seifert and Axel Siegemund (Baden-Baden: Nomos, 2026), pp. 51 - 93. <a href="https://www.nomos-shop.de/de/p/doing-theology-digitally-978-3-7560-0894-0" rel="noopener">nomos-shop.de</a>'),
        ('2026', '‘Jesuit Cybernetics: Hyperpersonal Cosmotechnics’, in <em>Cybernetics for the 21st Century</em>, vol. 2: <em>Cybernetics to Come</em>, ed. Yuk Hui (Hong Kong: Hanart Press, 2026). ' + tag('forthcoming')),
        ('2026', '‘Jesuit Cybernetics: The Neo-Llullist Combinatorics of the Spirit’, in <em>Proceedings of the Triertium Conference</em>, ed. Eduard Fiedler et al., Studies on Triadic Ontology and Trinitarian Philosophy (Verlag Karl Alber, 2026). ' + tag('forthcoming')),
        ('2026', '‘Jesuit Cybernetics: The Chthonic Origins of the Digital Among Idaean Dactyls’, <em>Aetheria Symposia</em> I, BLAXXKY Journal (2026). ' + tag('forthcoming')),
        ('2023', '‘Via Digitalis: From the Postdigital to the Hyperdigital’, <em>Postdigital Science and Education</em> 5.3 (2023), pp. 823 - 850. <a href="https://doi.org/10.1007/s42438-023-00413-9" rel="noopener">doi:10.1007/s42438-023-00413-9</a>'),
        ('2023', '‘The Silicon Bough: A Report on Hyperdigital Magic’, <em>Religion &amp; Theology</em> 30 (2023), special issue ‘Magic and Mischief: Philosophy, Theology, and the Sciences’, ed. Khegan Delport and Annette Potgieter, pp. 266 - 292. <a href="https://doi.org/10.1163/15743012-bja10065" rel="noopener">doi:10.1163/15743012-bja10065</a>'),
        ('2023', '‘Hyperdigital Designs: A Report on Cybernetic Grammar at its Highest Point’, William Temple Foundation, July 2023. <a href="https://williamtemplefoundation.org.uk/hyperdigital-designs" rel="noopener">williamtemplefoundation.org.uk</a>'),
        ('2022', '‘Sacramental Engines: The Trinitarian Ontology of Computers in Charles Babbage’s Analytical Engine’, <em>Religions</em> 13.8 (2022), 757. <a href="https://doi.org/10.3390/rel13080757" rel="noopener">doi:10.3390/rel13080757</a>'),
        ('2019', '‘Artificial Intelligence in the Image of God’, William Temple Foundation, December 2019. <a href="https://williamtemplefoundation.org.uk/blog-artificial-intelligence-in-the-image-of-god/" rel="noopener">williamtemplefoundation.org.uk</a>'),
    ],
    'Papers and convenings': [
        ('2026', 'Creatio Continua, Pontifical University of John Paul II, Kraków, October 2026: ‘Jesuit Cybernetics: A Hope that Passes through the AI Apocalypse’ (invited); and the unit’s panel at the Patristics, Medieval and Renaissance Conference, Villanova University, October 2026.'),
        ('2025', 'Triertium: A Trinitarian Synthesis of Wisdom, Palacký University, Olomouc, December 2025: ‘Jesuit Cybernetics: The Trinitarian Ontology of Computers’ (invited); Bios and Techne Symposium, International Academy for Bioethical Inquiry, Kraków, July 2025: ‘Jesuit Cybernetics: In Search of the Tree of Technics’ (invited).'),
        ('2023', 'Diverse Intelligences Summit, St Andrews, July 2023: ‘Hyperdigital Designs: Cybernetic Grammar at its Highest Point’ (invited); Artificial and Spiritual Intelligence, International Society for Science and Religion, June 2023: ‘Sacramental Engines: Charles Babbage’s Cybernetic Daimonology’; convenor of the Hyperdigital Designs workshop, Cambridge Digital Humanities, June 2023.'),
        ('2019 - 2020', '‘God and the Machine: Religious Perspectives on Artificial Intelligence’, Cambridge Festival of Ideas, September 2019, and the European Forum Alpbach, August 2020 (invited).'),
    ],
}

SA_PUBS = {
    'Books': [
        ('', '<em>Speculative Angelology: Winged Contingency</em> (Cascade Books). ' + tag('in preparation')),
    ],
    'Chapters and articles': [
        ('2022', '‘Origen’s Speculative Angelology’, in <em>Inventer les Anges de l’Antiquité à Byzance: Conceptions, Représentations, Perceptions</em>, ed. D. Lauritzen, Travaux et Mémoires 25 (Paris: Collège de France and De Boccard, 2022), pp. 95 - 114.'),
        ('2021', '‘The Stars an Altar: Angelic Worlds in Origen of Alexandria’, <em>Noesis: Theology, Philosophy, Poetics</em> 8 (2021), pp. 98 - 107.'),
        ('2019', '‘What do Angels Sing? Recent Reflections on the Pythagorean Harmonia Mundi’, <em>Noesis: Theology, Philosophy, Poetics</em> 6 (2019), pp. 39 - 45.'),
    ],
    'Papers and convenings': [
        ('2026', 'Nature Lost, Nature Regained: Rethinking Nature Across Theology, Philosophy, and the Sciences, Pontifical University of the Holy Cross, Rome, June 2026: ‘Angel-Oriented Ontology: Angelic Physics after Speculative Realism’ (invited).'),
        ('2023', 'Convenor of the Speculative Angelologies seminar, Relational Ontologies Research Network, Pontifical University of the Holy Cross, Rome, December 2023; American Academy in Rome, Research Fellows Workshop, November 2023: ‘Arcades of Angels: A Tour of the Spiritual Topography of Rome’; Patristics, Medieval and Renaissance Conference, Villanova University, October 2023: ‘Origen’s Speculative Angelology’.'),
        ('2020', 'Inventer les Anges de l’Antiquité à Byzance, Sorbonne Université, Paris, July 2020: ‘On the First Principles of Origen’s Angelology’ (invited).'),
        ('2018', 'Cambridge Festival of Ideas, Emmanuel College, October 2018: ‘What Have the Angels Ever Done For Us?’; Presences: Modalities, Stimmung, Intensity, Emmanuel College, September 2018: ‘What do Angels Sing? Recent Reflections on the Harmonia Mundi’.'),
    ],
}

TO_INTRO = 'Work from the unit\u2019s programme by the Institute\u2019s President, Ryan Haecker.'
JCCRU_INTRO = 'The unit\u2019s published and forthcoming work, by Ryan Haecker, under the running title <em>Jesuit Cybernetics</em>, together with the hyperdigital studies from which it grew.'
SA_INTRO = 'The unit\u2019s work to date, by Ryan Haecker, ahead of the monograph in preparation.'

def pubs_block(intro, groups):
    parts = ['        <div class="outputs">\n          <h3>Outputs</h3>\n          <p>' + intro + '</p>']
    for heading, entries in groups.items():
        parts.append('          <h4>' + heading + '</h4>\n          <dl class="pubs">')
        for year, html in entries:
            parts.append('            <dt>' + year + '</dt><dd>' + html + '</dd>')
        parts.append('          </dl>')
    parts.append('        </div>')
    return '\n'.join(parts)

SEMINARS = [
    ('IV', 'October 2026', 'Jesuit Cybernetic Culture Research Unit', 'The unit’s panel at the Patristics, Medieval and Renaissance Conference, Villanova University, online and in person. <a href="research.html#jccru">The panel’s themes.</a>', True),
    ('III', 'March 2026', 'Contra Strauss: The Theological-Political Problem', 'A seminar in Austin on Leo Strauss and the relation of theology to politics.', False),
    ('II', 'March 2026', 'Katerina Kolozova, <em>Cut of the Real</em>', 'A seminar in Austin on Kolozova’s <em>Cut of the Real: Subjectivity in Poststructuralist Philosophy</em>.', False),
    ('I', 'August 2025', 'The Whole Mystery of Christ', 'A seminar at the Seminary of the Southwest, Austin, on Jordan Daniel Wood’s <em>The Whole Mystery of Christ: Creation as Incarnation in Maximus Confessor</em>, with a response from Ryan Haecker.', False),
]

def seminar_cards():
    out = []
    for n, when, title, text, nxt in SEMINARS:
        cls = ' class="is-next"' if nxt else ''
        out.append('          <li' + cls + '>\n            <div class="when">Seminar ' + n + ' · ' + when + '</div>\n            <h3>' + title + '</h3>\n            <p>' + text + '</p>\n          </li>')
    return '\n'.join(out)

RESEARCH = f'''    <section class="page-head">
      <div class="wrap">
        <p class="label">Research</p>
        <h1>Three units, one question</h1>
        <p class="lede">Each unit approaches from a different side the question the Institute exists to ask: how the created order participates in its ground, and what that participation asks of thought. Beneath each unit stand its outputs to date: books, chapters, articles and papers.</p>
      </div>
    </section>

    <section class="section" id="trinitarian-ontology" aria-labelledby="to-h">
      <div class="wrap">
        <div class="two-col">
          <div class="prose">
            <p class="label">Unit I</p>
            <h2 id="to-h" style="margin:0.8rem 0 1.4rem">Trinitarian Ontology</h2>
            <p>Trinitarian ontology interprets the nature of being through the relational, personal and dynamic structure of the Trinity. Classical metaphysics gave pride of place to the isolated, self-subsistent substance; the Trinitarian alternative holds that ultimate reality is relational and communicative through and through, so that unity and diversity, identity and difference, coexist without either division or collapse.</p>
            <p>On this view every created thing has its ground in the eternal life of the divine persons. Relationality, love and the reciprocal indwelling the Greek fathers called <em>perichoresis</em> are not secondary attributes added to being, but the dynamic in which being consists. The unit pursues the consequences of that claim for metaphysics, for the theology of creation, and for the philosophy of logic and science.</p>
          </div>
          <div>
            <aside class="aside">
              <div class="headword">In print</div>
              <p><em>New Trinitarian Ontologies</em>, vol. 1, edited by John Milbank, Ryan Haecker and Jonathan Lyonhart (Cascade, 2025), gathers the unit\u2019s programme with contributions from the wider field.</p>
              <p><em>Restoring Reason: Origen\u2019s Theology of Logic</em>, by Ryan Haecker (Verlag Karl Alber, 2026), sets out the theology of logic on which the unit\u2019s work rests.</p>
            </aside>
            <aside class="aside" style="margin-top:1.5rem">
              <div class="headword">The Network</div>
              <p>The unit\u2019s work is carried on in company through the <a href="network.html">Trinitarian Ontology Network</a>.</p>
            </aside>
          </div>
        </div>
{pubs_block(TO_INTRO, TO_PUBS)}
      </div>
    </section>

    <section class="section section--tint" id="jccru" aria-labelledby="jccru-h">
      <div class="wrap">
        <div class="two-col">
          <div class="prose">
            <p class="label">Unit II</p>
            <h2 id="jccru-h" style="margin:0.8rem 0 1.4rem">Jesuit Cybernetic Culture Research Unit</h2>
            <p>Jesuit cybernetics studies the meeting of Ignatian spiritual theology, systems theory and the philosophy of technology. Its guiding question is how feedback, information and complex adaptation might mirror and mediate a divine order, rather than an autonomous secular one. The unit draws on a long history of Jesuit polymathy, from the universal systems and combinatorial schemes of the early modern period to the evolutionary convergence and cosmic consciousness of the twentieth century, and reads digital culture, artificial intelligence and media ecology through that lens.</p>
            <p>The name answers the Cybernetic Culture Research Unit of the 1990s, which approached cybernetics as a secular and inhuman acceleration beyond the end of philosophy. The JCCRU proposes instead a Church spiritually engaged with computing, and reframes the reciprocating loops of cybernetics as centred on Christ, the divine pilot from whom the discipline takes its name.</p>
          </div>
          <aside class="aside">
            <div class="headword">PMR 2026<small>Patristics, Medieval and Renaissance Conference</small></div>
            <dl class="facts" style="margin-top:1rem">
              <dt>Where</dt><dd>Villanova University, online and in person</dd>
              <dt>When</dt><dd>9 to 11 October 2026; panel schedule to be announced</dd>
              <dt>Abstracts</dt><dd>The call for abstracts closed on 13 September 2026</dd>
              <dt>Enquiries</dt><dd>Dr Ryan Haecker, <a href="mailto:rhaecker@methexisinstitute.org">rhaecker@methexisinstitute.org</a></dd>
            </dl>
          </aside>
        </div>
        <h3 style="margin-top:3rem">The panel\u2019s themes</h3>
        <p style="margin-top:0.6rem">The panel sets the Jesuit lineage, from the <em>Spiritual Exercises</em> of Ignatius and the calculating wheels of Kircher to von Balthasar\u2019s theo-dramatics and Teilhard\u2019s hyper-personal apocalyptics, beside the post-Heideggerian cybernetics of Simondon, Stiegler, Land, Plant, Fisher and Negarestani, and asks whether the cybernetic crisis ends philosophy or opens a new religious turn.</p>
        <ul class="topics">
{chr(10).join(f'          <li><strong>{t}</strong>{d}</li>' for t, d in TOPICS)}
        </ul>
{pubs_block(JCCRU_INTRO, JCCRU_PUBS)}
      </div>
    </section>

    <section class="section" id="speculative-angelology" aria-labelledby="sa-h">
      <div class="wrap">
        <div class="two-col">
          <div class="prose">
            <p class="label">Unit III</p>
            <h2 id="sa-h" style="margin:0.8rem 0 1.4rem">Scholastic Theology: Speculative&nbsp;Angelology</h2>
            <p>Speculative angelology inquires into the nature, ordering and communicative role of incorporeal intelligences within the hierarchy of being. It draws on the Patristic, Neoplatonic and Scholastic traditions, from the celestial hierarchies of Dionysius to the scholastic determinations of immaterial substance, and treats angelic beings not as figures of speech but as principles of mediation, intellectual illumination and agency without matter.</p>
            <p>By asking how pure intellects stand to space, time, localised presence and revelation, the unit meets contemporary work in information theory, the philosophy of mind and speculative realism on its own ground, and offers a metaphysical framework for thinking about consciousness, order and communication beyond biological limits.</p>
          </div>
          <aside class="aside">
            <div class="headword">The nine orders</div>
            <p>The armillary on the Institute\u2019s home page follows the Dionysian scheme: three triads of three, turning about a still centre. Seraphim, cherubim and thrones; dominions, virtues and powers; principalities, archangels and angels.</p>
          </aside>
        </div>
{pubs_block(SA_INTRO, SA_PUBS)}
      </div>
    </section>

{SUPPORT_BAND}'''

NETWORK = f'''    <section class="page-head">
      <div class="wrap">
        <p class="label">Trinitarian Ontology Network</p>
        <h1>A network for the study of being as relation</h1>
        <p class="lede">The Trinitarian Ontology Network gathers scholars, in theology and in philosophy, who take the relational, personal and dynamic structure of the Trinity as the key to the nature of being, and who wish to pursue that question in company.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="net-h">
      <div class="wrap two-col">
        <div class="prose prose--drop">
          <p class="label">The question</p>
          <h2 id="net-h" style="margin:0.8rem 0 1.4rem">What the Network is for</h2>
          <p>Trinitarian ontology holds that ultimate reality is relational through and through: that unity and difference, identity and otherness, coexist without division or collapse, after the pattern of the divine persons, and that created things receive their being by participation in that life. The claim has consequences for metaphysics, for the theology of creation, and for the philosophy of logic and science, and no single discipline can follow them all.</p>
          <p>The Network exists so that they can be followed together. It brings the Institute\u2019s Trinitarian Ontology unit into conversation with scholars elsewhere, circulates work in progress, convenes reading and discussion, and prepares publications, of which the volume <em>New Trinitarian Ontologies</em>, edited by Ryan Haecker (Cascade), is the first.</p>
          <h2 style="margin:2.4rem 0 1.2rem">How it works</h2>
          <p>Members correspond, read one another\u2019s drafts, and meet, in Austin and online, around a text or a problem. The Network is open to scholars at any stage, including graduate students, and to serious readers outside the academy. There is no fee.</p>
        </div>
        <div>
          <aside class="aside">
            <div class="headword">Join the Network</div>
            <p>Write to the Institute with a few lines on your work and what draws you to the question, and we will be in touch.</p>
            <div class="actions" style="margin-top:1rem"><a class="button" href="mailto:{EMAIL}?subject=Trinitarian%20Ontology%20Network">Write to join</a></div>
          </aside>
          <aside class="aside" style="margin-top:1.5rem">
            <div class="headword">In print</div>
            <p><em>New Trinitarian Ontologies</em>, edited by Ryan Haecker (Cascade), gathers the Network\u2019s programme with contributions from the wider field.</p>
          </aside>
          <aside class="aside" style="margin-top:1.5rem">
            <div class="headword">The research unit</div>
            <p>The Network grows out of the Institute\u2019s first research unit. <a href="research.html#trinitarian-ontology">Read about the unit.</a></p>
          </aside>
        </div>
      </div>
    </section>

{SUPPORT_BAND}'''

THEATRE = f'''    <section class="page-head">
      <div class="wrap">
        <p class="label">Theatre Troupe</p>
        <h1>Philosophy and theology, staged</h1>
        <p class="lede">The Institute\u2019s theatre troupe brings the texts it studies to the stage: the dialogue, the mystery play and the liturgical drama, forms in which theology and philosophy were argued in public long before they were confined to the lecture room.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="th-h">
      <div class="wrap two-col">
        <div class="prose prose--drop">
          <p class="label">The idea</p>
          <h2 id="th-h" style="margin:0.8rem 0 1.4rem">Argument in performance</h2>
          <p>A dialogue of Plato is a play; a medieval mystery cycle is a theology of history performed in the street; the liturgy itself is drama. The troupe takes these forms seriously as ways of thinking, and stages them so that an audience can think along, whether or not it has read a word of the sources.</p>
          <p>Productions are small, rehearsed by members of the Institute\u2019s reading group and friends, and performed in Austin. Each is paired with a reading and a discussion, so that the play and the argument illuminate one another.</p>
          <h2 style="margin:2.4rem 0 1.2rem">Taking part</h2>
          <p>The troupe welcomes actors, readers, musicians and stagehands, experienced or not. Rehearsals are arranged around the season; write to the Institute to be told when the next one begins.</p>
        </div>
        <div>
          <aside class="aside">
            <div class="headword">The season</div>
            <p>The next production, its dates and its venue will be announced here and through the Institute\u2019s channels.</p>
          </aside>
          <aside class="aside" style="margin-top:1.5rem">
            <div class="headword">Join the troupe</div>
            <p>Actors, readers, musicians and hands are all needed.</p>
            <div class="actions" style="margin-top:1rem"><a class="button" href="mailto:{EMAIL}?subject=Theatre%20troupe">Write to take part</a></div>
          </aside>
        </div>
      </div>
    </section>

{SUPPORT_BAND}'''

READINGS = [
    ('22 November', 'Evagrius of Pontus', 'The Gnostic Trilogy'),
    ('29 November', 'Laura C. McCormack', 'Magic and Melancholia'),
    ('6 December', 'Vladimir Solovyov', 'The Meaning of Love'),
    ('13 December', 'Michel Foucault', 'The History of Sexuality'),
    ('20 December', 'Hans Urs von Balthasar', 'Love Alone Is Credible'),
]

EDUCATION = f'''    <section class="page-head">
      <div class="wrap">
        <p class="label">Outreach</p>
        <h1>Reading, tutorials and conversation</h1>
        <p class="lede">A weekly reading group, one-to-one tutorials with the Institute\u2019s scholars, public conversations with leading thinkers, and a termly seminar. Everything is hybrid: come in person to Austin or join from wherever you are.</p>
      </div>
    </section>

    <section class="section" id="forbidden-books" aria-labelledby="fb-h">
      <div class="wrap two-col">
        <div class="prose">
          <p class="label">Reading group</p>
          <h2 id="fb-h" style="margin:0.8rem 0 1.4rem">Forbidden Books</h2>
          <p>A student-led reading group for the advanced study of theology and philosophy. The group meets every Sunday from 1 pm to 3 pm Central time, in person in Austin and online, and takes one book, or a substantial part of one, each week. Newcomers are welcome at any point in the sequence.</p>
          <p>For the location and the link to join, write to <a href="mailto:{EMAIL}?subject=Forbidden%20Books">{EMAIL}</a>.</p>
          <h3 style="margin-top:2.4rem">Autumn 2026 readings</h3>
          <ul class="schedule" style="margin-top:1rem">
{chr(10).join(f'            <li><span class="date">{d}</span><span class="work">{w}<span>{a}</span></span><span class="time">1 pm to 3 pm</span></li>' for d, a, w in READINGS)}
          </ul>
          <p class="muted" style="margin-top:1rem;font-size:1rem">The next sequence will be posted here as it is settled.</p>
        </div>
        <aside class="aside">
          <div class="headword">Sundays<small>1 pm to 3 pm Central</small></div>
          <p>Hybrid, weekly, free. The books are chosen by the students; the discussion is led by them too.</p>
          <div class="actions" style="margin-top:1rem"><a class="button" href="mailto:{EMAIL}?subject=Forbidden%20Books">Ask to join</a></div>
        </aside>
      </div>
    </section>

    <section class="section section--tint" id="conversations" aria-labelledby="conv-h">
      <div class="wrap two-col">
        <div class="prose">
          <p class="label">Public conversations · held 11 July 2026</p>
          <h2 id="conv-h" style="margin:0.8rem 0 1.4rem">David Bentley Hart on <em>All Things Are Full of Gods</em></h2>
          <p>A discussion of Hart\u2019s dialogue on mind, life and the nature of things with its author, held at 1 pm Central on Saturday 11 July 2026 at the Seminary of the Southwest in Austin, with participants joining online as well as in the room.</p>
          <p>A recording will be made available through the Institute\u2019s YouTube channel. Further conversations in the series will be announced here.</p>
        </div>
        <aside class="aside">
          <div class="headword">Watch</div>
          <p>Recordings of the Institute\u2019s public events are published on <a href="https://www.youtube.com/@MethexisInstitute" rel="noopener">its YouTube channel</a>.</p>
        </aside>
      </div>
    </section>

    <section class="section" id="seminars" aria-labelledby="sem-h">
      <div class="wrap">
        <div class="section__head">
          <p class="label">Seminars</p>
          <h2 id="sem-h" style="margin-top:0.8rem">The Institute\u2019s seminars</h2>
          <p class="lede" style="margin-top:1rem">Since August 2025 the Institute has convened a seminar each term, in Austin or at a conference, on a book or a problem within the <a href="research.html">research units\u2019</a> programme.</p>
        </div>
        <ul class="seminars">
{seminar_cards()}
        </ul>
      </div>
    </section>

    <section class="section section--tint" id="tutorials" aria-labelledby="fees-h">
      <div class="wrap">
        <div class="section__head">
          <p class="label">Tutorials</p>
          <h2 id="fees-h">One-to-one teaching, three ways to begin</h2>
          <p class="lede">Tutorials in theology and philosophy with the Institute\u2019s scholars, in the tutorial manner: a text, a question, an hour\u2019s conversation. Sessions are held online or in Austin.</p>
        </div>
        <div class="fees">
          <article class="fee">
            <div class="price">Free<small>15 minutes</small></div>
            <h3>A first conversation</h3>
            <p>Meet a tutor for a free fifteen-minute consultation to talk over what you would like to read, what you already know, and how the tutorials work.</p>
            <a class="button button--ghost" href="mailto:{EMAIL}?subject=Tutoring%3A%20free%20consultation">Arrange a consultation</a>
          </article>
          <article class="fee">
            <div class="price">$50<small>one hour</small></div>
            <h3>A single tutorial</h3>
            <p>Reserve an hour-long tutorial in theology or philosophy on a text or question of your choosing, with reading suggested in advance.</p>
            <a class="button" href="mailto:{EMAIL}?subject=Tutoring%3A%20one-hour%20tutorial">Reserve a tutorial</a>
          </article>
          <article class="fee">
            <div class="price">$200<small>six weeks</small></div>
            <h3>A six-week course</h3>
            <p>Six weekly tutorials on a course of reading agreed at the outset, for those who want to work through a text or a problem properly.</p>
            <a class="button" href="mailto:{EMAIL}?subject=Tutoring%3A%20six-week%20course">Reserve a course</a>
          </article>
        </div>
        <p class="muted" style="margin-top:2rem;font-size:1rem">Fees are in US dollars. Payment details are sent by reply once a time has been agreed.</p>
      </div>
    </section>

{SUPPORT_BAND}'''

DONATE = f'''    <section class="page-head">
      <div class="wrap">
        <p class="label">Donate</p>
        <h1>Help the Institute meet its purpose</h1>
        <p class="lede">The Methexis Institute is a 501(c)(3) non-profit charity funded by gifts. Your support pays for research that would otherwise go unfunded, and for the events at which it is shared.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="give-h">
      <div class="wrap two-col">
        <div class="prose">
          <p class="label">Ways to give</p>
          <h2 id="give-h" style="margin:0.8rem 0 1.4rem">Unrestricted or restricted</h2>
          <p><strong>Unrestricted gifts</strong> support the general purposes of the Institute: its events, its publications, and the costs of a small organisation that runs on very little. They are the most useful kind, because they can be put where they are needed.</p>
          <p><strong>Restricted gifts</strong> are made on behalf of a named fellow, unit or project, and are held for that purpose alone. If you wish to support a particular line of research, say so and the Institute will report to you as the work proceeds.</p>
          <p>Gifts are deductible to the extent the law allows, and every gift is acknowledged in writing. To give, or to discuss a larger gift or a bequest, write to <a href="mailto:{EMAIL}?subject=Supporting%20the%20Methexis%20Institute">{EMAIL}</a>.</p>
          <div class="actions">
            <a class="button" href="mailto:{EMAIL}?subject=Supporting%20the%20Methexis%20Institute">Give by email</a>
          </div>
        </div>
        <div>
          <aside class="aside">
            <div class="headword">Other ways to help</div>
            <p>Come to a reading group. Share an event. Introduce the Institute to a scholar whose work deserves support. Subscribe to the <a href="https://www.youtube.com/@MethexisInstitute" rel="noopener">YouTube channel</a> and follow <a href="https://www.x.com/MethexisATX" rel="noopener">@MethexisATX</a>.</p>
          </aside>
          <aside class="aside" style="margin-top:1.5rem">
            <div class="headword">Where the money goes</div>
            <p>Research fellowships and project support; the reading group and public conversations; conference panels such as the JCCRU\u2019s at PMR 2026; and the publication and promotion of fellows\u2019 work.</p>
          </aside>
        </div>
      </div>
    </section>

    <section class="section section--tint" aria-labelledby="contact-h" id="contact">
      <div class="wrap two-col">
        <div>
          <p class="label">Contact</p>
          <h2 id="contact-h" style="margin:0.8rem 0 1rem">Write to the Institute</h2>
          <p class="lede">For the reading group, tutorials, fellowships, gifts or anything else, one address will do.</p>
          <p style="margin-top:1rem"><a href="mailto:{EMAIL}">{EMAIL}</a><br>Austin, Texas</p>
        </div>
        <aside class="aside">
          <div class="headword">Follow</div>
          <ul style="margin:0.8rem 0 0;padding-left:1.1em">
            <li><a href="https://www.youtube.com/@MethexisInstitute" rel="noopener">YouTube: Methexis Institute</a></li>
            <li><a href="https://www.x.com/MethexisATX" rel="noopener">X: @MethexisATX</a></li>
            <li><a href="https://www.instagram.com/methexisatx/" rel="noopener">Instagram: methexisatx</a></li>
            <li><a href="https://www.facebook.com/MethexisATX/" rel="noopener">Facebook: MethexisATX</a></li>
          </ul>
        </aside>
      </div>
    </section>'''

NOT_FOUND = '''    <section class="page-head">
      <div class="wrap">
        <p class="label">Page not found</p>
        <h1>Nothing participates in this address</h1>
        <p class="lede">The page you asked for does not exist, or has moved. The links above will take you to everything that does.</p>
        <div class="actions"><a class="button" href="index.html">Return to the front page</a></div>
      </div>
    </section>'''

PAGES = [
    ('index.html', 'Methexis Institute: advanced study of theology and philosophy',
     'An Austin-based research institute for the advanced study of theology and philosophy, studied together rather than apart. Research units, a network, a theatre troupe, a reading group and tutorials.', HOME, None, True),
    ('about.html', 'About the Methexis Institute',
     'The purpose, initiative and aim of the Methexis Institute, with its directors and board of advisors.', ABOUT, 'about.html', False),
    ('research.html', 'Research units: Methexis Institute',
     'Trinitarian Ontology, the Jesuit Cybernetic Culture Research Unit and Speculative Angelology, with each unit\u2019s books, articles and papers and the JCCRU panel at PMR 2026.', RESEARCH, 'research.html', False),
    ('network.html', 'Trinitarian Ontology Network: Methexis Institute',
     'A network of scholars in theology and philosophy pursuing Trinitarian ontology together, convened by the Methexis Institute.', NETWORK, 'network.html', False),
    ('theatre.html', 'Theatre Troupe: Methexis Institute',
     'The Methexis Institute\u2019s theatre troupe, staging the dialogue, the mystery play and the liturgical drama.', THEATRE, 'theatre.html', False),
    ('outreach.html', 'Outreach: Methexis Institute',
     'The Forbidden Books reading group, one-to-one tutorials, public conversations and seminars of the Methexis Institute.', EDUCATION, 'outreach.html', False),
    ('donate.html', 'Donate: Methexis Institute',
     'How to support the Methexis Institute, a 501(c)(3) non-profit charity, and how to get in touch.', DONATE, 'donate.html', False),
    ('404.html', 'Page not found: Methexis Institute', 'This page does not exist.', NOT_FOUND, None, False),
]

if __name__ == '__main__':
    for path, title, desc, body, current, home in PAGES:
        html = shell(path=path, title=title, description=desc, body=body, current=current, home=home)
        if path == '404.html':
            html = html.replace('<meta name="theme-color"', '<base href="' + BASE + '">\n  <meta name="robots" content="noindex">\n  <meta name="theme-color"')
        elif PREVIEW:
            html = html.replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n  <meta name="theme-color"')
        with open(os.path.join(ROOT, path), 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote', path, len(html), 'bytes')
