(() => {
  const canvas = document.getElementById('stars');
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let stars = [], w, h, frame;
  function resize() {
    w = innerWidth; h = innerHeight;
    const dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = w*dpr; canvas.height = h*dpr;
    ctx.setTransform(dpr,0,0,dpr,0,0);
    stars = Array.from({length: Math.min(220, Math.floor(w*h/6500))}, () => ({x:Math.random()*w,y:Math.random()*h,r:Math.random()*1.25+.2,a:Math.random(),p:Math.random()*6.28}));
    cancelAnimationFrame(frame); draw(0);
  }
  function draw(t) {
    ctx.clearRect(0,0,w,h);
    for(const s of stars){ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);ctx.fillStyle=`rgba(174,207,255,${reduced.matches?s.a:s.a*(.65+.35*Math.sin(t*.001+s.p))})`;ctx.fill();}
    if(!reduced.matches) frame=requestAnimationFrame(draw);
  }
  addEventListener('resize',resize); reduced.addEventListener('change',resize); resize();
})();
// Progressive enhancement: content remains visible without JavaScript.
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => { if (entry.isIntersecting) { entry.target.classList.add('revealed'); observer.unobserve(entry.target); } });
  }, {threshold: 0.08});
  document.querySelectorAll('.section .glass').forEach(el => { if(el.getBoundingClientRect().top > innerHeight) { el.classList.add('reveal-ready'); observer.observe(el); } });
}

const techLabels = {Python:'Py', Django:'dj', SQL:'SQL', SQLite:'SQL', Docker:'▦', Git:'Git', HTML:'HTML', CSS:'CSS', JavaScript:'JS', 'Django REST Framework':'API'};
document.querySelectorAll('.skill-icon').forEach(el => { el.textContent = techLabels[el.dataset.tech] || el.textContent; });

// Escalação: dados do Django, apresentação cumulativa e navegação reversível.
(() => {
  const board = document.querySelector('#stack-board');
  if (!board) return;
  const source = [...board.querySelectorAll('.stack-source [data-name]')];
  if (!source.length) return;
  const norm = s => s.trim().toLowerCase();
  const formation = [
    ['PostgreSQL',50,87,0],
    ['Git',13,65,1],
    ['Docker',38,68,1],
    ['GitHub Actions',62,68,1],
    ['JWT',87,65,1],

    ['HTML',19,43,2],
    ['JavaScript',50,47,2],
    ['CSS',81,43,2],

    ['Python',19,19,3],
    ['Django',50,13,3],
    ['Django REST Framework',81,19,3]
  ];
  const icons = {
    python:'python',
    django:'django',
    sqlite:'sqlite',
    postgresql:'postgresql',
    docker:'docker',
    git:'git',
    github:'github',
    'github actions':'githubactions',
    html:'html5',
    css:'css3',
    javascript:'javascript',
    bootstrap:'bootstrap',
    streamlit:'streamlit',
    pandas:'pandas',
    'django rest framework':'djangorest',
    'docker compose':'docker',
    pythonanywhere:'pythonanywhere'
  };
  const players = board.querySelector('.stack-players'), bench = board.querySelector('.stack-reserves');
  const cards = [];
  function card(item, pos) {
    const name = item.dataset.name, key = norm(name);
    const el = document.createElement('div'); el.className = pos ? 'stack-player' : 'stack-reserve';
    el.dataset.stage = pos ? pos[3] : 4; el.title = item.dataset.description || name;
    if(pos){el.style.setProperty('--x',pos[1]+'%');el.style.setProperty('--y',pos[2]+'%');}
    const logo = document.createElement('span');logo.className='stack-logo';
    const fallback = {sql:'SQL',jwt:'JWT','rest api':'API',unittest:'TEST',flake8:'F8','django rest framework':'DRF'}[key] || name.slice(0,2);
    logo.textContent=fallback;
    if(icons[key]){const img=document.createElement('img');img.alt='';img.src=`https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/${icons[key]}/${icons[key]}-original.svg`;img.addEventListener('load',()=>{logo.replaceChildren(img);});}
    const label=document.createElement('strong');label.textContent=key==='django rest framework'?'Django REST':name;
    el.append(logo,label);(pos?players:bench).append(el);cards.push(el);
  }
  const used=new Set();
  formation.forEach(pos=>{const item=source.find(e=>norm(e.dataset.name)===norm(pos[0]));if(item){card(item,pos);used.add(item);}});
  source.filter(e=>!used.has(e)).forEach(e=>card(e));
  const stages=['Goleiro • Banco de dados','Defesa • Infraestrutura e segurança','Meio-campo • Frontend','Ataque • Backend','Escalação completa'];
  const controls=board.querySelector('.stack-controls'), dots=board.querySelector('.stack-dots');
  const prev=controls.querySelector('[data-action=prev]'),next=controls.querySelector('[data-action=next]');
  let stage=4,timer=null,started=false;
  const stop=()=>{clearTimeout(timer);timer=null;};
  function show(n){stage=Math.max(0,Math.min(4,n));cards.forEach(c=>{const v=Number(c.dataset.stage);c.classList.toggle('is-hidden',v>stage);c.classList.toggle('is-current',v===stage);c.setAttribute('aria-hidden',String(v>stage));});board.querySelector('.stack-status').textContent=stages[stage];prev.disabled=stage===0;next.disabled=stage===4;[...dots.children].forEach((d,i)=>d.setAttribute('aria-current',String(i===stage)));}
  function manual(n){started=true;stop();show(n);}
  function play(){started=true;stop();show(0);if(matchMedia('(prefers-reduced-motion: reduce)').matches){show(4);return;}function advance(){if(stage<4){show(stage+1);if(stage<4)timer=setTimeout(advance,3000);}}timer=setTimeout(advance,3000);}
  stages.forEach((name,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',name);b.addEventListener('click',()=>manual(i));dots.append(b);});
  prev.addEventListener('click',()=>manual(stage-1));next.addEventListener('click',()=>manual(stage+1));controls.querySelector('[data-action=replay]').addEventListener('click',play);
  board.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();manual(stage+(e.key==='ArrowRight'?1:-1));}});
  let x=0,y=0;const field=board.querySelector('.stack-field');field.addEventListener('touchstart',e=>{x=e.changedTouches[0].clientX;y=e.changedTouches[0].clientY;},{passive:true});field.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy))manual(stage+(dx<0?1:-1));},{passive:true});
  board.classList.add('is-ready');controls.hidden=false;show(4);
  if('IntersectionObserver' in window){const observer=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting)){observer.disconnect();if(!started)play();}},{threshold:0.2});observer.observe(board);}else play();
})();
