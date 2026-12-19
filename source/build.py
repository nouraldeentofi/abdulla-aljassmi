#!/usr/bin/env python3
"""Abdulla AlJassmi — personal site. English default (/), Arabic at /ar/.
Edit the text in CONTENT below (each item: (English, Arabic)), then run: python3 build.py"""
import os, sys, shutil, json
sys.path.insert(0, '/home/claude/sites/lib')
from common import *

SLUG = 'abdulla-aljassmi'
BASE = 'https://nouraldeentofi.github.io/abdulla-aljassmi/'
OUT = f'/home/claude/repos/{SLUG}'
SRC = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = 'https://www.linkedin.com/in/ajassmi/'
LANG = 'en'

# Arabic page = Arabic only: names that are Latin on the English page get their Arabic form here.
AR_NAMES = [
    ('نطاق \u200e.qa', 'نطاق قطر الوطني على الإنترنت'),
    ('مجموعة IEEE قطر للبلوك تشين', 'مجموعة البلوك تشين بفرع قطر لمعهد مهندسي الكهرباء والإلكترونيات'),
    ('في IEEE', 'لدى معهد مهندسي الكهرباء والإلكترونيات'), ('IEEE', 'معهد مهندسي الكهرباء والإلكترونيات'),
    ('مجلس IPv6 قطر', 'مجلس الإصدار السادس من بروتوكول الإنترنت في قطر'), ('مجلس IPv6', 'مجلس الإصدار السادس من بروتوكول الإنترنت'),
    ('وIPv6', 'والإصدار السادس من بروتوكول الإنترنت'), ('IPv6', 'الإصدار السادس من بروتوكول الإنترنت'),
    ('Beyond Intelligence', '«ما بعد الذكاء»'), ('Ooredoo', 'أوريدو'), ('Eight Dimension', 'إيت دايمنشن'),
    ('ISOC قطر', 'جمعية الإنترنت فرع قطر'), ('ICANN', 'آيكان'), ('KAIST', 'كايست'), (' (CAIO)', ''),
    ('World of AI University', 'جامعة عالم الذكاء الاصطناعي'), ('(Apolitical، 2025)', '(منصة أبوليتيكال، 2025)'),
    ('CIPP', 'شهادة سي آي بي بي'),
]

def T(en, ar):
    if LANG == 'en':
        return en
    for a, c in AR_NAMES:
        ar = ar.replace(a, c)
    return ar

def run(lang):
    global LANG
    LANG = lang
    return page()

# ---------- content helpers ----------
def chapters():
    return [
        ('prologue', '01', T('Prologue', 'تمهيد')),
        ('work', '02', T('What I do', 'ما أقدّمه')),
        ('cases', '03', T('Selected work', 'أعمال مختارة')),
        ('career', '04', T('The line', 'المسيرة')),
        ('ideas', '05', T('How I think', 'كيف أفكّر')),
        ('circles', '06', T('Circles', 'المجتمعات')),
        ('learning', '07', T('Learning', 'التعلّم')),
        ('epilogue', '08', T('Contact', 'تواصل')),
    ]

STATIONS = [
    # year, (role en, role ar), (org en, org ar), (years en/ar), (points en, points ar)
    ('1993', ('National Switching Technician → Engineer', 'فنّي ثم مهندس تحويل وطني'), ('Ooredoo Qatar', 'Ooredoo قطر'), ('1993 – 2001', '1993 – 2001'),
     (['Started on Qatar’s national switching network in 1993.', 'Engineer from 1995, then National Switching Manager Coordinator in 2000.'],
      ['بدأت على شبكة التحويل الوطنية في قطر عام 1993.', 'مهندسًا من 1995، ثم منسّقًا لمدير التحويل الوطني عام 2000.'])),
    ('2001', ('Head of Marketing & Sales, Key Customers', 'رئيس التسويق والمبيعات لكبار العملاء'), ('Ooredoo Qatar', 'Ooredoo قطر'), ('2001 – 2002', '2001 – 2002'),
     (['Rebuilt the marketing and sales teams with clear processes and KPIs per service.', 'Brought customer complaints down to zero.'],
      ['أعدت بناء فريقي التسويق والمبيعات بإجراءات ومؤشرات أداء واضحة لكل خدمة.', 'وصلت شكاوى العملاء إلى صفر.'])),
    ('2002', ('Head of Telecom Economics & Tariff Settlement', 'رئيس اقتصاديات الاتصالات وتسوية التعرفة'), ('Ooredoo Qatar', 'Ooredoo قطر'), ('2002 – 2006', '2002 – 2006'),
     (['Annual gross margin on international routes grew from 50% to 80%.', 'New tariff cost models grew revenue by 30%; forecasts ran at 98% accuracy.'],
      ['ارتفع الهامش الإجمالي السنوي للمسارات الدولية من 50% إلى 80%.', 'نماذج تكلفة جديدة للتعرفة رفعت الإيرادات 30%، ودقة التوقعات 98%.'])),
    ('2008', ('Assistant COO, special project', 'مساعد الرئيس التنفيذي للعمليات، مشروع خاص'), ('Ooredoo Qatar', 'Ooredoo قطر'), ('2008', '2008'),
     (['Built the business performance dashboard executives used to follow the business every day.', 'Designed “what-if” models for planning in a fast-changing market.'],
      ['بنيت لوحة أداء الأعمال التي تتابع بها الإدارة التنفيذية العمل يومًا بيوم.', 'صممت نماذج «ماذا لو» للتخطيط في سوق سريع التغيّر.'])),
    ('2009', ('Senior Procurement & Contract Manager', 'مدير أول للمشتريات والعقود'), ('Ooredoo Group', 'مجموعة Ooredoo'), ('2009 – 2015', '2009 – 2015'),
     (['Set up group procurement as a standalone department with its own policy and strategy.', 'US$5.5 million (QR 20 million) in savings year on year, and a Qatarisation career plan.'],
      ['أسست المشتريات على مستوى المجموعة كإدارة مستقلة بسياستها واستراتيجيتها.', 'وفورات 5.5 مليون دولار (20 مليون ريال) سنويًا، وخطة مسارات مهنية للتقطير.'])),
    ('2017', ('Technical Affairs Department Director', 'مدير إدارة الشؤون الفنية'), ('Communications Regulatory Authority', 'هيئة تنظيم الاتصالات'), ('2017 – 2021', '2017 – 2021'),
     (['Led the .qa domain, numbering & interconnection, telecom infrastructure and next-generation technology.', 'Established the Qatar Internet Exchange and saved over QR 800K.'],
      ['قدت نطاق ‎.qa والترقيم والربط البيني والبنية التحتية وتقنيات الجيل القادم.', 'أسست نقطة تبادل الإنترنت القطرية، ووفّرت أكثر من 800 ألف ريال.'])),
    ('2021', ('President & Founder · Chairman', 'مؤسس ورئيس · رئيس مجالس'), ('Eight Dimension · ISOC Qatar · IEEE', 'Eight Dimension · ISOC قطر · IEEE'), ('2021 – 2023', '2021 – 2023'),
     (['Founded Eight Dimension, a Qatari consultancy with experts in 126 countries.', 'Chaired the Internet Society’s Qatar chapter and the IEEE Qatar Blockchain Group.'],
      ['أسست Eight Dimension، شركة استشارات قطرية مع خبراء في 126 دولة.', 'ترأست فرع قطر لجمعية الإنترنت، ومجموعة IEEE قطر للبلوك تشين.'])),
    ('2024', ('Senior Technology Advisor, President’s Office', 'مستشار تقني أول، مكتب الرئيس'), ('Communications Regulatory Authority', 'هيئة تنظيم الاتصالات'), ('2024 – today', '2024 – الآن'),
     (['Advising on digital infrastructure, emerging technology and policy frameworks.', 'Honorary Chairman of the IPv6 Council since December 2024.'],
      ['أقدّم المشورة في البنية الرقمية والتقنيات الناشئة والأطر التنظيمية.', 'رئيس فخري لمجلس IPv6 منذ ديسمبر 2024.'])),
]

