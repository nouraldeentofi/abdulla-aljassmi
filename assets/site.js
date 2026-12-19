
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

/* Abdulla AlJassmi — site behaviour */
(()=>{
const d=document, RM=matchMedia('(prefers-reduced-motion: reduce)').matches, RTL=d.dir==='rtl';
const vis=el=>!el.closest('.paused');

/* language memory: first visit of the other language's root */
try{const pref=localStorage.getItem('lang'), isAr=d.documentElement.lang==='ar';
  if(pref && !d.referrer.includes(location.host)){ if(pref==='ar'&&!isAr) location.replace('ar/'); else if(pref==='en'&&isAr) location.replace('../'); }}catch(e){}

/* stars */
const sc=d.querySelector('.stars');
if(sc){const ctx=sc.getContext('2d');let W,H,S=[];const dpr=Math.min(2,devicePixelRatio||1);
  const size=()=>{W=sc.clientWidth;H=sc.clientHeight;sc.width=W*dpr;sc.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
    S=Array.from({length:Math.round(W*H/9000)},()=>({x:Math.random()*W,y:Math.random()*H*.62,r:Math.random()*1.2+.2,p:Math.random()*6.28,s:.4+Math.random()*1.2}));};
  size();addEventListener('resize',size);
  const draw=t=>{if(vis(sc)){ctx.clearRect(0,0,W,H);for(const s of S){const a=RM?.6:.35+.35*Math.sin(s.p+t/1000*s.s);ctx.globalAlpha=a;ctx.fillStyle='#f5f0e6';ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,6.283);ctx.fill();}}
    if(!RM)requestAnimationFrame(draw);};requestAnimationFrame(draw);}

/* signal horizon: stepped switching pulse -> smooth wave */
const w1=d.querySelector('.wave .w1'), w2=d.querySelector('.wave .w2'), w0=d.querySelector('.wave .w0');
if(w1){const N=240, wav=(k,ph,amp,freq)=>{let s='';for(let i=0;i<=N;i++){const x=i/N*1200,u=i/N*Math.PI*2*freq+ph,v=Math.tanh(k*Math.sin(u))/Math.tanh(k);s+=(i?'L':'M')+x.toFixed(1)+' '+(60-amp*v).toFixed(1);}return s;};
  const t0=performance.now();
  const loop=t=>{const e=(t-t0)/1000; if(vis(w1)){const cyc=(e%16)/16; let m=cyc<.35?cyc/.35:cyc<.75?1:1-(cyc-.75)/.25; m=m*m*(3-2*m);
      const k=12-11.2*m, p1=wav(k,-e*.35,9,4); w1.setAttribute('d',p1); w0.setAttribute('d',p1+'L1200 120L0 120Z'); w2.setAttribute('d',wav(1.2,-e*.22+1.3,7,7));}
    if(!RM)requestAnimationFrame(loop);};
  if(RM){const p1=wav(1,0,9,4);w1.setAttribute('d',p1);w0.setAttribute('d',p1+'L1200 120L0 120Z');w2.setAttribute('d',wav(1,1.3,7,7));} else requestAnimationFrame(loop);
  const len=1800; [w1,w2].forEach(p=>{p.style.strokeDasharray=len;p.style.strokeDashoffset=RM?0:len;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 2.4s cubic-bezier(.22,.8,.2,1) .5s';p.style.strokeDashoffset=0;});
}

/* running head + nav highlight */
const chs=[...d.querySelectorAll('[data-chapter]')], rn=d.querySelector('.rh-n'), rt=d.querySelector('.rh-t');
const navA=[...d.querySelectorAll('.rh-nav a, .toc li a')];
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){const c=e.target;rn.textContent=c.dataset.chapter;rt.textContent=c.dataset.title;
    navA.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+c.id));}})},{rootMargin:'-45% 0px -50% 0px'});chs.forEach(c=>io.observe(c));}

