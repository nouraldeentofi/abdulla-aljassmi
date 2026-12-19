"""Shared build helpers for Nour's client personal sites (Dec 2026 batch).
Look is per-site; this file only holds plumbing: fonts, images, SEO files, JSON-LD."""
import json, os, re, shutil, html
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONTS = '/home/claude/fonts'
MAKER = 'https://nouraldeentofi.com'


def esc(s):
    return html.escape(s or '', quote=True)


def pkgdir(name):
    for d in os.listdir(FONTS):
        if d.startswith('fontsource-' + name + '-') and os.path.isdir(os.path.join(FONTS, d)):
            return os.path.join(FONTS, d, 'package')
    raise FileNotFoundError(name)


def fonts(out_assets, specs):
    """specs: list of (pkg, weights, subsets). Copies woff2 files and returns @font-face CSS."""
    fdir = os.path.join(out_assets, 'fonts')
    os.makedirs(fdir, exist_ok=True)
    css = []
    for pkg, weights, subsets in specs:
        p = pkgdir(pkg)
        for w in weights:
            text = open(os.path.join(p, f'{w}.css'), encoding='utf8').read()
            for block in re.findall(r'/\* ([^*]+) \*/\s*(@font-face \{.*?\})', text, re.S):
                label, rule = block
                sub = label.rsplit('-', 2)[0].split('-', 1)
                fname = re.search(r'url\(\./files/([^)]+\.woff2)\)', rule).group(1)
                subset = fname[len(pkg) + 1:].rsplit('-', 2)[0]
                if subset not in subsets:
                    continue
                shutil.copy(os.path.join(p, 'files', fname), os.path.join(fdir, fname))
                rule = re.sub(r'src:[^;]+;', f"src: url(fonts/{fname}) format('woff2');", rule)
                css.append(rule)
    return '\n'.join(css)


def photo(src, out_assets, name, sizes=(480, 900), crop=None, quality=82):
    """Writes name-<w>.webp for each size; returns dict of widths -> (path,w,h)."""
    im = Image.open(src).convert('RGB')
    if crop:
        im = im.crop(crop)
    res = {}
    for w in sizes:
        w2 = min(w, im.width)
        h2 = round(im.height * w2 / im.width)
        im2 = im.resize((w2, h2), Image.LANCZOS)
        fn = f'{name}-{w}.webp'
        im2.save(os.path.join(out_assets, fn), 'WEBP', quality=quality, method=6)
        res[w] = (fn, w2, h2)
    return res


def og_image(out_path, photo_src, name, title, bg, fg, accent, font_path, rtl=False, crop=None):
    W, H = 1200, 630
    img = Image.new('RGB', (W, H), bg)
    ph = Image.open(photo_src).convert('RGB')
    if crop:
        ph = ph.crop(crop)
    # square-ish crop focusing on top
    s = min(ph.width, ph.height)
    ph = ph.crop(((ph.width - s) // 2, 0, (ph.width - s) // 2 + s, s)).resize((470, 470), Image.LANCZOS)
    mask = Image.new('L', (470, 470), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 469, 469), fill=255)
    x = 80 if not rtl else W - 80 - 470
    img.paste(ph, (x, 80), mask)
    d = ImageDraw.Draw(img)
    d.ellipse((x - 10, 70, x + 480, 560), outline=accent, width=4)
    f1 = ImageFont.truetype(font_path, 64)
    f2 = ImageFont.truetype(font_path, 32)
    tx = 600 if not rtl else 80
    d.text((tx, 230), name, font=f1, fill=fg)
    y = 330
    for line in title:
        d.text((tx, y), line, font=f2, fill=fg)
        y += 46
    d.rectangle((tx, 205, tx + 90, 211), fill=accent)
    img.save(out_path, 'JPEG', quality=86)


def robots(base):
    bots = ['GPTBot', 'ChatGPT-User', 'OAI-SearchBot', 'ClaudeBot', 'Claude-Web', 'anthropic-ai', 'PerplexityBot',
            'Google-Extended', 'Googlebot', 'Bingbot', 'Applebot', 'Applebot-Extended', 'CCBot']
    out = ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots)
    out += 'User-agent: *\nAllow: /\n\n'
    out += f'Sitemap: {base}sitemap.xml\n'
    return out