CAPS = [
    (('Digital infrastructure & Internet policy', 'البنية الرقمية وسياسات الإنترنت'),
     ('Internet exchange points, IPv6 adoption, domain and numbering policy, interconnection, and technical standards for infrastructure, mobile sites and data centres.',
      'نقاط تبادل الإنترنت، والانتقال إلى IPv6، وسياسات النطاقات والترقيم والربط البيني، والمعايير الفنية للبنية التحتية ومواقع الاتصالات المتنقلة ومراكز البيانات.'),
     ('Set up the Qatar Internet Exchange and the IPv6 taskforce at CRA.', 'أسست نقطة تبادل الإنترنت القطرية وفريق عمل IPv6 في الهيئة.')),
    (('AI strategy & readiness', 'استراتيجية الذكاء الاصطناعي والجاهزية له'),
     ('Where AI fits in an organization, what it changes for people and policy, and how ready the institution really is.',
      'أين يناسب الذكاء الاصطناعي المؤسسة، وماذا يغيّر في الناس والسياسات، وما مدى جاهزيتها له فعلًا.'),
     ('An AI readiness guide for the government and private sectors, the Chief AI Officer program, and my book Beyond Intelligence.',
      'دليل للجاهزية للذكاء الاصطناعي للقطاعين الحكومي والخاص، وبرنامج كبير مسؤولي الذكاء الاصطناعي، وكتابي Beyond Intelligence.')),
    (('Telecom economics & procurement', 'اقتصاديات الاتصالات والمشتريات'),
     ('Tariffs and international settlement, cost and forecasting models, sourcing strategy, target pricing and reverse auctions.',
      'التعرفة والتسويات الدولية، ونماذج التكلفة والتوقعات، واستراتيجيات التوريد، والتسعير المستهدف والمزادات العكسية.'),
     ('Gross margin on international routes from 50% to 80%, and US$5.5 million saved year on year.',
      'الهامش الإجمالي للمسارات الدولية من 50% إلى 80%، ووفورات 5.5 مليون دولار سنويًا.')),
    (('Leadership & operating models', 'القيادة ونماذج التشغيل'),
     ('Organizations that grow without drowning in coordination, and leaders who prepare the next line before they move up.',
      'مؤسسات تكبر دون أن تغرق في التنسيق، وقادة يجهّزون الصف الثاني قبل أن يترقّوا.'),
     ('Rebuilt Ooredoo’s key-customer teams around clear processes and KPIs, and brought complaints down to zero.',
      'أعدت بناء فرق كبار العملاء في Ooredoo حول إجراءات ومؤشرات أداء واضحة، ووصلت بالشكاوى إلى صفر.')),
]

CASES = [
    (('QR 800K+', '+800 ألف ريال'), ('saved', 'وفورات'), ('2017 – 2021', '2017 – 2021'),
     ('Technical Affairs at the Communications Regulatory Authority', 'الشؤون الفنية في هيئة تنظيم الاتصالات'),
     ('Lead four sections at once: the .qa domain, numbering & interconnection, telecom infrastructure and next-generation technology.',
      'قيادة أربعة أقسام معًا: نطاق ‎.qa، والترقيم والربط البيني، والبنية التحتية للاتصالات، وتقنيات الجيل القادم.'),
     ('Established the Qatar Internet Exchange and the IPv6 taskforce, and set technical standards for infrastructure, mobile sites and data centres.',
      'أسست نقطة تبادل الإنترنت القطرية وفريق عمل IPv6، ووضعت معايير فنية للبنية التحتية ومواقع الاتصالات المتنقلة ومراكز البيانات.'),
     ('Over QR 800K saved, and Qatar represented at ICANN, the ITU and the Internet Governance Forum.',
      'وفورات تجاوزت 800 ألف ريال، وتمثيل قطر في ICANN والاتحاد الدولي للاتصالات ومنتدى حوكمة الإنترنت.')),
    (('80%', '80%'), ('gross margin, up from 50%', 'هامش إجمالي بعد أن كان 50%'), ('2002 – 2006', '2002 – 2006'),
     ('International economics at Ooredoo Qatar', 'الاقتصاديات الدولية في Ooredoo قطر'),
     ('International routes were earning a 50% gross margin.', 'كانت المسارات الدولية تحقق هامشًا إجماليًا قدره 50%.'),
     ('Built new tariff cost models and forecasting, and represented the company at TAS, the ITU and the Arab League.',
      'بنيت نماذج تكلفة جديدة للتعرفة ونظامًا للتوقعات، ومثّلت الشركة في الاتحاد الدولي للاتصالات وجامعة الدول العربية.'),
     ('Margin reached 80%, revenue grew 30%, and forecasts ran at 98% accuracy.',
      'وصل الهامش إلى 80%، ونمت الإيرادات 30%، وبلغت دقة التوقعات 98%.')),
    (('US$5.5M', '5.5 مليون دولار'), ('saved year on year', 'وفورات سنوية'), ('2009 – 2015', '2009 – 2015'),
     ('Group procurement at Ooredoo', 'المشتريات على مستوى مجموعة Ooredoo'),
     ('Give the group a procurement department of its own.', 'إنشاء إدارة مشتريات مستقلة على مستوى المجموعة.'),
     ('Set it up with its own policy and strategy, introduced target pricing and reverse auctions, and wrote a Qatarisation career plan for the team.',
      'أسستها بسياستها واستراتيجيتها، وأدخلت التسعير المستهدف والمزادات العكسية، ووضعت خطة مسارات مهنية للتقطير.'),
     ('US$5.5 million (QR 20 million) saved year on year.', 'وفورات 5.5 مليون دولار (20 مليون ريال) كل عام.')),
]

