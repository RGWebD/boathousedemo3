(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
// intro
const boot=$('.boot');if(boot){if(!RM&&!sessionStorage.bhBoot){sessionStorage.bhBoot=1;boot.hidden=false;const end=()=>{boot.classList.add('out');setTimeout(()=>boot.remove(),500);removeEventListener('keydown',end)};boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2000)}else boot.remove()}
// menu
const bg=$('.burger'),mn=$('.mnav');if(bg)bg.onclick=()=>{const o=mn.hidden;mn.hidden=!o;bg.setAttribute('aria-expanded',o)};
$$('.dd>button').forEach(b=>b.onclick=()=>{const d=b.parentNode;d.classList.toggle('open');b.setAttribute('aria-expanded',d.classList.contains('open'))});
addEventListener('keydown',e=>{if(e.key==='Escape')$$('.dd.open').forEach(d=>d.classList.remove('open'))});
// progress
const sp=()=>document.documentElement.style.setProperty('--sp',scrollY/Math.max(1,document.body.scrollHeight-innerHeight));addEventListener('scroll',sp,{passive:true});sp();
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.matches('.snd'))odo(e.target)}}),{threshold:.12});$$('[data-r],.snd').forEach(el=>RM?(el.classList.add('in'),el.matches('.snd')&&odo(el)):io.observe(el));
function odo(el){$$('.odo',el).forEach((o,i)=>{const d=+o.dataset.d;const s=o.firstElementChild;setTimeout(()=>s.style.transform=`translateY(-${d}em)`,RM?0:i*120)})}
// open badge (America/New_York)
const H={0:[540,1020],1:[510,1050],2:[510,1050],3:[510,1050],4:[510,1050],5:[510,1050],6:[510,1050]};
const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday'));const m=(+g('hour')%24)*60+ +g('minute');const [o,c]=H[wd];const open=m>=o&&m<c;
$$('[data-status]').forEach(el=>{el.querySelector('.dot').classList.add(open?'on':'off');el.querySelector('span:last-child').textContent=open?'Open now · closes '+(wd===0?'5:00 PM':'5:30 PM'):(m<o?'Closed · opens today '+(wd===0?'9:00 AM':'8:30 AM'):'Closed · opens tomorrow '+(wd===6?'9:00 AM':'8:30 AM'))});
$$('.tide tr[data-d]').forEach(tr=>{if(+tr.dataset.d===wd)tr.classList.add('today')});
// porthole
const port=$('.port');if(port){const ims=$$('.glass img',port),tag=$('.ptag',port);let i=0,t;const show=n=>{ims[i].classList.remove('on');i=(n+ims.length)%ims.length;ims[i].loading='eager';ims[i].classList.add('on');tag.textContent=ims[i].dataset.cap};
$('.pn',port).onclick=()=>{show(i+1);clearInterval(t)};$('.pp',port).onclick=()=>{show(i-1);clearInterval(t)};if(!RM){t=setInterval(()=>{if(!document.hidden&&!port.matches(':hover'))show(i+1)},5200)}}
// easter egg: type "ahoy"
let k='';addEventListener('keydown',e=>{k=(k+e.key).slice(-4).toLowerCase();if(k==='ahoy'){const b=document.createElement('div');b.textContent='⚓ Ahoy, captain!';b.style.cssText='position:fixed;left:50%;top:40%;transform:translateX(-50%);background:#c9a227;color:#071729;padding:16px 26px;border-radius:12px;font:400 2rem Bebas Neue,Impact;z-index:300';document.body.append(b);setTimeout(()=>b.remove(),2500)}});
// gallery
const gal=$('#gal');if(gal){const base=gal.dataset.sb,key=gal.dataset.key;fetch(base+'/rest/v1/bh3_gallery?select=id,url,caption,location,sort&order=sort.asc,created_at.desc',{headers:{apikey:key,Authorization:'Bearer '+key}}).then(r=>r.json()).then(rows=>{if(!Array.isArray(rows)||!rows.length)return;gal.innerHTML='';rows.forEach(r=>{const f=document.createElement('figure');f.dataset.loc=r.location||'';const im=new Image();im.src=r.url;im.alt=r.caption||'Boathouse Discount Marine';im.loading='lazy';const fc=document.createElement('figcaption');if(r.location){const b=document.createElement('b');b.textContent=r.location==='melbourne'?'Melbourne':r.location==='jacksonville'?'Jacksonville':r.location;fc.append(b)}fc.append(document.createTextNode(r.caption||''));f.append(im,fc);gal.append(f)});bind()}).catch(()=>{});
function bind(){$$('figure',gal).forEach(f=>f.onclick=()=>lb(f))}bind();
$$('.gfil button').forEach(b=>b.onclick=()=>{$$('.gfil button').forEach(x=>x.setAttribute('aria-pressed',x===b));const v=b.dataset.f;$$('figure',gal).forEach(f=>f.hidden=v!=='all'&&f.dataset.loc!==v)});
function lb(f){const d=document.createElement('div');d.className='lbx';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');const im=f.querySelector('img');d.innerHTML='<button aria-label="Close">✕</button><div><img alt=""><p></p></div>';$('img',d).src=im.src;$('img',d).alt=im.alt;$('p',d).textContent=f.querySelector('figcaption').textContent;const cl=()=>{d.remove();removeEventListener('keydown',kk)};const kk=e=>{if(e.key==='Escape')cl()};addEventListener('keydown',kk);d.onclick=e=>{if(e.target===d||e.target.tagName==='BUTTON')cl()};document.body.append(d);$('button',d).focus()}}
})();