def sitemap(base, paths, alt=None):
    rows = []
    for p in paths:
        rows.append(f'  <url><loc>{base}{p}</loc><changefreq>monthly</changefreq></url>')
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n'


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'


ICONS = {
    'linkedin': '<path d="M6.94 8.5H3.56V20h3.38V8.5ZM5.25 3A1.97 1.97 0 1 0 5.25 7a1.97 1.97 0 0 0 0-3.94ZM20.44 13.4c0-3.07-1.64-4.5-3.83-4.5a3.3 3.3 0 0 0-3 1.65V8.5h-3.37V20h3.37v-5.69c0-1.5.28-2.95 2.14-2.95 1.83 0 1.86 1.71 1.86 3.04V20h3.38l-.01-6.6Z" fill="currentColor"/>',
    'whatsapp': '<path d="M12 3.2a8.8 8.8 0 0 0-7.55 13.3L3.2 20.8l4.42-1.2A8.8 8.8 0 1 0 12 3.2Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9.1 8.3c.2-.4.4-.4.6-.4h.5c.2 0 .4 0 .5.4l.7 1.6c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .5.6 1 1.5 1.9 2.6 2.5.2.1.4.1.5 0l.6-.7c.2-.2.4-.2.6-.1l1.6.8c.2.1.3.2.3.4 0 .5-.2 1.2-.7 1.5-.6.4-1.4.5-2.3.2-2.4-.8-4.3-2.6-5.2-4.9-.3-.9-.2-1.8.3-2.6Z" fill="currentColor"/>',
    'mail': '<rect x="3.5" y="5.5" width="17" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m4 7 8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    'globe': '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M3.5 12h17M12 3.5c2.3 2.4 3.4 5.2 3.4 8.5s-1.1 6.1-3.4 8.5c-2.3-2.4-3.4-5.2-3.4-8.5S9.7 5.9 12 3.5Z" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    'close': '<path d="M6 6l12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    'book': '<path d="M5 4.5h9.5A3.5 3.5 0 0 1 18 8v11.5H8.5A3.5 3.5 0 0 1 5 16V4.5Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M5 16a3 3 0 0 1 3-3h10" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    'check': '<path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
    'phone': '<path d="M7.2 3.8 9.6 4.5l1.1 3.9-1.9 1.4a10.6 10.6 0 0 0 5.4 5.4l1.4-1.9 3.9 1.1.7 2.4c.2.8-.3 1.6-1.1 1.8-8.2 1.7-15.3-5.4-13.6-13.6.2-.8 1-1.3 1.7-1.1Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'bell': '<path d="M12 4a5.5 5.5 0 0 0-5.5 5.5v3.2L5 15.5h14l-1.5-2.8V9.5A5.5 5.5 0 0 0 12 4Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M10 18.5a2 2 0 0 0 4 0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
    'award': '<circle cx="12" cy="9" r="5.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m8.6 13 -1.6 7 5-2.6 5 2.6-1.6-7" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'mic': '<rect x="9" y="3.5" width="6" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M6 11.5a6 6 0 0 0 12 0M12 17.5v3" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
    'shield': '<path d="M12 3.5 5 6v5.5c0 4.2 2.9 7.6 7 9 4.1-1.4 7-4.8 7-9V6l-7-2.5Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'server': '<rect x="4" y="4" width="16" height="6.5" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.6"/><rect x="4" y="13.5" width="16" height="6.5" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="7.5" cy="7.25" r="1" fill="currentColor"/><circle cx="7.5" cy="16.75" r="1" fill="currentColor"/>',
    'cloud': '<path d="M7.5 18.5h9.8a4 4 0 0 0 .5-8 5.6 5.6 0 0 0-10.8-1.1A4.6 4.6 0 0 0 7.5 18.5Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'eye': '<path d="M2.8 12S6 5.8 12 5.8 21.2 12 21.2 12 18 18.2 12 18.2 2.8 12 2.8 12Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    'layers': '<path d="m12 4 8.5 4.5L12 13 3.5 8.5 12 4Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="m3.5 12.5 8.5 4.5 8.5-4.5M3.5 16.5 12 21l8.5-4.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'people': '<circle cx="9" cy="8.5" r="3.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="16.8" cy="9.5" r="2.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M15.6 14.2A4.6 4.6 0 0 1 20.5 19" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
    'compass': '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'scale': '<path d="M12 4v16M6 20h12M5 8h14M7.5 8 4.5 14a3 3 0 0 0 6 0L7.5 8ZM16.5 8l-3 6a3 3 0 0 0 6 0l-3-6Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'growth': '<path d="M4 18 9.5 12.5l3.5 3.5L20 9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><path d="M15 9h5v5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    'refresh': '<path d="M19 12a7 7 0 1 1-2.05-4.95M19 4.5V8h-3.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    'pin': '<path d="M12 21s6.5-5.8 6.5-11A6.5 6.5 0 0 0 5.5 10c0 5.2 6.5 11 6.5 11Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="12" cy="10" r="2.3" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    'cap': '<path d="m2.5 9 9.5-4.5L21.5 9 12 13.5 2.5 9Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M6.5 11v4.5c1.5 1.4 3.3 2 5.5 2s4-.6 5.5-2V11" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
}


