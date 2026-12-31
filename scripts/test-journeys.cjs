// Verifica los recorridos de consulta en Chrome sin salir de WEC ni enviar mensajes.
'use strict';
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {phone}=require('../site_config.json');
const areas=require('../content/zonas.json');
const prices=require('../content/prices.json');
const laPlata=prices.provincia.find(area=>area.partidos.includes('La Plata'));
const priceInLaPlata='$'+(prices.pozo.base+laPlata.km*prices.movilidad_km).toLocaleString('es-AR');
const root=process.env.SITE || 'http://127.0.0.1:8381/';
const origin=new URL(root).origin;
const province='Provincia de Buenos Aires';
const caba='Capital Federal';
const paint='piscinas/servicios/pintura-de-piletas/';
const finish='albanileria/servicios/colocacion-de-porcelanato/';
const well='servicios/pozos-ciegos/';

async function check(browser,width) {
  const ctx=await browser.newContext({viewport:{width,height:825},isMobile:width<600,hasTouch:width<600,reducedMotion:'reduce'});
  await ctx.route('**/*',r=>new URL(r.request().url()).origin===origin?r.continue():r.abort());
  await ctx.addInitScript(()=>{window.open=href=>window.preview=href;});
  const p=await ctx.newPage();
  const errors=[];
  p.on('pageerror',error=>errors.push(error.message));
  p.setDefaultTimeout(90000);
  const field=s=>p.locator(s).first();
  const goto=path=>p.goto(root+path);
  const visit=async(sel,target)=>{
    await field(sel).click();
    await p.waitForURL(root+target);
    await p.waitForLoadState('load');
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width,target);
    assert.equal(await p.evaluate(()=>sessionStorage.getItem('wec-consulta')),null);
  };
  const checkPlace=async(district,town,form='#consulta-form')=>{
    for(const [key,val] of Object.entries({zona:district===caba?caba:province,partido:district===caba?'':district,localidad:town})){
      assert.equal(await field(form+' [name='+key+']').inputValue(),val,p.url()+' '+key);
    }
  };
  const preview=async(form='#consulta-form')=>{
    assert.equal(await p.evaluate(()=>window.preview),undefined);
    await field(form+' [type=submit]').click();
    const wa=new URL(await p.evaluate(()=>window.preview));
    assert.equal(wa.origin+wa.pathname,'https://wa.me/'+phone);
    return wa.searchParams.get('text');
  };
  const selectWork=async value=>{
    const which=await field('#area-work').evaluate((select,v)=>[...select.options].find(o=>o.value===v).index,value);
    await field('#area-work-picker').click();
    await field('#picker-list [data-index="'+which+'"]').click();
    assert.equal(await field('#area-work').inputValue(),value);
  };
  const pick=async(path,city)=>{
    await goto('zonas/');
    await selectWork('../'+path);
    await field('#area-query').fill(city);
    await visit('.match-links a',path);
  };
  await goto('zonas/');
  const services=await p.locator('#area-work optgroup option').evaluateAll(options=>options.map(o=>o.value.slice(3)));
  assert.equal(services.length,26);
  if(width===390) {
    for (const path of services) {
      await pick(path,'Villa Devoto');
      await checkPlace(caba,'Villa Devoto');
      assert.match(await field('.local-hero .eyebrow, .service-intro .eyebrow').innerText(),/villa devoto/i);
      await field('main .wa-link').click();
      assert.match(await preview(),/Villa Devoto \(CABA\)/);
    }
    await goto('zonas/');
    await selectWork('../'+well);
    const failed=await p.evaluate(areas=>{
      const bad=[],q=document.querySelector('#area-query');
      for(const area of Object.values(areas)){
        for(const town of area.towns) {
          q.value=town;q.dispatchEvent(new Event('input',{bubbles:true}));
          const links=Array.from(document.querySelectorAll('.match-links a'));
          if (!links.some(a=>a.dataset.district===area.name && a.dataset.town===town)) bad.push([town,area.name]);
        }
      }
      return bad;
    },areas);
    assert.deepEqual(failed,[]);
  }
  await goto('zonas/');
  await field('#area-query').fill('Villa Adelina');
  await selectWork('../'+paint);
  assert.equal(await p.locator('.match-links a').count(),2);
  await visit('.match-links [data-district="San Isidro"]',paint);
  await checkPlace('San Isidro','Villa Adelina');
  await visit('main a[href$="piscinas/calculadora/"]','piscinas/calculadora/');
  await checkPlace('San Isidro','Villa Adelina');
  for(const [key,val] of Object.entries({largo:'8',ancho:'4',bajo:'1,5'})) await field('#pool-quote [name='+key+']').fill(val);
  await field('#pool-quote .wa-link').click();
  const pool=await preview();
  assert(pool.includes('Villa Adelina, San Isidro') && pool.includes('68 m²'));
  await goto('piscinas/guias/pileta-pierde-agua-hasta-luz/');
  const guide=await field('h1').textContent();
  await visit('.article-header a[href$="#muestras"]','piscinas/#muestras');
  await field('.samples[data-choice=revestimiento] [data-name="Venecitas Arena"]').click();
  await field('.samples[data-choice=borde] [data-name="Gris"]').click();
  await field('.studio .wa-link').click();
  await field('#consulta-form .zone-option[data-value="'+caba+'"]').click();
  await field('#consulta-form [name=localidad]').fill('Flores');
  const sample=await preview();
  assert(sample.includes('Venecitas Arena · Borde gris') && sample.includes(guide) && !sample.includes('$'),sample);
  await pick(finish,'Paso del Rey');
  await visit('main a[href$="#medir-porcelanato"]','albanileria/#medir-porcelanato');
  await checkPlace('Moreno','Paso del Rey');
  assert.equal(await field('#surface option:checked').getAttribute('data-trade'),'porcelanato');
  await field('#ancho').fill('4');
  await field('#segunda').fill('3');
  await field('#surface .wa-link').click();
  const rooms=await preview();
  assert(rooms.includes('Paso del Rey, Moreno') && rooms.includes('12 m²'));
  await pick(well,'City Bell');
  await visit('main a[href$="#presupuesto"]','#presupuesto');
  await checkPlace('La Plata','City Bell','#quote');
  assert.equal(await field('#total').textContent(),'');
  await field('#depth').fill('4');
  await field('#compute').click();
  assert.equal(await field('#total').innerText(),priceInLaPlata);
  const sanitary=await preview('#quote');
  assert(sanitary.includes('City Bell, La Plata') && sanitary.includes(priceInLaPlata));
  await field('#quote .zone-option[data-value="'+caba+'"]').click();
  assert.equal(await field('#quote [name=localidad]').inputValue(),'');
  assert.equal(await p.locator('.chosen-location').count(),0);
  await goto('zonas/');
  await selectWork('../'+well);
  await visit('[data-area="tigre"]',well);
  await checkPlace('Tigre','');
  await goto('zonas/');
  await selectWork('../'+paint);
  await field('#area-query').fill('Paso del Rey');
  await visit('[data-map="moreno"] path',paint);
  await checkPlace('Moreno','Paso del Rey');
  await goto('zonas/la-plata/#localidad=City%20Bell');
  await visit('main a[href$="#calcular-tendido"]','#calcular-tendido');
  await checkPlace('La Plata','City Bell','#quote');
  await goto('zonas/moreno/');
  await field('.town-picker input').fill('Texto no incluido en el listado');
  await visit('main a[href$="servicios/evaluacion-de-pozos/"]','servicios/evaluacion-de-pozos/');
  await checkPlace('Moreno','');
  await field('main .wa-link').click();
  assert(await field('#consulta-form .inline-link').isHidden());
  await goto('guias/pozo-de-bombeo-cloacal/');
  await field('main .wa-link').click();
  assert(await field('#consulta-form .inline-link').isHidden());
  const description=field('#consulta-form [name=detalle]');
  const example=await description.getAttribute('placeholder');
  assert(example && await description.inputValue()==='');
  assert(await description.evaluate(t=>t.scrollHeight<=t.clientHeight+2));
  await field('#consulta-form .zone-option[data-value="'+caba+'"]').click();
  await field('#consulta-form [name=localidad]').fill('Caballito');
  const message=await preview();
  assert(message.includes(await field('h1').textContent()) && !message.includes(example));
  await pick('servicios/camaras-septicas/','Villa Devoto');
  await field('main .wa-link').click();
  await visit('#consulta-form .inline-link','#calcular-camara');
  await checkPlace(caba,'Villa Devoto','#quote');
  assert.equal(await field('#quote [name=camara]').inputValue(),'septica');
  await goto('guias/cuanto-cuesta-pozo-ciego/');
  const title=await field('h1').textContent();
  await visit('.article-header a[href$="#presupuesto"]','#presupuesto');
  await field('#depth').fill('4');await field('#compute').click();
  await field('#quote .zone-option[data-value="'+caba+'"]').click();
  await field('#quote [name=localidad]').fill('Belgrano');
  assert((await preview('#quote')).includes(title));
  await goto('zonas/');
  await selectWork('../'+paint);
  await field('#area-query').fill('Villa Devoto');
  await selectWork('');
  await visit('.match-links a','zonas/caba/#localidad=Villa%20Devoto');
  await checkPlace(caba,'Villa Devoto');
  await goto('guias/precio-pozo-ciego-y-camara-septica/');
  const pairTitle=await field('h1').textContent();
  const pairExample=await field('.article-body').innerText();
  await visit('.article-header a[href$="#calcular-pozo-y-camara"]','#calcular-pozo-y-camara');
  assert.equal(await field('#quote [name=camara]').inputValue(),'septica');
  assert(!await field('#quote [name=sinPozo]').isChecked());
  assert.equal(await field('#depth').inputValue(),'');
  await field('#depth').fill('4');
  await field('#quote [name=diametro]').fill('1,20');
  await field('#compute').click();
  assert(pairExample.includes(await field('#total').innerText()));
  await field('#tierra').fill('3');
  await field('#cemento').fill('2');
  await field('#compute').click();
  await field('#quote .zone-option[data-value="'+province+'"]').click();
  await field('#quote .district .choice-trigger').click();
  await field('#wec-picker .picker-search').fill('mor');
  await p.locator('#picker-list [role=option]:visible').filter({hasText:'Moreno'}).click();
  await field('#quote [name=localidad]').fill('Paso del Rey');
  const pairPrice=await field('#total').innerText();
  assert(pairPrice && pairExample.includes(pairPrice));
  const pairText=await preview('#quote');
  assert(pairText.includes(pairTitle) && pairText.includes(pairPrice));
  await p.addInitScript(()=>{Object.defineProperty(window,'sessionStorage',{get(){throw new Error('almacenamiento bloqueado');}})});
  await goto('zonas/');
  await selectWork('../'+paint);
  await field('#area-query').fill('Devoto');
  await field('#area-query').press('Enter');
  await p.waitForURL(root+paint);
  await field('main .wa-link').click();
  assert.equal(await field('#consulta [name=zona]').inputValue(),'');
  assert.deepEqual(errors,[]);
  await ctx.close();
  console.log(width+' px · recorridos verificados');
}
(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true,timeout:90000});
  try {for (const width of (process.env.WIDTHS || '390,320,1366').split(',').map(Number)) await check(browser,width);}
  finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
