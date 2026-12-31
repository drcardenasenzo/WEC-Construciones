// Probá el circuito hasta la vista previa de WhatsApp. Nunca envía mensajes.
'use strict';
const {chromium,webkit}=require('playwright');
const assert=require('node:assert/strict');
const {phone}=require('../site_config.json');
const prices=require('../content/prices.json');
const base=new URL(process.env.SITE || 'http://127.0.0.1:8381/');
const widths=(process.env.WIDTHS || '320,390,768,1024,1366').split(',').map(Number);
const webkitMode=process.env.ENGINE==='webkit';
const money=n=>'$'+n.toLocaleString('es-AR');
const folder=process.env.SHOTS;
const pba='Provincia de Buenos Aires';
const caba='Capital Federal';
const deadline=90000;
const alerts=[];
async function test(browser,width) {
  const mobile=width<660;
  const ctx=await browser.newContext({viewport:{width,height:width<360?640:850},isMobile:mobile,hasTouch:mobile,
    locale:'es-AR',reducedMotion:'reduce',deviceScaleFactor:1});
  await ctx.route('**/*',r=>new URL(r.request().url()).origin===base.origin?r.continue():r.abort());
  await ctx.addInitScript(()=>{window.open=href=>window.preview=href});
  const p=await ctx.newPage();
  p.setDefaultTimeout(deadline);
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.on('response',r=>{if (r.status()>=400 && new URL(r.url()).origin===base.origin) errors.push(r.status()+' '+r.url());});
  const el=sel=>p.locator(sel).first();
  const input=(form,key)=>el(form+' [name="'+key+'"]');
  const fill=(form,key,value)=>input(form,key).fill(value);
  const choose=async(form,key,value)=>{
    const field=input(form,key);
    assert(await field.isHidden(),'El menú debe usar el selector propio');
    if(key==='zona'){
      await use(form+' .zone-option[data-value="'+value+'"]');
      assert.equal(await el(form+' .zone-option[aria-checked=true]').getAttribute('data-value'),value);
    } else {
      const index=await field.evaluate((e,v)=>[...e.options].find(o=>o.value===v).index,value);
      await use(form+' [name='+key+'] + .choice-trigger');
      await use('#picker-list [data-index="'+index+'"]');
      assert(await el('#wec-picker').isHidden());
    }
    assert.equal(await field.inputValue(),value);
  };
  const content=sel=>el(sel).innerText();
  const use=async sel=>{const item=el(sel); await item.scrollIntoViewIfNeeded();if(mobile)await item.tap();else await item.click()};
  const goto=async path=>{
    await p.goto(new URL(path,base).href,{waitUntil:'domcontentloaded'});
    await p.evaluate(()=>document.fonts.ready);
  };
  const snap=async (name,selector)=>{
    if(!folder) return;
    await el(selector).screenshot({path:folder+'/'+(webkitMode?'safari':'chrome')+'-'+width+'-'+name+'.png',animations:'disabled',style:'.header,.skip-link,.floating{visibility:hidden!important}'});
  };
  const layout=async (tag,selector)=>{
    const errors=await el(selector).evaluate(node=>{
      const issues=[];
      if (document.documentElement.scrollWidth>innerWidth+1) issues.push('desborde de la página');
      for (const e of node.querySelectorAll('button,input,select,textarea,.button,dd,output,.surface-cost strong')) {
        const rect=e.getBoundingClientRect();
        if (rect.width<1 || rect.height<1) continue;
        const name=e.name||e.id||e.className;
        if (rect.x<-1 || rect.right>innerWidth+1 || (e.scrollWidth>e.clientWidth+1 && !e.matches('select'))) issues.push('ancho de '+name);
        if (e.matches('button,.button,input:not([type=checkbox]),select,textarea') && rect.height<43) issues.push('alto de '+name);
        const s=getComputedStyle(e);
        if (e.matches('select,input:not([type=checkbox]),textarea') && parseFloat(s.fontSize)<16) issues.push('texto de '+name);
        if (e.matches('select')) {
          const c=document.createElement('canvas').getContext('2d');
          c.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;
          const available=e.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight);
          const cut=[...e.options].filter(o=>c.measureText(o.text).width>available+1).map(o=>o.text);
          if (cut.length) issues.push('opciones de '+name+' ('+available+'px) '+cut.join(' / '));
        }
      }
      return issues;
    });
    if(errors.length) {console.log(width,tag,errors);alerts.push([width,tag,errors]);}
  };
  // Alinear el envío con el botón flotante y comprobar que ambos sigan siendo utilizables.
  const unobstructed=async selector=>{
    const clear=await el(selector).evaluate(async button=>{
      const floating=document.querySelector('.floating');
      const middle=el=>el.getBoundingClientRect().top+el.offsetHeight/2;
      const frame=()=>new Promise(done=>requestAnimationFrame(done));
      const y=middle(document.querySelector('.wa-rest'));
      scrollBy(0,middle(button)-y);
      await frame();await frame();await frame();
      const a=button.getBoundingClientRect(),b=floating.getBoundingClientRect();
      if (b.width<44 || b.height<44 || !document.elementFromPoint(b.x+b.width/2,b.y+b.height/2)?.closest('.floating')) return false;
      return a.right<=b.left || b.right<=a.left || a.bottom<=b.top || b.bottom<=a.top;
    });
    assert(clear,'WhatsApp flotante se superpone con '+selector+' a '+width+' px');
  };
  const preview=async form=>{
    await p.evaluate(()=>{window.preview=null});
    await use(form+' [type=submit]');
    const url=await p.evaluate(()=>window.preview);
    assert(url,form+' no generó WhatsApp');
    const target=new URL(url);
    assert.equal(target.origin+target.pathname,'https://wa.me/'+phone);
    return target.searchParams.get('text');
  };
  const close=async()=>use('#consulta .close');
  const consult=async ()=>{
    await choose('#consulta','zona',caba);
    await fill('#consulta','localidad','Caballito');
    return preview('#consulta-form');
  };
  try {
    const q='#quote',pool='#pool-quote',surface='#surface';
    await goto('#presupuesto');
    await el(q).waitFor();
    assert(!/\$/.test(await content(q)));
    await layout('pozos',q);
    await use('#compute');
    assert(await el('#quote-error').isVisible());
    assert.equal(await el('#depth').getAttribute('aria-invalid'),'true');
    assert(await el('#quote-error').evaluate(e=>e.closest('fieldset')!==null));
    await fill(q,'profundidad','4');
    await fill(q,'diametro','1,20');
    await choose(q,'camara','septica');
    await fill(q,'tierra','2.5');
    await use('#quote .pipe:first-of-type [data-delta="1"]');
    await fill(q,'cemento','2');
    await snap('items','.quote-items');
    await use('#compute');
    const standard=prices.pozo.base+prices.camara.septica;
    const unit=prices.metro.primaria+prices.metro.zanjeo;
    const labor=standard+3.5*unit+2*(unit+prices.metro.picado_m2*prices.metro.franja);
    const travel=town=>prices.provincia.find(o=>o.partidos.includes(town)).km*prices.movilidad_km;
    const total=async n=>assert.equal(await content('#total'),money(n));
    await total(labor);
    await choose(q,'zona',pba);
    await choose(q,'partido','La Plata');
    await fill(q,'localidad','City Bell');
    await total(labor+travel('La Plata'));
    await layout('traslado',q);
    await snap('pozo','.receipt');
    await unobstructed('#quote [type=submit]');
    let txt=await preview(q);
    for(const part of ['*TOTAL ESTIMADO  '+money(labor+travel('La Plata'))+'*',money(labor),money(travel('La Plata')),
      'City Bell, La Plata (PBA)','3,5 m en tierra','2 m cemento','Materiales','*Cañerías*']) assert(txt.includes(part),part);
    assert.equal(txt.split(money((labor+travel('La Plata'))/2)).length,3,txt);
    await choose(q,'partido','Brandsen');
    assert.equal(await input(q,'localidad').inputValue(),'');
    await fill(q,'localidad','Brandsen');
    await total(labor);
    assert.match(await preview(q),/sin traslado/);
    await choose(q,'partido','Tigre');
    await fill(q,'localidad','Tigre');
    await total(labor+travel('Tigre'));
    await input(q,'isla').check();
    await total(labor);
    assert.match(await preview(q),/traslado por agua/);
    await choose(q,'zona',caba);
    assert(await input(q,'isla').isDisabled());
    await fill(q,'localidad','Flores');
    await total(labor+prices.capital*prices.movilidad_km);
    txt=await preview(q);
    assert(txt.includes('red cloacal') && !txt.includes('5 días') && !txt.includes('Tigre'),txt);
    await use('.edit-measures');
    await fill(q,'profundidad','7');
    assert.equal(await el('#total').textContent(),'');
    await use('#compute');
    await use('#custom-result a');
    assert.match(await content('#tema'),/7 m/);
    assert.equal(await input('#consulta','localidad').inputValue(),'Flores');
    assert(!/\$/.test(await preview('#consulta-form')));
    await close();
    await use(q+' .clear-measures');
    assert.equal(await input(q,'profundidad').inputValue(),'');
    await input(q,'sinPozo').check();
    await choose(q,'camara','biodigestor');
    await use('#compute');
    await total(prices.biodigestor+prices.capital*prices.movilidad_km);
    assert.equal(await input(q,'localidad').inputValue(),'Flores');
    txt=await preview(q);
    assert(txt.includes('*Biodigestor*') && txt.includes('disposición del efluente') && txt.includes('red cloacal'));
    assert(!/5 días|Pozo ciego|Cañerías/.test(txt));
    await fill(q,'tierra','2.555');
    await use('#compute');
    assert.equal(await input(q,'tierra').getAttribute('aria-invalid'),'true');
    await fill(q,'tierra','0,55');
    await use('#quote .pipe:first-of-type [data-delta="1"]');
    assert.equal(await input(q,'tierra').inputValue(),'1,55');
    await use('#compute');
    await total(prices.biodigestor+prices.capital*prices.movilidad_km+Math.round(155*unit/100));
    await fill(q,'tierra','100');
    await fill(q,'cemento','0,01');
    await use('#compute');
    assert(await el('#custom-result').isVisible());
    assert.equal(await el('#total').textContent(),'');
    await goto('piscinas/calculadora/');
    await el(pool).waitFor();
    assert(!/\$/.test(await content(pool)));
    for (const [k,v] of Object.entries({largo:'8',ancho:'4',bajo:'1,5'})) await fill(pool,k,v);
    assert.match(await content('.basin-total'),/^68 m²/);
    assert.equal(await content('#pool-tiles'),money(68*prices.piscinas.venecitas));
    await fill(pool,'alto','1.2');
    assert.equal(await input(pool,'alto').getAttribute('aria-invalid'),'true');
    assert(await el('#pool-out').isHidden());
    assert.equal(await el('#pool-tiles').textContent(),'');
    assert(!/\$/.test(await el('.floating').getAttribute('data-topic')));
    await fill(pool,'bajo','1,2');
    await fill(pool,'alto','1.8');
    const area=Math.hypot(8,.6)*4+36;
    for(const rate of prices.piscinas.pintura) assert((await content('#pool-paint')).includes(money(Math.round(area*rate))));
    await layout('piscinas',pool);
    await snap('pileta',pool);
    await unobstructed(pool+' .wa-link');
    await use(pool+' .wa-link');
    assert.match(await content('#tema'),/1,2 m a 1,8 m/);
    await use('#message-detail summary');
    assert((await content('#message-detail')).includes(money(Math.round(area*prices.piscinas.venecitas))));
    txt=await consult();
    assert(txt.includes('Caballito') && txt.includes('1,2 m a 1,8 m') && txt.includes(money(Math.round(area*prices.piscinas.venecitas))));
    assert.match(txt,/^\*WEC · Piscina de hormigón\*/);
    assert.match(txt,/Pintura\nDesde .*\nHasta .*\n·+\nO bien\nVenecitas /);
    assert(!/TOTAL|50 %/.test(txt));
    await layout('consulta','#consulta');
    await close();
    await fill(pool,'largo','35');
    assert(await el('#pool-out').isHidden());
    await use(pool+' .wa-link');
    txt=await preview('#consulta-form');
    assert(txt.includes('35 m')&&!txt.includes('$'));
    await close();
    await use(pool+' .clear-measures');
    assert.equal(await input(pool,'ancho').inputValue(),'');
    assert(!/\$/.test(await el('.floating').getAttribute('data-topic')));
    await goto('albanileria/#medir-revoque');
    await el(surface).waitFor();
    assert(!/\$/.test(await content(surface)));
    await fill(surface,'ancho','3,5');
    await fill(surface,'segunda','2.6');
    for(const key of ['revoque','ceramico','porcelanato','patio']){
      await choose(surface,'trabajo',await el('#surface option[data-trade='+key+']').evaluate(o=>o.value));
      assert.match(await content('#surface output'),/^9,1 m²/);
      for (const rate of prices.albanileria[key]) assert((await content('.surface-cost')).includes(money(Math.round(91*rate/10))));
      const body=await el('#surface .wa-link').getAttribute('data-topic');
      assert.equal(await el('.floating').getAttribute('data-topic'),body);
      assert(body.includes('9,1 m²') && body.includes('$'));
    }
    await layout('albañilería',surface);
    await snap('superficie',surface);
    await unobstructed(surface+' .wa-link');
    // También se puede continuar desde la burbuja, sin desplazar la página.
    await use('.floating');
    assert.match(await content('#tema'),/9,1 m²/);
    txt=await consult();
    assert(txt.includes('9,1 m²') && txt.includes('hormigón') && txt.includes('Caballito'));
    assert.match(txt,/^\*WEC · Albañilería\*/);
    for (const rate of prices.albanileria.patio) assert(txt.includes(money(Math.round(91*rate/10))),txt);
    assert(!/TOTAL|50 %/.test(txt));
    await close();
    for(const bad of ['-1','0','1.2.3','2,314','2e6','']){
      await fill(surface,'ancho',bad);
      assert(await el('.surface-cost').isHidden());
      assert(!/\$|9,1 m²/.test(await el('.floating').getAttribute('data-topic')));
    }
    await fill(surface,'ancho','400');
    assert(await el('.surface-cost').isHidden());
    await use(surface+' .clear-measures');
    assert.equal(await input(surface,'segunda').inputValue(),'');
    assert.deepEqual(errors,[]);
    console.log((webkitMode?'WebKit':'Chrome'),width,'OK');
  } catch(error) {
    if(folder) await p.screenshot({path:folder+'/error-'+width+'.png'}).catch(()=>{});
    if (errors.length) console.error(errors);
    throw error;
  } finally { await ctx.close(); }
}
(async()=>{
  const browser=await (webkitMode?webkit:chromium).launch({headless:true,timeout:deadline,...(webkitMode?{}:{channel:'chrome'})});
  try { for(const w of widths) await test(browser,w); assert.deepEqual(alerts,[]); }
  finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1});