BUILT = [
    (('IPv6 Council Qatar', 'مجلس IPv6 قطر'), ('Founded in 2018; I became its president, and today its honorary chairman.', 'تأسس عام 2018، وترأسته ثم أصبحت رئيسه الفخري.')),
    (('Smart City Framework', 'إطار المدن الذكية'), ('Developed at CRA for Qatar.', 'طُوّر في الهيئة لدولة قطر.')),
    (('Disaster Recovery Framework', 'إطار التعافي من الكوارث'), ('Established for the sector at CRA.', 'أُسس للقطاع في الهيئة.')),
    (('Research partnerships', 'شراكات بحثية'), ('MoUs with College of the North Atlantic, Qatar University and Carnegie Mellon University.', 'مذكرات تفاهم مع كلية شمال الأطلنطي وجامعة قطر وجامعة كارنيغي ميلون.')),
    (('Business performance dashboard', 'لوحة أداء الأعمال'), ('Built in 2008 for Ooredoo Qatar’s executives to follow the business every day.', 'بنيتها عام 2008 لتتابع بها إدارة Ooredoo قطر العمل يومًا بيوم.')),
    (('AI readiness guide', 'دليل الجاهزية للذكاء الاصطناعي'), ('Published through Eight Dimension for the government and private sectors.', 'صدر عن Eight Dimension للقطاعين الحكومي والخاص.')),
]

THEMES = [
    (('Simplify before you scale.', 'بسّط قبل أن تكبر.'),
     ('Every new person adds channels faster than output. Measure the steps a team removed, not only the ones it added: cutting a procedure from ten days to one is a launch too.',
      'كل شخص جديد يضيف قنوات تواصل أسرع مما يضيف إنتاجًا. قِس ما أزاله الفريق من خطوات، لا ما أضافه فقط؛ فاختصار إجراء من عشرة أيام إلى يوم واحد إنجاز أيضًا.')),
    (('Build it here.', 'ابنِه هنا.'),
     ('“Developed in Qatar” and “Tested in Qatar” should be labels the world subscribes to. Digital sovereignty starts with what we can build ourselves.',
      '«طُوّر في قطر» و«اختُبر في قطر» يجب أن تكونا علامتين يشترك فيهما العالم، فالسيادة الرقمية تبدأ بما نستطيع بناءه بأنفسنا.')),
    (('Awareness, not fear.', 'وعي لا خوف.'),
     ('Security improves when people understand the risk, from attacks at AI speed to post-quantum readiness, not when they are scared of it.',
      'يتحسن الأمن حين يفهم الناس الخطر، من هجمات بسرعة الذكاء الاصطناعي إلى الاستعداد لما بعد الحوسبة الكمية، لا حين يخافون منه.')),
    (('Leaders who make leaders.', 'قادة يصنعون قادة.'),
     ('Preparing the next line should count in every promotion. At CRA, a young Qatari I worked with was ready to lead within two years.',
      'إعداد الصف الثاني يجب أن يُحسب في كل ترقية. وفي الهيئة، صار شاب قطري عملت معه جاهزًا للقيادة خلال عامين.')),
]


def skyline():
    import random
    rnd = random.Random(1993)
    x = 0; parts = []; wins = []
    while x < 1440:
        w = rnd.choice([26, 34, 42, 50, 58]); h = rnd.choice([40, 60, 80, 110, 140, 170, 210]) if 300 < x < 1150 else rnd.choice([30, 45, 60, 80])
        gap = rnd.choice([4, 8, 14])
        top = 240 - h
        kind = rnd.random()
        if kind < .18:
            parts.append(f'<path d="M{x} 240V{top+18}Q{x+w/2} {top-22} {x+w} {top+18}V240Z"/>')
        elif kind < .3:
            parts.append(f'<path d="M{x} 240V{top+10}L{x+w/2} {top-16}L{x+w} {top+10}V240Z"/>')
        else:
            parts.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}"/>')
        for wy in range(int(top) + 12, 232, 11):
            for wx in range(x + 5, x + w - 4, 8):
                if rnd.random() < .16:
                    wins.append(f'<rect x="{wx}" y="{wy}" width="3" height="4" style="--t:{rnd.random()*6:.2f}s"/>')
        x += w + gap
    return '<svg class="skyline" viewBox="0 0 1440 240" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="sk-b">' + ''.join(parts) + '</g><g class="sk-w">' + ''.join(wins) + '</g></svg>'

def lang_href():
    return 'ar/' if LANG == 'en' else '../'

def P():  # path prefix to root
    return '' if LANG == 'en' else '../'

