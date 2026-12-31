// El navegador recibe archivos locales con el dominio de producción simulado.
// Interceptamos la medición y WhatsApp antes de que puedan salir a la red.
'use strict';
const assert=require('node:assert/strict');
const path=require('node:path');
const {chromium,webkit}=require('playwright');
const {base_url,phone}=require('../site_config.json');
const root=path.resolve(__dirname,'..');
const apex=base_url.replace('www.','');
const preview='https://preview.example.test';
const ids=new Set();
const uuid=/^[\da-f]{8}-[\da-f]{4}-4[\da-f]{3}-[89ab][\da-f]{3}-[\da-f]{12}$/;

async function check(browser) {
  const ctx=await browser.newContext({viewport:{width:390,height:845},isMobile:true,hasTouch:true,
    reducedMotion:'reduce',serviceWorkers:'block',locale:'es-AR'});
  await ctx.route('**/*',route=>{
    const {origin,pathname}=new URL(route.request().url());
    if (![base_url,apex,preview].includes(origin)) return route.abort();
    const file=path.join(root,pathname,pathname.endsWith('/')?'index.html':'');
    if (!file.startsWith(root+path.sep) || !/\.(html|css|js|woff2)$/.test(file)) return route.abort();
    return route.fulfill({path:file});
  });
  await ctx.addInitScript(()=>{
    window.events=[];
    window.previews=[];
    window.open=href=>window.previews.push(href);
    window.fetch=(url,options)=>{
      window.events.push({url,...options});
      return Promise.reject(new Error('Sin red'));
    };
  });
  const page=await ctx.newPage();
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.setDefaultTimeout(18000);
  const go=route=>page.goto(new URL(route,base_url).href);
  const events=()=>page.evaluate(()=>window.events);
  const count=async n=>assert.equal((await events()).length,n,page.url());
  const storage=()=>page.evaluate(()=>JSON.parse(localStorage.getItem('wec-visitante')));
  const click=sel=>page.locator(sel).first().click();
  const enter=async(form='#consulta-form')=>{
    await click(form+' [data-value="Capital Federal"]');
    await page.fill(form+' [name=localidad]','Localidad privada');
    await page.fill(form+' [name=nombre]','Nombre privado');
    if (form==='#consulta-form') await page.fill(form+' [name=detalle]','Texto privado');
    await click(form+' [type=submit]');
    const target=new URL(await page.evaluate(()=>window.previews.at(-1)));
    assert.equal(target.origin+target.pathname,'https://wa.me/'+phone);
    assert(target.searchParams.get('text').includes('Nombre privado'));
  };
  const verify=async(index,kind,source,route,via='')=>{
    const request=(await events())[index];
    assert(request,'Falta evento '+index+' en '+page.url());
    const {body,...options}=request;
    assert.deepEqual(options,{
      url:'https://panel.wecconstrucciones.com.ar/evento',method:'POST',keepalive:true,
      credentials:'omit',referrerPolicy:'no-referrer',headers:{'Content-Type':'text/plain'},redirect:'error'
    });
    const event=JSON.parse(body);
    const {id,visitor,flow}=event;
    for (const key of [id,visitor,flow]) assert.match(key,uuid);
    assert(!ids.has(id));
    ids.add(id);
    assert.deepEqual(event,{id,visitor,flow,kind,source,path:route,via});
    return event;
  };
  const direct=async(selector,type,button,ctrlKey=false)=>page.evaluate(({selector,type,button,ctrlKey})=>{
    // Cancelar en window, una vez comprobada la escucha en document.
    window.addEventListener(type,e=>e.preventDefault(),{once:true});
    document.querySelector(selector).dispatchEvent(new MouseEvent(type,{button,ctrlKey,bubbles:true,cancelable:true}));
  },{selector,type,button,ctrlKey});

  const guide='/guias/cuanto-cuesta-pozo-ciego/';
  await go(guide+'index.html?dato=privado#ubicacion');
  assert.equal(await storage(),null);
  await direct('.cya-chat','click',0,true);
  await direct('.floating','auxclick',2);
  await count(0);
  await click('.floating');
  const opened=await verify(0,'open','floating',guide);
  const record=await storage();
  assert.equal(record.id,opened.visitor);
  assert(Math.abs(record.until-Date.now()-90*86400000)<10000);
  await click('#consulta [type=submit]');
  await count(1);
  assert.equal(await page.evaluate(()=>window.previews.length),0);
  await page.evaluate(()=>{window.gtag=()=>{throw Error('Etiqueta bloqueada')}});
  await enter();
  await count(2);
  const clicked=await verify(1,'click','floating',guide);
  assert.equal(clicked.flow,opened.flow);
  assert.equal(clicked.visitor,opened.visitor);
  await click('#consulta .close');
  await click('.article-checklist .wa-link');
  assert.notEqual((await verify(2,'open','article',guide)).flow,opened.flow);
  await click('#consulta .close');
  await count(3);
  await Promise.all([
    page.waitForURL(base_url+'/#presupuesto'),
    click('.article-header a[href$="#presupuesto"]')
  ]);
  await click('#compute');
  await count(0);
  await page.fill('#depth','4');
  await click('#compute');
  await click('#compute');
  await click('#quote [type=submit]');
  await count(1);
  const quote=await verify(0,'open','calculator','/',guide);
  assert.equal(quote.visitor,opened.visitor);
  await click('.floating');
  await enter('#quote');
  await count(2);
  assert.equal((await verify(1,'click','calculator','/',guide)).flow,quote.flow);
  assert.deepEqual(await storage(),record);

  await page.evaluate(()=>localStorage.setItem('wec-visitante',JSON.stringify({id:crypto.randomUUID(),until:1})));
  await go('/piscinas/calculadora/');
  await click('#pool-quote .wa-link');
  await enter();
  await count(2);
  const pool=await verify(0,'open','piscinas-calculo','/piscinas/calculadora/');
  assert.notEqual(pool.visitor,opened.visitor);
  assert.equal((await verify(1,'click','piscinas-calculo','/piscinas/calculadora/')).flow,pool.flow);

  await go(apex+'/albanileria/');
  await direct('.floating svg','click',0,true);
  await direct('.floating','auxclick',1);
  await count(2);
  assert.equal(await storage(),null);
  const shortcut=await verify(0,'click','directo','/albanileria/');
  assert.notEqual((await verify(1,'click','directo','/albanileria/')).flow,shortcut.flow);
  await page.evaluate(()=>Object.defineProperty(window,'localStorage',{get(){throw Error('Bloqueado')}}));
  await click('#surface .wa-link');
  await enter();
  await count(4);
  const masonry=await verify(2,'open','albanileria-medidas','/albanileria/');
  const final=await verify(3,'click','albanileria-medidas','/albanileria/');
  assert.equal(masonry.flow,final.flow);
  assert.equal(masonry.visitor,final.visitor);

  for(const route of [preview+'/','/404/']){
    await go(route);
    await click('.floating');
    await enter();
    await count(0);
  }
  assert.deepEqual(errors,[]);
  await ctx.close();
}

(async()=>{
  const safari=process.env.ENGINE==='webkit';
  const browser=safari?await webkit.launch():await chromium.launch({channel:'chrome'});
  try {
    await check(browser);
    console.log(safari?'WebKit':'Chrome',ids.size,'eventos de WEC verificados sin enviar consultas ni métricas.');
  } finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1});