def icon(name, cls='ico', size=24):
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


# Shared behaviour: reveal, counters, header state, scroll progress, reduced motion, offscreen pause, lang memory.
CORE_JS = r"""
(()=>{
const d=document, root=d.documentElement, RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
root.classList.add('js');
/* reveal on view */
const rv=[...d.querySelectorAll('[data-reveal]')];
if('IntersectionObserver' in window && !RM){
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px',threshold:.12});
  rv.forEach(el=>io.observe(el));
} else rv.forEach(el=>el.classList.add('in'));
/* count up (tabular, fixed width so nothing moves) */
const fmt=(v,dec,loc)=>v.toLocaleString(loc,{minimumFractionDigits:dec,maximumFractionDigits:dec});
const cnt=[...d.querySelectorAll('[data-count]')];
const runCount=el=>{const to=parseFloat(el.dataset.count),dec=+(el.dataset.dec||0),loc=el.dataset.loc||'en-US',dur=+(el.dataset.dur||1400);
  if(RM){el.textContent=fmt(to,dec,loc);return;} const t0=performance.now();
  const step=t=>{const p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);el.textContent=fmt(to*e,dec,loc);if(p<1)requestAnimationFrame(step);};requestAnimationFrame(step);};
if('IntersectionObserver' in window){const io2=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){runCount(e.target);io2.unobserve(e.target);}})},{threshold:.6});cnt.forEach(el=>io2.observe(el));}
else cnt.forEach(runCount);
/* header state + progress */
const hd=d.querySelector('[data-header]'), pr=d.querySelector('[data-progress]');
let lastY=scrollY, ticking=false;
const onScroll=()=>{const y=scrollY; if(hd){hd.classList.toggle('scrolled',y>24);} if(pr){const h=d.documentElement.scrollHeight-innerHeight;pr.style.transform=`scaleX(${h>0?Math.min(1,y/h):0})`;} root.style.setProperty('--sy',y); lastY=y; ticking=false;};
addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(onScroll);}},{passive:true}); onScroll();
/* pause CSS animations offscreen */
const live=[...d.querySelectorAll('[data-live]')];
if('IntersectionObserver' in window){const io3=new IntersectionObserver(es=>{es.forEach(e=>e.target.classList.toggle('paused',!e.isIntersecting))});live.forEach(el=>io3.observe(el));}
/* remember language */
d.querySelectorAll('[data-lang-switch]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('lang',a.dataset.langSwitch)}catch(e){}}));
/* CONFIG: hide empty contact items */
const C=window.CONFIG||{};
d.querySelectorAll('[data-cfg]').forEach(el=>{const k=el.dataset.cfg,v=C[k]; if(!v){el.hidden=true;return;}
  if(k==='whatsapp'){el.href='https://wa.me/'+v+(el.dataset.msg?('?text='+encodeURIComponent(el.dataset.msg)):'');}
  else if(k==='email'){el.href='mailto:'+v; const t=el.querySelector('[data-val]'); if(t)t.textContent=v;}
  else if(k==='phone'){el.href='tel:+'+v; const t=el.querySelector('[data-val]'); if(t)t.textContent='+'+v;}
  else el.href=v;});
})();
"""