def page():
    pre = P()
    dirn = 'ltr' if LANG == 'en' else 'rtl'
    name = T('Abdulla AlJassmi', 'عبدالله الجاسمي')
    title = T('Abdulla AlJassmi · Senior Technology Advisor, Qatar · Author of Beyond Intelligence',
              'عبدالله الجاسمي · مستشار تقني أول في قطر · مؤلف كتاب Beyond Intelligence')
    desc = T('Abdulla AlJassmi has worked in Qatar’s telecom and technology sector since 1993: switching engineer at Ooredoo, Technical Affairs Director at the Communications Regulatory Authority, founder of the Qatar Internet Exchange, chair of ISOC Qatar and the IPv6 Council, and author of Beyond Intelligence.',
             'عبدالله الجاسمي يعمل في قطاع الاتصالات والتقنية في قطر منذ 1993: مهندس تحويل في Ooredoo، ومدير الشؤون الفنية في هيئة تنظيم الاتصالات، ومؤسس نقطة تبادل الإنترنت القطرية، ورئيس جمعية الإنترنت فرع قطر ومجلس IPv6، ومؤلف كتاب Beyond Intelligence.')
    url = BASE + ('' if LANG == 'en' else 'ar/')
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'Person', '@id': BASE + '#person', 'name': 'Abdulla AlJassmi',
             'alternateName': ['Abdulla Al Jassmi', 'Abdulla Aljassmi', 'Abdulla Al-Jassmi', 'Abdulla Ahmed Jassmi', 'Abdulla Ahmed AlJassmi', 'Abdullah AlJassmi', 'Abdulla Aljasmi', 'عبدالله الجاسمي', 'عبد الله الجاسمي', 'عبدالله أحمد الجاسمي', 'عبدالله جاسمي'],
             'jobTitle': 'Senior Technology Advisor, President’s Office, Communications Regulatory Authority',
             'description': desc,
             'image': BASE + 'assets/abdulla-900.webp', 'url': BASE,
             'worksFor': {'@type': 'GovernmentOrganization', 'name': 'Communications Regulatory Authority (CRA), Qatar'},
             'address': {'@type': 'PostalAddress', 'addressLocality': 'Doha', 'addressCountry': 'QA'},
             'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'University of Essex'}, {'@type': 'CollegeOrUniversity', 'name': 'KAIST, South Korea'}, {'@type': 'EducationalOrganization', 'name': 'Farnborough College of Technology'}],
             'hasOccupation': [{'@type': 'Occupation', 'name': n} for n in ['Technology Advisor', 'Telecommunications Regulator', 'Chief AI Officer', 'Digital Strategy Advisor', 'مستشار تقني', 'خبير تنظيم الاتصالات', 'مستشار التحول الرقمي']],
             'knowsAbout': ['Artificial Intelligence', 'AI strategy', 'Telecommunications regulation', 'Internet governance', 'IPv6', 'Internet exchange points', 'Spectrum management', 'Blockchain', 'Smart cities', 'Digital transformation', 'Digital sovereignty', 'Procurement', 'Organizational design', 'الذكاء الاصطناعي', 'حوكمة الإنترنت', 'تنظيم الاتصالات'],
             'memberOf': [{'@type': 'Organization', 'name': 'Internet Society Qatar Chapter'}, {'@type': 'Organization', 'name': 'IPv6 Council Qatar'}, {'@type': 'Organization', 'name': 'IEEE Qatar Blockchain Group'}],
             'knowsLanguage': ['ar', 'en'], 'sameAs': [LINKEDIN]},
            {'@type': 'WebSite', 'url': BASE, 'name': 'Abdulla AlJassmi', 'inLanguage': ['en', 'ar']},
            {'@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq()]},
        ]}

    nav = ''.join(f'<a href="#{i}" data-ch="{n}">{esc(t)}</a>' for i, n, t in chapters())
    toc = ''.join(f'<li style="--i:{k}"><a href="#{i}"><span class="n">{n}</span><span>{esc(t)}</span></a></li>' for k, (i, n, t) in enumerate(chapters()))

    stations_btn = ''.join(
        f'<button type="button" role="tab" class="st" id="st{k}" aria-controls="sp{k}" aria-selected="{"true" if k==len(STATIONS)-1 else "false"}" tabindex="{0 if k==len(STATIONS)-1 else -1}" data-k="{k}"><span dir="ltr">{y}</span></button>'
        for k, (y, *_r) in enumerate(STATIONS))
    stations_panel = ''.join(
        f'''<article class="sp{' on' if k==len(STATIONS)-1 else ''}" id="sp{k}" role="tabpanel" aria-labelledby="st{k}" {'' if k==len(STATIONS)-1 else 'aria-hidden="true"'}>
          <p class="sp-years">{T(*yy)}</p>
          <h3>{esc(T(*role))}</h3>
          <p class="sp-org">{esc(T(*org))}</p>
          <ul>{''.join(f'<li>{esc(x)}</li>' for x in [T(e, r) for e, r in zip(pts[0], pts[1])])}</ul>
        </article>''' for k, (y, role, org, yy, pts) in enumerate(STATIONS))
    ticks = ''.join(f'<i style="--x:{(int(y)-1993)/(2026-1993):.4f}" data-k="{k}"></i>' for k, (y, *_r) in enumerate(STATIONS))

    built = ''.join(f'<li data-reveal style="--d:{k*60}ms"><span class="bn" dir="ltr">{k+1:02d}</span><div><h3>{esc(T(*h))}</h3><p>{esc(T(*p))}</p></div></li>' for k, (h, p) in enumerate(BUILT))
    themes = ''.join(f'<li class="pr" data-reveal style="--d:{k*80}ms"><strong>{esc(T(*h))}</strong><p>{esc(T(*p))}</p></li>' for k, (h, p) in enumerate(THEMES))
    caps = ''.join(f'<li class="cap" data-reveal style="--d:{k*80}ms"><span class="sig s{k+1}" aria-hidden="true"><i></i><i></i><i></i><i></i></span><h3>{esc(T(*h))}</h3><p>{esc(T(*p))}</p><p class="proof">{icon("check","ico",18)}<span>{esc(T(*pr))}</span></p></li>' for k, (h, p, pr) in enumerate(CAPS))
    cases = ''.join(f'''<article class="case" data-reveal>
      <div class="case-fig"><p class="big">{esc(T(*fig))}</p><p class="fig-l">{esc(T(*fl))}</p><p class="yrs">{T(*yy)}</p></div>
      <div class="case-body"><h3>{esc(T(*h))}</h3><dl>
        <div><dt>{T('The brief', 'المهمة')}</dt><dd>{esc(T(*br))}</dd></div>
        <div><dt>{T('What I did', 'ما فعلته')}</dt><dd>{esc(T(*did))}</dd></div>
        <div><dt>{T('What changed', 'ما تغيّر')}</dt><dd>{esc(T(*res))}</dd></div></dl></div>
    </article>''' for fig, fl, yy, h, br, did, res in CASES)
    faqs = ''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq())

    wave = '<svg class="wave" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true"><path class="w0" d="M0 60H1200V120H0Z"/><path class="w2" d="M0 60H1200"/><path class="w1" d="M0 60H1200"/></svg>'
    rule = lambda: '<svg class="rule" viewBox="0 0 240 24" aria-hidden="true"><path d="M0 12h40v-8h20v16h20v-16h20v8h40c10 0 15-9 25-9s15 18 25 18 15-9 25-9h25"/></svg>'

    def chap(cid, num, ttl, inner, extra=''):
        return f'''<section class="chapter {extra}" id="{cid}" data-chapter="{num}" data-title="{esc(ttl)}">
  <div class="ch-side"><div class="ch-sticky" data-reveal><span class="ch-num" dir="ltr">{num}</span><h2 class="ch-title">{esc(ttl)}</h2>{rule()}</div></div>
  <div class="ch-body">{inner}</div>
</section>'''

    ch = {c[0]: c for c in chapters()}

    prologue = chap('prologue', '01', ch['prologue'][2], f'''
  <p class="lead dropcap" data-reveal>{T(
      'My career began in <span class="yr" dir="ltr">1993</span> on Qatar’s national switching network. <span class="num" data-count="33">33</span> years later, I advise the President’s Office of the Communications Regulatory Authority on digital infrastructure, emerging technology and the policies around them.',
      'بدأت مسيرتي عام <span class="yr">1993</span> على شبكة التحويل الوطنية في قطر. وبعد <span class="num" data-count="33">33</span> عامًا، أقدّم المشورة لمكتب رئيس هيئة تنظيم الاتصالات في البنية الرقمية والتقنيات الناشئة والسياسات التي تنظّمها.')}</p>
  <p data-reveal>{T(
      'In between, I rebuilt Ooredoo’s international economics, set up its group procurement department, led the Technical Affairs department at CRA, and founded Eight Dimension, a Qatari consultancy with a network of experts in <span class="num" data-count="126">126</span> countries.',
      'وبين البداية واليوم، أعدت بناء اقتصاديات الاتصالات الدولية في Ooredoo، وأسست إدارة المشتريات على مستوى المجموعة، وقدت إدارة الشؤون الفنية في الهيئة، وأسست Eight Dimension، شركة استشارات قطرية مع شبكة خبراء في <span class="num" data-count="126">126</span> دولة.')}</p>
  <blockquote class="pull" data-reveal><p>{T('“The real achievement of leadership is not building a bigger organization.”', '«الإنجاز الحقيقي للقيادة ليس بناء مؤسسة أكبر».')}</p><cite>{T('From my post on the Organizational Growth Paradox', 'من منشوري عن «مفارقة النمو المؤسسي»')}</cite></blockquote>
''')

    career = chap('career', '04', ch['career'][2], f'''
  <p class="intro" data-reveal>{T('Eight stations on one frequency. Pick a year on the dial.', 'ثماني محطات على تردد واحد. اختر سنة على المؤشر.')}</p>
  <div class="tuner" data-reveal data-live>
    <div class="radio-top" aria-hidden="true"><span class="grille"></span><span class="knob"><i></i></span></div><div class="dial" aria-hidden="true"><span class="dial-glass"></span><div class="scale" dir="ltr"><span>1993</span><span>2000</span><span>2010</span><span>2020</span><span>2026</span></div><div class="ticks" dir="ltr">{ticks}</div><div class="needle" dir="ltr"></div></div>
    <div class="st-row" role="tablist" aria-label="{T('Career stations', 'محطات المسيرة')}" dir="ltr">{stations_btn}</div>
    <div class="panels">{stations_panel}</div>
    <div class="tuner-foot"><button type="button" class="auto" aria-pressed="true">{T('Auto-tune', 'تنقّل تلقائي')}</button><p class="tf-note">{T('33 years · 8 stations · one frequency', '33 عامًا · 8 محطات · تردد واحد')}</p></div>
  </div>''')

    work = chap('work', '02', ch['work'][2], f'''
  <p class="intro" data-reveal>{T('Four areas I advise on, each backed by work I have led myself.', 'أربعة مجالات أقدّم فيها المشورة، وخلف كل منها عمل قدته بنفسي.')}</p>
  <ul class="caps">{caps}</ul>''')

    casesc = chap('cases', '03', ch['cases'][2], f'''
  <p class="intro" data-reveal>{T('Three assignments, what they asked for, and what was different when I left.', 'ثلاث مهام: ماذا طُلب فيها، وماذا تغيّر حين غادرتها.')}</p>
  <div class="cases">{cases}</div>
  <h3 class="also-h" data-reveal>{T('Also built', 'وبنيت أيضًا')}</h3>
  <ol class="built">{built}</ol>''')

    ideas = chap('ideas', '05', ch['ideas'][2], f'''
  <p class="intro" data-reveal>{T('I write in Arabic and English, and I usually end a post with a question. These are the ideas I keep coming back to.', 'أكتب بالعربية والإنجليزية، وغالبًا ما أختم منشوري بسؤال. وهذه الأفكار التي أعود إليها دائمًا.')}</p>
  <div class="paradox" data-reveal>
    <div class="px-fig" data-live><canvas width="520" height="520" aria-hidden="true"></canvas>
      <div class="px-read" aria-live="off"><span class="px-n" dir="ltr">10</span> {T('people', 'أشخاص')} · <span class="px-c" dir="ltr">45</span> {T('channels', 'قناة تواصل')}</div></div>
    <div class="px-txt">
      <h3>{T('The Organizational Growth Paradox', 'مفارقة النمو المؤسسي')}</h3>
      <p>{T('Headcount grows in a straight line. The possible communication channels between people grow much faster: 10 people have 45, 20 have 190, 40 have 780, and 100 have 4,950.',
            'عدد الموظفين ينمو بخط مستقيم، أما قنوات التواصل الممكنة بينهم فتنمو أسرع بكثير: 10 أشخاص بينهم 45 قناة، و20 بينهم 190، و40 بينهم 780، و100 بينهم 4,950.')}</p>
      <p>{T('My conclusion: redesign the operating model before you grow it, and measure how much complexity you removed, not only how much you added.',
            'وخلاصتي: أعد تصميم نموذج العمل قبل أن تكبّره، وقِس كم أزلت من تعقيد، لا كم أضفت فقط.')}</p>
    </div>
  </div>
  <ul class="principles">{themes}</ul>
  <div class="book" data-reveal>
    <div class="book3d" aria-hidden="true"><div class="bk"><div class="bk-front"><span class="bk-t">{T('Beyond<br>Intelligence', 'ما بعد<br>الذكاء')}</span><span class="bk-a">{esc(name)}</span><span class="bk-sun"></span></div><div class="bk-spine"><span>{T('Beyond Intelligence', 'ما بعد الذكاء')}</span></div><div class="bk-pages"></div></div></div>
    <div class="book-txt">
      <p class="kicker">{T('The book', 'الكتاب')}</p>
      <h3>{T('Beyond Intelligence', 'ما بعد الذكاء')}</h3>
      <p>{T('My book on AI, leadership and human-centred transformation. The thread runs back to 2008, when my master’s dissertation, “Free Internet Access: Policy Implications and Business Models”, was published in IEEE.',
            'كتابي عن الذكاء الاصطناعي والقيادة والتحول الذي يضع الإنسان في المركز. وتعود الفكرة إلى 2008، حين نُشرت رسالتي للماجستير «الوصول المجاني إلى الإنترنت: الآثار التنظيمية ونماذج الأعمال» في IEEE.')}</p>
      <a class="btn ghost" href="#epilogue">{T('Ask me about the book', 'اسألني عن الكتاب')} {icon('arrow','ico arr',18)}</a>
    </div>
  </div>''')

    circles = chap('circles', '06', ch['circles'][2], f'''
  <p class="intro" data-reveal>{T('Rooms where the Internet’s next rules are written.', 'غرف تُكتب فيها قواعد الإنترنت القادمة.')}</p>
  <div class="chairs">
    <article class="chair" data-reveal style="--d:0ms">{icon('globe','ico big',30)}<h3>{T('Internet Society, Qatar Chapter', 'جمعية الإنترنت، فرع قطر')}</h3><p>{T('Chairman', 'رئيس')}</p><p class="when">2021 – 2023</p></article>
    <article class="chair" data-reveal style="--d:90ms">{icon('layers','ico big',30)}<h3>{T('IPv6 Council Qatar', 'مجلس IPv6 قطر')}</h3><p>{T('Honorary Chairman', 'رئيس فخري')}</p><p class="when">{T('2024 – today', '2024 – الآن')}</p></article>
    <article class="chair" data-reveal style="--d:180ms">{icon('shield','ico big',30)}<h3>{T('IEEE Qatar Blockchain Group', 'مجموعة IEEE قطر للبلوك تشين')}</h3><p>{T('Chair', 'رئيس')}</p><p class="when">2021 – 2023</p></article>
  </div>
  <p class="note" data-reveal>{T('I have also represented the government of Qatar at ICANN, the ITU and the Internet Governance Forum.', 'ومثّلت حكومة قطر في ICANN والاتحاد الدولي للاتصالات ومنتدى حوكمة الإنترنت.')}</p>''')

    learning = chap('learning', '07', ch['learning'][2], f'''
  <div class="degrees">
    <article class="deg" data-reveal><p class="when">2006 – 2008</p><h3>{T('MA in IT Technology, Global Leadership Program', 'ماجستير تقنية المعلومات، برنامج القيادة العالمية')}</h3><p>{T('KAIST, South Korea · Honours · dissertation published in IEEE', 'KAIST، كوريا الجنوبية · مع مرتبة الشرف · رسالة منشورة في IEEE')}</p></article>
    <article class="deg" data-reveal><p class="when">1998 – 2000</p><h3>{T('BEng, Telecommunication Engineering', 'بكالوريوس هندسة الاتصالات')}</h3><p>{T('University of Essex, UK', 'جامعة إسكس، المملكة المتحدة')}</p></article>
    <article class="deg" data-reveal><p class="when">{T('Diploma', 'دبلوم')}</p><h3>{T('Telecommunications Engineering', 'هندسة الاتصالات')}</h3><p>{T('Farnborough College of Technology, UK', 'كلية فارنبرة للتقنية، المملكة المتحدة')}</p></article>
    <article class="deg" data-reveal><p class="when">{T('Program', 'برنامج')}</p><h3>{T('Chief AI Officer (CAIO)', 'كبير مسؤولي الذكاء الاصطناعي (CAIO)')}</h3><p>{T('World of AI University', 'World of AI University')}</p></article>
  </div>
  <p class="certs" data-reveal>{T('Recent courses: How to Make Better Decisions, Mindsets for a Digital Future, Understand How AI Impacts You and Your Government, An Introduction to Policymaking (Apolitical, 2025). Earlier: CIPP, International Academy of Project Management (2012).',
      'دورات حديثة: اتخاذ قرارات أفضل، عقليات لمستقبل رقمي، أثر الذكاء الاصطناعي عليك وعلى حكومتك، مقدمة في صنع السياسات (Apolitical، 2025). وقبلها: CIPP من الأكاديمية الدولية لإدارة المشاريع (2012).')}</p>''')

    epilogue = chap('epilogue', '08', ch['epilogue'][2], f'''
  <div class="letter" data-reveal>
    <p class="dear">{T('If you are shaping AI, connectivity or digital policy in your organization,', 'إن كنت تصوغ الذكاء الاصطناعي أو الاتصال أو السياسة الرقمية في مؤسستك،')}</p>
    <p class="big">{T('let’s talk about the next chapter.', 'فلنتحدث عن الفصل القادم.')}</p>
    <div class="cta-row">
      <a class="btn ghost" data-cfg="email" href="#" hidden>{icon('mail','ico',20)} <span data-val>{T('Email', 'البريد')}</span></a>
      <a class="btn ghost" data-cfg="whatsapp" data-msg="{esc(T('Hello Abdulla, I visited your website and would like to talk.', 'مرحبًا أستاذ عبدالله، زرت موقعك وأود التواصل معك.'))}" href="#" hidden>{icon('whatsapp','ico',20)} {T('WhatsApp', 'واتساب')}</a>
      <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">{icon('linkedin','ico',20)} {T('Message me on LinkedIn', 'راسلني عبر لينكدإن')}</a>
    </div>
  </div>
  <div class="faqs" data-reveal><h3>{T('Quick answers', 'إجابات سريعة')}</h3>{faqs}</div>''')

    body = f'''<!doctype html>
<html lang="{LANG}" dir="{dirn}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="ar" href="{BASE}ar/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta property="og:locale" content="{'en_US' if LANG=='en' else 'ar_AR'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#151a3a">
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}assets/fonts/{'hanken-grotesk-latin-400-normal.woff2' if LANG=='en' else 'vazirmatn-arabic-400-normal.woff2'}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/{'fraunces-latin-600-normal.woff2' if LANG=='en' else 'amiri-arabic-700-normal.woff2'}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/style.css">
{jsonld(ld)}
</head>
<body>
<a class="skip" href="#prologue">{T('Skip to content', 'تخطَّ إلى المحتوى')}</a>
<div class="progress" data-progress aria-hidden="true"></div>
<header class="runhead" data-header>
  <a class="rh-name" href="#top" aria-label="{esc(name)}"><span class="mono">{T('AJ', 'ع')}</span><span>{esc(name)}</span></a>
  <nav class="rh-nav" aria-label="{T('Chapters', 'الفصول')}">{nav}</nav>
  <p class="rh-ch" aria-hidden="true"><span class="rh-n" dir="ltr">01</span><span class="rh-t">{esc(chapters()[0][2])}</span></p>
  <a class="rh-lang" href="{lang_href()}" data-lang-switch="{'ar' if LANG=='en' else 'en'}" lang="{'ar' if LANG=='en' else 'en'}" hreflang="{'ar' if LANG=='en' else 'en'}">{icon('globe','ico',18)} {T('Arabic', 'الإنجليزية')}</a>
</header>
<main id="top">
<section class="hero" data-live>
  <canvas class="stars" aria-hidden="true"></canvas><span class="cloud c1" aria-hidden="true"></span><span class="cloud c2" aria-hidden="true"></span><span class="haze" aria-hidden="true"></span>{skyline()}
  <div class="hero-in">
    <div class="hero-txt">
      <p class="h-kicker" data-in style="--d:120ms">{T('Doha · since 1993', 'الدوحة · منذ 1993')}</p>
      <h1 data-in style="--d:220ms">{T('From the switchboard to what lies beyond.', 'من مقسم الهاتف إلى ما بعد الذكاء.')}</h1>
      <p class="h-sub" data-in style="--d:360ms">{T('Senior Technology Advisor to the President’s Office, Communications Regulatory Authority. Author of <em>Beyond Intelligence</em>.', 'مستشار تقني أول لمكتب رئيس هيئة تنظيم الاتصالات في قطر. مؤلف كتاب <em>ما بعد الذكاء</em>.')}</p>
      <div class="cta-row" data-in style="--d:480ms">
        <a class="btn amber" href="#work">{icon('layers','ico',20)} {T('What I do', 'ما أقدّمه')}</a>
        <a class="btn glass" href="#epilogue">{icon('mail','ico',20)} {T('Get in touch', 'تواصل معي')}</a>
      </div>
    </div>
    <figure class="sun-wrap" data-in style="--d:300ms">
      <div class="sun"><img src="{pre}assets/abdulla-480.webp" srcset="{pre}assets/abdulla-480.webp 480w, {pre}assets/abdulla-900.webp 512w" sizes="(max-width: 700px) 64vw, 380px" width="480" height="480" alt="{T('Portrait of Abdulla AlJassmi looking upward', 'صورة عبدالله الجاسمي ينظر إلى الأعلى')}" fetchpriority="high"></div>
      <figcaption class="glass-chip">{icon('award','ico',18)} <span>{T('33 years in telecom & technology', '33 عامًا في الاتصالات والتقنية')}</span></figcaption>
    </figure>
  </div>
  <div class="horizon">{wave}</div>
</section>
<div class="pages">
{prologue}
{work}
{casesc}
{career}
{ideas}
{circles}
{learning}
{epilogue}
</div>
</main>
<footer class="foot">
  <div class="foot-in">
    <div class="foot-id"><span class="mono">{T('AJ', 'ع')}</span><p><strong>{esc(name)}</strong><br>{T('Doha, Qatar', 'الدوحة، قطر')}</p></div>
    <div class="foot-links">
      <a class="fl" href="#epilogue">{icon('mail','ico',20)}<span>{T('Contact', 'تواصل')}</span></a>
      <a class="fl" data-cfg="email" href="#" hidden>{icon('mail','ico',20)}<span data-val>{T('Email', 'البريد')}</span></a>
    </div>
    <p class="credit">{T('Design & development:', 'تصميم وتطوير:')} <a href="{MAKER}" target="_blank" rel="noopener">{T('Nour Aldeen Tofi', 'نور الدين طفي')}</a></p>
  </div>
</footer>
<div class="toc" data-toc>
  <button class="toc-btn" type="button" aria-expanded="false" aria-controls="tocCard"><span class="tb-open">{icon('book','ico',20)}<span>{T('Contents', 'الفهرس')}</span></span><span class="tb-close">{icon('close','ico',20)}<span class="sr">{T('Close contents', 'إغلاق الفهرس')}</span></span></button>
  <div class="toc-card" id="tocCard" role="dialog" aria-modal="true" aria-label="{T('Contents', 'الفهرس')}">
    <p class="toc-h">{T('Contents', 'الفهرس')}</p>
    <ol>{toc}</ol>
    <div class="toc-foot"><a class="rh-lang2" href="{lang_href()}" data-lang-switch="{'ar' if LANG=='en' else 'en'}">{icon('globe','ico',18)} {T('Arabic', 'الإنجليزية')}</a></div>
  </div>
</div>
<div class="scrim" data-scrim hidden></div>
<script>window.CONFIG={{whatsapp:"",email:"",phone:"",linkedin:"{LINKEDIN}",BASE_URL:"{BASE}",MAKER:"{MAKER}"}};</script>
<script src="{pre}assets/site.js" defer></script>
</body>
</html>'''
    return body


