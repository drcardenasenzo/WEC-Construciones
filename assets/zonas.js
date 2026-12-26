'use strict';
(() => {
  const page=document.querySelector('.local-page,.trade-page');
  const query=document.getElementById('area-query');
  const norm=text=>text.toLocaleLowerCase('es').normalize('NFD').replace(/[\u0300-\u036f]/g,'')
    .replace(/[^a-z\d]+/g,' ').replace(/\bgral\b/g,'general').trim();
  if (query) {
    const work=document.getElementById('area-work');
    const panel=document.getElementById('area-matches');
    const results=panel.querySelector('.match-links');
    const message=panel.querySelector('[role=status]');
    const empty=panel.querySelector('.unknown-place');
    const map=document.querySelector('.region-map');
    const caption=document.querySelector('#map-caption span');
    const initial=caption.textContent;
    const entries=[...document.querySelectorAll('.area-entry')].map(link=>{
      const names=link.dataset.locations.split('|');
      const [district]=names;
      return {link,district,names,terms:names.map(norm),region:document.querySelector('[data-map="'+link.dataset.area+'"]'),
        href:link.getAttribute('href'),subject:link.querySelector('span').textContent};
    });
    let chosen=[];
    const mark=(group=chosen)=> {
      for (const entry of entries) entry.region.classList.toggle('is-current',group.includes(entry));
      caption.textContent=group.length===1 ? group[0].district : initial;
    };
    for (const entry of entries) {
      const highlight=()=>mark([entry]);
      entry.region.addEventListener('pointerenter', highlight);
      entry.region.addEventListener('pointerleave',()=>mark());
      entry.link.addEventListener('focus',highlight);
      entry.link.addEventListener('blur',()=>mark());
    }
    const coverageLink=empty.querySelector('.wa-link');
    const general=coverageLink.dataset.topic;
    function chooseWork() {
      const label=work.value ? work.selectedOptions[0].textContent : '';
      coverageLink.dataset.topic=label ? label+' · consultar cobertura' : general;
      for(const {link,region,href,subject} of entries) {
        link.querySelector('span').textContent=label||subject;
        for(const anchor of [link,region]) {
          anchor.setAttribute('href',work.value||href);
          if(work.value) anchor.dataset.district=link.dataset.partido;
          else delete anchor.dataset.district;
        }
      }
      update();
    }
    // Si la zona no tiene página propia, conservar la búsqueda al consultar cobertura.
    coverageLink.addEventListener('click',()=>{
      const {zona,partido,localidad}=document.getElementById('consulta-form').elements;
      zona.value='Provincia de Buenos Aires';
      zona.dispatchEvent(new Event('input',{bubbles:true}));
      partido.value=/\b(?:brandsen|jeppener)\b/.test(norm(query.value))?'Brandsen':'Otro partido';
      partido.dispatchEvent(new Event('input',{bubbles:true}));
      localidad.value=query.value.trim().slice(0,70);
    });
    function update() {
      for(const {link,region} of chosen) {
        delete link.dataset.town;
        delete region.dataset.town;
      }
      chosen=[];
      mark();
      results.replaceChildren();
      const term=norm(query.value);
      panel.hidden=!term;
      map.classList.toggle('filtered',!!term);
      if (!term) return;
      const words=term.split(' ').filter(w=>!['los','del','de','la','en','el','las','barrio','partido'].includes(w));
      const matches=[];
      for(const entry of entries) {
        const {terms}=entry;
        const exact=terms.indexOf(term);
        const starts=terms.findIndex(t=>t.startsWith(term));
        const partial=terms.findIndex(t=>t.includes(term));
        const wordsIn=i=>words.every(w=>terms[i].split(' ').some(v=>v.startsWith(w)));
        const samePlace=words.length?terms.findIndex((_,i)=>wordsIn(i)):-1;
        const hit=[exact,starts,partial,samePlace].find(i=>i>=0);
        const combined=words.length && words.every(word=>terms.some(t=>t.split(' ').some(v=>v.startsWith(word))));
        if (hit===undefined && !combined) continue;
        let score=exact===0?0:exact>0?1:starts>=0?2:samePlace>=0?3:partial>=0?4:5;
        matches.push({entry,hit:hit??0,score});
      }
      matches.sort((a,b)=>a.score-b.score||a.entry.district.localeCompare(b.entry.district,'es'));
      let shown=matches;
      if(matches.some(m=>m.score<2)) shown=matches.filter(m=>m.score<2);
      empty.hidden=shown.length!==0;
      message.textContent=shown.length>1?shown.length+' zonas posibles. Elegí la que figura en tu domicilio.':
        shown.length?'Encontramos esta zona.':'No hay una coincidencia exacta.';
      for (const {entry,hit} of shown){
        const a=document.createElement('a');
        const towns=entry.names.slice(1,Number(entry.link.dataset.towns)+1);
        const city=hit>0 ? towns[hit-1] || '' : towns.find(name=>norm(name)===term) || '';
        a.href=entry.link.href;
        a.textContent=city && norm(city)!==norm(entry.district)?city+' · '+entry.district:entry.district;
        if(work.value) {
          a.dataset.district=entry.link.dataset.partido;
          if(city) for(const anchor of [a,entry.region,entry.link]) anchor.dataset.town=city;
        } else if(city) a.hash='localidad='+encodeURIComponent(city);
        results.append(a);
        chosen.push(entry);
      }
      mark();
      if(!shown.length)map.classList.remove('filtered');
    }
    query.addEventListener('input',update);
    work.addEventListener('change',chooseWork);
    query.addEventListener('keydown',e=>{
      if(e.key==='Enter' && !panel.hidden && results.children.length===1) {
        e.preventDefault(); results.firstElementChild.click();
      }
    });
    window.addEventListener('pageshow',chooseWork);
    chooseWork();
  }
  if (!page) return;
  const district=page.dataset.district;
  const form=document.getElementById('consulta-form');
  const {zona,partido,localidad}=form.elements;
  const picker=page.querySelector('.town-picker input');
  const control=page.querySelector('.brief-controls');
  const localLink=page.querySelector('.local-brief .wa-link');
  const topic=localLink.dataset.topic;
  const related=[...document.querySelectorAll('.wa-link')].filter(a=>a.dataset.topic===topic);
  const baseHref=localLink.href;
  const activities=[...control.querySelectorAll('[type=checkbox]')];
  const selectedTown=new URLSearchParams(location.hash.slice(1)).get('localidad');
  const capital=district==='Capital Federal';
  const isSame=()=>capital ? zona.value===district : zona.value==='Provincia de Buenos Aires' && partido.value===district;
  function selectDistrict() {
    if (!district) return;
    if (!isSame()) {
      zona.value=capital?district:'Provincia de Buenos Aires';
      zona.dispatchEvent(new Event('input',{bubbles:true}));
      if(!capital) {
        partido.value=district;
        partido.dispatchEvent(new Event('input',{bubbles:true}));
      }
    }
    localidad.value=picker.value.trim();
  }
  if(picker && selectedTown && [...picker.list.options].some(o=>o.value===selectedTown))picker.value=selectedTown;
  function updateBrief() {
    const steps=activities.filter(o=>o.checked).map(o=>o.value);
    const detail=topic+(steps.length?' · '+steps.join(' · '):'');
    const url=new URL(baseHref);
    url.searchParams.set('text','Hola, me contacto desde WEC Construcciones. Me interesa '+detail+'.');
    for(const link of related) {
      link.dataset.topic=detail;
      link.href=url.href;
    }
  }
  control.hidden=false;
  control.addEventListener('input',updateBrief);
  picker?.addEventListener('input',selectDistrict);
  localidad.addEventListener('input',()=>{if(picker && isSame())picker.value=localidad.value});
  const examples={
    s:'Ej. Necesito revisar el recorrido de la cañería del baño.',
    a:'Ej. Hay humedad y se desprendió el revoque.',
    p:'Ej. Se levantó la pintura de los escalones.'
  };
  const titles={s:'Consultá por tu obra sanitaria',a:'Consultá por tu obra',p:'Consultá por tu pileta'};
  document.querySelectorAll('.wa-link').forEach(link=>link.addEventListener('click',()=>{
    const trade=link.closest('.other-local') ? link.dataset.placement.slice(-1) : page.dataset.trade;
    form.elements.detalle.placeholder=page.classList.contains('trade-page')
      ? 'Ej. Tengo fotos del sector y las medidas aproximadas.' : examples[trade];
    form.querySelector('h2').textContent=titles[trade];
    const calculator=form.querySelector('.inline-link');
    if (!calculator) return;
    const tool=page.querySelector('.other-work a[href*="#calcular-"],.local-story a[href*="#calcular-"],.local-story a[href$="#presupuesto"]');
    calculator.hidden=trade!=='s' || !tool;
    if (!calculator.hidden) {
      calculator.href=tool.href;
      calculator.textContent=tool.textContent;
    }
  }));
  window.addEventListener('pageshow',()=>{if(!zona.value)selectDistrict();updateBrief()});
  selectDistrict();
  updateBrief();
})();