/* tuner */
const tuner=d.querySelector('.tuner');
if(tuner){const tabs=[...tuner.querySelectorAll('[role=tab]')],pans=[...tuner.querySelectorAll('.sp')],ticks=[...tuner.querySelectorAll('.ticks i')],auto=tuner.querySelector('.auto');
  let cur=tabs.length-1, timer=null, on=!RM;
  const sel=(k,focus)=>{cur=(k+tabs.length)%tabs.length;tabs.forEach((t,i)=>{const s=i===cur;t.setAttribute('aria-selected',s);t.tabIndex=s?0:-1;});
    pans.forEach((p,i)=>{p.classList.toggle('on',i===cur);i===cur?p.removeAttribute('aria-hidden'):p.setAttribute('aria-hidden','true');});
    ticks.forEach((t,i)=>t.classList.toggle('on',i===cur));
    const nx=getComputedStyle(ticks[cur]).getPropertyValue('--x');tuner.style.setProperty('--nx',nx);tuner.style.setProperty('--kr',(parseFloat(nx)*300-150).toFixed(1)+'deg');
    if(focus)tabs[cur].focus();};
  const stop=()=>{on=false;auto.setAttribute('aria-pressed','false');clearInterval(timer);};
  const start=()=>{on=true;auto.setAttribute('aria-pressed','true');clearInterval(timer);timer=setInterval(()=>{if(vis(tuner)&&!d.hidden)sel(cur+1);},5200);};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>{stop();sel(i);});
    t.addEventListener('keydown',e=>{const k=e.key;if(k==='ArrowRight'){e.preventDefault();stop();sel(cur+1,true);}else if(k==='ArrowLeft'){e.preventDefault();stop();sel(cur-1,true);}else if(k==='Home'){e.preventDefault();stop();sel(0,true);}else if(k==='End'){e.preventDefault();stop();sel(tabs.length-1,true);}});});
  auto.addEventListener('click',()=>on?stop():start());
  sel(cur); if(on){setTimeout(()=>{sel(0);start();},1200);} else auto.setAttribute('aria-pressed','false');
}

/* the growth paradox: n people, n(n-1)/2 channels */
const pf=d.querySelector('.px-fig');
if(pf){const cv=pf.querySelector('canvas'),ctx=cv.getContext('2d'),nEl=pf.querySelector('.px-n'),cEl=pf.querySelector('.px-c');
  const seq=[10,20,40], dpr=Math.min(2,devicePixelRatio||1); let idx=0, tStart=performance.now(), W=0;
  let force=true; const size=()=>{W=cv.clientWidth;cv.width=W*dpr;cv.height=W*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);force=true;};size();addEventListener('resize',size);
  const draw=t=>{if((vis(pf)||force)&&W){force=false;const n=seq[idx],el=(t-tStart)/1000,R=W*.36,cx=W/2,cy=W*.46,pairs=n*(n-1)/2;
      const shown=RM?pairs:Math.min(pairs,Math.floor(pairs*Math.min(1,el/3.2)));
      ctx.clearRect(0,0,W,W);const pts=[];for(let i=0;i<n;i++){const a=-Math.PI/2+i/n*Math.PI*2;pts.push([cx+R*Math.cos(a),cy+R*Math.sin(a)]);}
      ctx.lineWidth=n>30?.5:.8;let c=0;
      for(let i=0;i<n&&c<shown;i++)for(let j=i+1;j<n&&c<shown;j++,c++){ctx.strokeStyle=`rgba(240,207,166,${n>30?.16:n>15?.24:.42})`;ctx.beginPath();ctx.moveTo(...pts[i]);ctx.lineTo(...pts[j]);ctx.stroke();}
      for(const p of pts){ctx.fillStyle='#d48a45';ctx.beginPath();ctx.arc(p[0],p[1],n>30?3:4.5,0,6.283);ctx.fill();}
      nEl.textContent=n; cEl.textContent=shown.toLocaleString('en-US');
      if(el>6.2&&!RM){idx=(idx+1)%seq.length;tStart=t;}}
    requestAnimationFrame(draw);};
  if(RM){idx=0;} requestAnimationFrame(draw);
}

/* contents FAB */
const toc=d.querySelector('[data-toc]');
if(toc){const btn=toc.querySelector('.toc-btn'),card=toc.querySelector('.toc-card'),scrim=d.querySelector('[data-scrim]'),heroCta=d.querySelector('.hero .cta-row'),foot=d.querySelector('.foot');
  let open=false, heroOut=false, footIn=false;
  const upd=()=>toc.classList.toggle('ready',heroOut&&!footIn||open);
  if('IntersectionObserver' in window){new IntersectionObserver(([e])=>{heroOut=!e.isIntersecting&&e.boundingClientRect.top<0;upd();}).observe(heroCta);
    new IntersectionObserver(([e])=>{footIn=e.isIntersecting;upd();},{threshold:.15}).observe(foot);} else {heroOut=true;upd();}
  const set=v=>{open=v;toc.classList.toggle('open',v);btn.setAttribute('aria-expanded',v);scrim.hidden=!v;d.documentElement.style.overflow=v?'hidden':'';
    if(v)setTimeout(()=>card.querySelector('a').focus({preventScroll:true}),80);else btn.focus({preventScroll:true});upd();};
  btn.addEventListener('click',()=>set(!open));scrim.addEventListener('click',()=>set(false));
  card.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>set(false)));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&open)set(false);});
}
})();
