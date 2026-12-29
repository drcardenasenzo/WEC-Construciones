// Prueba los controles de WEC. El navegador captura la URL, sin abrir ni enviar un WhatsApp.
'use strict';
const {chromium,webkit}=require('playwright');
const assert=require('node:assert/strict');
const {phone}=require('../site_config.json');
const base=new URL(process.env.SITE||'http://127.0.0.1:8381/');
const widths=(process.env.WIDTHS||'320,390,768,1024,1366').split(',').map(Number);
const safari=process.env.ENGINE==='webkit';
const pages=['','piscinas/','albanileria/','guias/pozo-ciego-desmoronado/'];
const capital='Capital Federal',province='Provincia de Buenos Aires';

async function check(browser,width){
  const mobile=width<800;
  const ctx=await browser.newContext({
    viewport:{width,height:width<360?568:820},isMobile:mobile,hasTouch:mobile,
    locale:'es-AR',reducedMotion:'reduce',deviceScaleFactor:1
  });
  await ctx.route('**/*',r=>new URL(r.request().url()).origin===base.origin?r.continue():r.abort());
  await ctx.addInitScript(()=>{window.captured=[];window.open=link=>{window.captured.push(link)}});
  const p=await ctx.newPage();
  p.setDefaultTimeout(18000);
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  const tick=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))));
  const one=s=>p.locator(s).first();
  const activate=async target=>{
    const el=typeof target==='string'?one(target):target;
    if(mobile) await el.tap();else await el.click();
  };
  const go=async sel=>{
    await p.evaluate(s=>{
      if(typeof s==='string')document.querySelector(s).scrollIntoView({block:'center',behavior:'instant'});
      else scrollTo({top:s*document.body.scrollHeight,behavior:'instant'});
    },sel);
    await tick();
    const error=await p.evaluate(()=>{
      const a=document.querySelector('a.floating'),rect=a.getBoundingClientRect();
      if (rect.width<44||rect.height<44||rect.left<0||rect.right>innerWidth+1||
        rect.top<0||rect.bottom>innerHeight+1||getComputedStyle(a).opacity==='0')return 'fuera de pantalla';
      if(!a.contains(document.elementFromPoint(rect.x+rect.width/2,rect.y+rect.height/2)))return 'tapado';
      if(document.documentElement.scrollWidth>innerWidth+1)return 'ancho';
      for(const el of document.querySelectorAll('.brand,.mobile-nav summary,.desktop-nav,.faq summary,.cya,.submit,.actions a')){
        if(el.closest('[inert]')) continue;
        const b=el.getBoundingClientRect();
        if(b.width && b.height && b.right>rect.left+1 && b.left<rect.right-1 &&
           b.bottom>rect.top+1 && b.top<rect.bottom-1 && !a.classList.contains('docked'))return 'sobre '+el.className;
      }
      const header=[...document.querySelectorAll('.brand,.desktop-nav,.floating.docked,.mobile-nav summary')]
        .map(el=>el.getBoundingClientRect()).filter(b=>b.width);
      if(header.some((b,i)=>b.right>innerWidth+1||b.left<0||(i && header[i-1].right>b.left+1)))return 'encabezado';
      return '';
    });
    assert.equal(error,'',p.url()+' ('+width+', '+sel+') '+error);
  };
  let opened=0;
  for(const route of pages){
    const res=await p.goto(new URL(route,base).href,{waitUntil:'domcontentloaded'});
    assert(res.ok());
    await p.evaluate(()=>document.fonts.ready);
    assert.equal(await p.locator('.floating').count(),1);
    assert.equal(await one('.floating').evaluate(a=>getComputedStyle(a,'::after').animationName),'none');
    assert.equal(await p.locator('a[href^="tel:"]').evaluateAll((links,n)=>links.some(el=>el.href.replace(/\D/g,'').endsWith(n)),phone.slice(-8)),false);
    assert(!new RegExp(phone.slice(-8).split('').join('\\D{0,3}')).test(await p.locator('body').innerText()));
    for (const target of [0,0.25,0.5,0.75,1]) await go(target);
    if(!route)await go('#quote');
    const faq=p.locator('.faq details');
    const n=await faq.count();
    if(route.includes('guias/')){
      await go('#publicidad');
    } else {
      assert(n>=5);
      for(let i=0;i<n;i++){
        const current=faq.nth(i);
        await current.evaluate(el=>el.querySelector('summary').scrollIntoView({block:'center',behavior:'instant'}));
        await tick();
        await activate(current.locator('summary'));
        await tick();
        assert.equal(await p.locator('.faq details[open]').count(),1);
        assert(await current.evaluate(d=>d.open));
        opened++;
      }
      await activate(faq.nth(n-1).locator('summary'));
      await tick();
      assert.equal(await p.locator('.faq details[open]').count(),0);
      await go('.faq');
    }
    if(await one('.mobile-nav summary').isVisible()){
      await activate('.mobile-nav summary');
      await tick();
      assert(await one('.mobile-nav').evaluate(el=>el.open));
      assert(await one('.floating').evaluate(el=>el.classList.contains('docked')));
    }
    await activate('.floating');
    const modal=one('#consulta'),popup=one('#wec-picker');
    const send='#consulta-form [type="submit"]', district='#consulta .district .choice-trigger';
    const pba='#consulta [data-value="'+province+'"]';
    const search=one('#wec-picker .picker-search');
    const town=one('#consulta input[name=localidad]');
    assert(await modal.isVisible());
    assert.equal(await p.locator('#consulta select:visible').count(),0);
    assert.equal(await p.locator('#consulta .zone-option:visible').count(),2);
    await activate(send);
    assert(await one('#consulta .place-error').isVisible());
    await activate(pba);
    await activate(send);
    assert.match(await one('#consulta .place-error').innerText(),/partido/i);
    assert.equal(await p.evaluate(()=>window.captured.length),0);
    await activate(district);
    assert(await popup.isVisible());
    await tick();
    const before=await search.boundingBox();
    await search.fill('noexiste');
    assert(await one('.picker-empty').isVisible());
    assert(await one('.picker-other').isVisible());
    if(!route){
      await activate('.picker-other');
      assert.equal(await one('#consulta .town-title').innerText(),'Localidad y partido');
      await activate(district);
    }
    await search.fill('mor');
    assert.equal(await one('#picker-list [role=option]:visible').innerText(),'Moreno');
    assert(Math.abs((await search.boundingBox()).y-before.y)<2,'La búsqueda se movió');
    await search.press('Escape');
    await tick();
    assert(!await popup.isVisible()&&await modal.isVisible());
    await activate(district);
    await search.fill('jose c paz');
    assert.equal(await p.locator('#picker-list [role=option]:visible').count(),1);
    if(mobile)await activate('#picker-list [role=option]:visible');
    else await search.press('Enter');
    assert.equal(await one(district).innerText(),'José C. Paz');
    assert(!await popup.isVisible());
    await town.fill('Centro');
    await activate(pba);
    assert.equal(await town.inputValue(),'Centro');
    await one('#consulta [name=detalle]').fill('Consulta de prueba');
    await activate(send);
    const msg=async()=>{
      const link=new URL(await p.evaluate(()=>window.captured.at(-1)));
      assert.equal(link.origin,'https://wa.me');
      assert.equal(link.pathname,'/'+phone);
      return link.searchParams.get('text');
    };
    const text=await msg();
    assert.match(text,/^\*WEC · /);
    for(const word of ['Centro, José C. Paz (PBA)','*Consulta*','Consulta de prueba']) assert(text.includes(word),text);
    if(route.includes('guias/'))assert(text.includes(await one('h1').textContent()));
    await one(pba).press('ArrowLeft');
    assert.equal(await one('#consulta [aria-checked=true]').getAttribute('data-value'),capital);
    assert(!await one(district).isVisible());
    assert.equal(await town.inputValue(),'');
    await town.fill('Flores');
    await activate(send);
    const second=await msg();
    assert(second.includes('Flores (CABA)')&&!second.includes('José C. Paz'));
    assert.equal(await p.evaluate(()=>window.captured.length),2);
    await activate('#consulta .close');
    assert(!await modal.isVisible());
    assert(!await one('.mobile-nav').evaluate(el=>el.open));
    await go(0);
  }
  await p.emulateMedia({reducedMotion:'no-preference'});
  await tick();
  const motion=()=>one('.floating').evaluate(el=>({
    ring:getComputedStyle(el,'::after').animationName,
    wave:getComputedStyle(el.querySelector('svg')).animationName,
    time:el.querySelector('svg').getAnimations()[0]?.currentTime
  }));
  const start=await motion();
  assert.equal(start.ring,'wa-ring');
  assert.equal(start.wave,'wa-wave');
  await tick();
  assert((await motion()).time>start.time);
  assert.deepEqual(errors,[]);
  console.log(safari?'WebKit':'Chrome',width,'OK ·',opened,'preguntas ·',pages.length*2,'consultas simuladas');
  await ctx.close();
}

(async()=>{
  const browser=safari?await webkit.launch():await chromium.launch({channel:'chrome',headless:true});
  try{for(const width of widths)await check(browser,width);}finally{await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