def faq():
    return [
        (T('Who is Abdulla AlJassmi?', 'من هو عبدالله الجاسمي؟'),
         T('A Qatari technology leader who has worked in telecom and technology since 1993. He is Senior Technology Advisor to the President’s Office at the Communications Regulatory Authority (CRA) and author of Beyond Intelligence.',
           'قائد تقني قطري يعمل في الاتصالات والتقنية منذ 1993، وهو مستشار تقني أول لمكتب رئيس هيئة تنظيم الاتصالات في قطر، ومؤلف كتاب Beyond Intelligence.')),
        (T('What does he advise on?', 'في ماذا يقدّم المشورة؟'),
         T('Digital infrastructure, AI and emerging technology, Internet governance and IPv6, spectrum and regulatory policy, and organizational design for digital transformation.',
           'البنية الرقمية، والذكاء الاصطناعي والتقنيات الناشئة، وحوكمة الإنترنت وIPv6، والطيف الترددي والسياسات التنظيمية، وتصميم المؤسسات للتحول الرقمي.')),
        (T('How can I contact him?', 'كيف أتواصل معه؟'),
         T('Use the contact section at the end of this page.', 'من قسم التواصل في نهاية هذه الصفحة.')),
    ]


def build():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f in ('.git',):
                continue
            p = os.path.join(OUT, f)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT + '/assets', exist_ok=True)
    os.makedirs(OUT + '/ar', exist_ok=True)
    A = OUT + '/assets'
    fcss = fonts(A, [('fraunces', [400, 600], ['latin']), ('hanken-grotesk', [400, 500, 600], ['latin']),
                     ('amiri', [400, 700], ['arabic']), ('vazirmatn', [400, 500, 600], ['arabic'])])
    css = open(os.path.join(SRC, 'style.css'), encoding='utf8').read()
    open(A + '/style.css', 'w', encoding='utf8').write(fcss + '\n' + css)
    js = open(os.path.join(SRC, 'site.js'), encoding='utf8').read()
    open(A + '/site.js', 'w', encoding='utf8').write(CORE_JS + '\n' + js)
    photo('/home/claude/sites/assets_raw/abdulla.png', A, 'abdulla', sizes=(480, 900))
    og_image(A + '/og.jpg', '/home/claude/sites/assets_raw/abdulla.png', 'Abdulla AlJassmi',
             ['Senior Technology Advisor · CRA Qatar', 'Author of Beyond Intelligence'],
             '#151a3a', '#f5f0e6', '#d48a45', '/home/claude/fonts/ttf/fraunces-600.ttf')
    open(A + '/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="32" fill="#151a3a"/><circle cx="32" cy="38" r="14" fill="#d48a45"/><path d="M6 40h12v-6h8v12h8V34h8v6h16" fill="none" stroke="#f5f0e6" stroke-width="3"/></svg>')
    open(OUT + '/index.html', 'w', encoding='utf8').write(run('en'))
    open(OUT + '/ar/index.html', 'w', encoding='utf8').write(run('ar'))
    open(OUT + '/404.html', 'w', encoding='utf8').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found · Abdulla AlJassmi</title><style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#151a3a;color:#f5f0e6;font:18px/1.6 system-ui;text-align:center;padding:24px}}a{{color:#e7b98a;text-decoration:none;font-weight:600}}</style><div><p style="font-size:44px;margin:0">404</p><p>This page is off the dial.<br>هذه الصفحة خارج التردد.</p><p><a href="{BASE}">Back to the first chapter · العودة</a></p></div></html>')
    open(OUT + '/robots.txt', 'w').write(robots(BASE))
    open(OUT + '/sitemap.xml', 'w').write(sitemap(BASE, ['', 'ar/']))
    open(OUT + '/.nojekyll', 'w').write('')
    llms = f'''# Abdulla AlJassmi

> Qatari technology leader in telecom and technology since 1993. Senior Technology Advisor to the President’s Office, Communications Regulatory Authority (CRA), Qatar. Author of Beyond Intelligence. Honorary Chairman, IPv6 Council Qatar.

- English: {BASE}
- العربية: {BASE}ar/
- LinkedIn: {LINKEDIN}

## Career
''' + '\n'.join(f'- {y}: {r[0]} — {o[0]} ({yy[0]}). ' + ' '.join(p[0]) for y, r, o, yy, p in STATIONS) + '''

## Built
''' + '\n'.join(f'- {h[0]}: {p[0]}' for h, p in BUILT) + '''

## Education
- MA in IT Technology (Global Leadership Program), KAIST, South Korea, 2006–2008, honours; dissertation “Free Internet Access: Policy Implications and Business Models”, published in IEEE.
- BEng Telecommunication Engineering, University of Essex, 1998–2000.
- Diploma in Telecommunications Engineering, Farnborough College of Technology.
- Chief AI Officer (CAIO) program, World of AI University.
'''
    open(OUT + '/llms.txt', 'w', encoding='utf8').write(llms)
    open(OUT + '/llms-full.txt', 'w', encoding='utf8').write(llms + '\n## Ideas\n- The Organizational Growth Paradox: 10 people = 45 potential communication channels, 20 = 190, 40 = 780, 100 = 4,950. Headcount grows linearly, coordination complexity quadratically.\n' + '\n'.join(f'- {h[0]} {p[0]}' for h, p in THEMES) + '\n')
    # source copy
    os.makedirs(OUT + '/source', exist_ok=True)
    for f in ('build.py', 'style.css', 'site.js'):
        shutil.copy(os.path.join(SRC, f), OUT + '/source/' + f)
    shutil.copy('/home/claude/sites/lib/common.py', OUT + '/source/common.py')
    if os.path.exists(os.path.join(SRC, 'README.md')):
        shutil.copy(os.path.join(SRC, 'README.md'), OUT + '/README.md')
    print('built', OUT)


if __name__ == '__main__':
    build()
