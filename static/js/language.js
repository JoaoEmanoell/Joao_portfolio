(() => {
 const translations = {
 'Desenvolvedor Python':'Python Developer',
 'Desenvolvo aplicações web com Python, Django e bancos de dados. Busco transformar regras de negócio em soluções úteis, organizadas e confiáveis.':'I develop web applications with Python, Django and databases, turning business rules into useful, organized and reliable solutions.',
 'Gestão de equipes, escalas, folgas e feriados.':'Team management, shift scheduling, days off and holidays.',
 'Sistema de gestão de estoque com dashboard e API REST.':'Inventory management system with dashboard and REST API.',
 'Carros — Sistema de Gestão de Veículos':'Cars — Vehicle Management System',
 'Aplicação web para cadastro, consulta e gerenciamento de veículos.':'Web application for registering, browsing and managing vehicles.',
 'Nome:':'Name:', 'Mensagem:':'Message:', 'E-mail:':'Email:',
 'Mensagem recebida!':'Message received!', 'Aguarde um minuto antes de enviar novamente.':'Please wait one minute before sending again.',
 'Goleiro • Banco de dados':'Goalkeeper • Database', 'Defesa • Infraestrutura e segurança':'Defense • Infrastructure and security', 'Meio-campo • Frontend':'Midfield • Frontend', 'Ataque • Backend':'Attack • Backend', 'Escalação completa':'Full lineup'
 };
 const nodes = [...document.querySelectorAll('[data-en], [data-dynamic], .portrait small, label, [role=status], .errorlist li')];
 const originals = new Map(nodes.map(n=>[n,n.textContent]));
 let lang='pt';
 const status=document.querySelector('.stack-status');
 function translateStatus(){if(!status)return; const t=status.textContent.trim(); const v=lang==='en'?translations[t]:Object.keys(translations).find(k=>translations[k]===t); if(v&&v!==t)status.textContent=v;}
 function apply(value){lang=value==='en'?'en':'pt';document.documentElement.lang=lang==='en'?'en':'pt-BR';
 nodes.forEach(n=>{const original=originals.get(n);n.textContent=lang==='en'?(n.dataset.en||translations[original.trim()]||original):original;});
 document.querySelectorAll('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.lang===lang)));
 const hero=document.querySelector('[data-hero]');if(hero){if(!hero.dataset.pt)hero.dataset.pt=hero.textContent;hero.textContent=lang==='en'?'Hello, I am João Emanoel, a Python developer focused on web applications, APIs and automation.':hero.dataset.pt;}
 document.title=lang==='en'?'João Dev | Portfolio':'João Dev | Portfólio';translateStatus();
 try{localStorage.setItem('portfolio-language',lang);}catch(e){}
 }
 if(status)new MutationObserver(translateStatus).observe(status,{childList:true,characterData:true,subtree:true});
 document.querySelectorAll('[data-lang]').forEach(b=>b.addEventListener('click',()=>apply(b.dataset.lang)));
 let saved='pt';try{saved=localStorage.getItem('portfolio-language')||'pt';}catch(e){}apply(saved);
})();
