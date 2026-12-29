// Casos de captación de WEC. Prueba la biblioteca y las consultas sin enviar mensajes.
'use strict';
const {chromium,webkit}=require('playwright');
const assert=require('node:assert/strict');
const {phone,base_url}=require('../site_config.json');
const base=new URL(process.env.SITE || 'http://127.0.0.1:8381/');
const widths=(process.env.WIDTHS || '320,390,1366').split(',').map(Number);
const safari=process.env.ENGINE==='webkit';
const folder=process.env.SHOTS;
const cases=[
  ['guias/',[
    ['pozo-nuevo-y-anulacion-del-anterior','hacer otro pozo y tapar el viejo','/#presupuesto'],
    ['cambio-cano-camara-pozo-ciego','caño roto entre cámara y pozo','/#calcular-tendido'],
    ['tanque-para-pozo-ciego','pozo ciego prefabricado'],
    ['pozo-ciego-debajo-de-la-casa','pozo adentro de la casa'],
    ['cuanto-cuesta-pozo-ciego','precio mano de obra pozo ciego','/#presupuesto'],
    ['profundidad-pozo-ciego','medidas pozo ciego','/#presupuesto']
  ]],
  ['piscinas/guias/',[
    ['precio-repastinado-venecitas-pileta','cuánto cuesta repastinar una pileta','/piscinas/servicios/reparacion-venecitas-y-pastina/'],
    ['pileta-pierde-agua-por-retorno','pierde por el retorno','/piscinas/servicios/perdidas-de-agua/'],
    ['precio-impermeabilizar-pileta','precio impermeabilizar piscina','/piscinas/servicios/impermeabilizacion-piscinas/'],
    ['reponer-venecitas-sin-vaciar-pileta','pegar venecitas bajo el agua','/piscinas/guias/venecitas-despegadas/'],
    ['cuando-llenar-piscina-reparada','cuánto tiempo después de pintar la pileta se puede llenar','/piscinas/guias/pintura-pileta-se-descascara/'],
    ['pintura-epoxi-pileta-de-cemento','epoxi sobre pileta pintada','/piscinas/calculadora/']
  ]]
];

async function check(browser,width){
  const mobile=width<800;
  const ctx=await browser.newContext({viewport:{width,height:width<360?620:850},
    isMobile:mobile,hasTouch:mobile,locale:'es-AR',reducedMotion:'reduce'});
  await ctx.route('**/*',r=>new URL(r.request().url()).origin===base.origin?r.continue():r.abort());
  await ctx.addInitScript(()=>{window.open=url=>{window.preview=url;};});
  const p=await ctx.newPage();
  p.setDefaultTimeout(18000);
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.on('response',r=>{if(r.status()>=400 && new URL(r.url()).origin===base.origin)errors.push(r.status()+' '+r.url());});
  const go=async path=>{
    const res=await p.goto(new URL(path,base).href,{waitUntil:'load'});
    assert(res.ok(),path+' '+res.status());
    await p.evaluate(()=>document.fonts.ready);
  };
  const q=sel=>p.locator(sel).first();
  const press=sel=>mobile?q(sel).tap():q(sel).click();
  const screen=async name=>{
    if(folder)await p.screenshot({path:folder+'/'+width+'-'+name+'.png',animations:'disabled'});
  };
  const scroll=async sel=>{
    await q(sel).evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    const visibleBubble=()=>{
      const a=document.querySelector('.floating'),r=a.getBoundingClientRect();
      return r.width>=44 && r.height>=44 && a.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))
        && document.documentElement.scrollWidth<=innerWidth+1;
    };
    await p.waitForFunction(visibleBubble,null,{timeout:1500}).catch(async()=>{
      await screen('fallo');
      const fail=await p.evaluate(()=>{
        const a=document.querySelector('.floating'),r=a.getBoundingClientRect();
        return [a.className, r.toJSON(), document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)?.className,
          document.documentElement.scrollWidth,innerWidth];
      });
      assert.fail([p.url(),width,sel,JSON.stringify(fail)].join(' '));
    });
  };
  try{
    for(const [library,guides] of cases){
      await go(library);
      for(const [slug,query] of guides){
        await q('#guide-search').fill(query);
        const first=await q('.filter-item:not([hidden]) a').evaluate(a=>a.pathname);
        assert.equal(first,'/'+library+slug+'/',query);
      }
      for(const [slug,,next] of guides){
        const path=library+slug+'/';
        await go(path);
        const title=await q('h1').textContent();
        assert.equal(await q('link[rel="canonical"]').getAttribute('href'),base_url+'/'+path);
        await q('.article-image img').evaluate(img=>img.decode());
        assert(await q('.article-image img').evaluate(img=>img.naturalWidth>0 && img.alt.length>8),slug);
        assert.equal(await p.locator('.article-header .wa-link, .article-checklist .wa-link').count(),2);
        const secondary=p.locator('.article-header a.secondary');
        assert.equal(await secondary.count(),next?1:0,slug);
        if(next)assert.equal(await secondary.evaluate(a=>a.pathname+a.hash),next,slug);
        await screen(slug);
        // El carrusel debe avanzar aunque quede fuera de pantalla al leer.
        if(width===widths[0] && slug===guides[0][0]){
          const active='.cya-notice[aria-hidden="false"]';
          const initial=await q(active).getAttribute('data-notice');
          await p.emulateMedia({reducedMotion:'no-preference'});
          await scroll('.article-checklist');
          await p.waitForFunction(([sel,id])=>document.querySelector(sel)?.dataset.notice!==id,
            [active,initial],{timeout:10500});
          await p.emulateMedia({reducedMotion:'reduce'});
          assert.equal(await p.locator(active).count(),1);
        }
        if(slug==='profundidad-pozo-ciego'){
          await scroll('#parte-1 img');
          await q('#parte-1 img').evaluate(img=>img.decode());
          await screen('esquema');
        }
        await scroll('#publicidad');
        assert.equal(await p.locator('#parte-2 + #publicidad .cya-notice').count(),4,slug);
        assert.equal(await p.locator('#publicidad .cya-notice[aria-hidden="false"]').count(),1);
        const notices=await p.locator('.cya-notice .cya-chat').evaluateAll(links=>links.map(a=>a.href));
        assert.equal(notices.length,4);
        for(const link of notices){
          const ad=new URL(link);
          assert.equal(ad.origin,'https://wa.me');
          assert.notEqual(ad.pathname,'/'+phone);
          assert(ad.searchParams.get('text').includes(title),slug);
        }
        if(slug===guides[0][0])await screen(slug+'-avisos');
        await press('.floating');
        assert((await q('#tema').textContent()).includes(title),slug);
        await press('#consulta .close');
        await scroll('.article-checklist');
        await press('.article-checklist .wa-link');
        assert.equal(await p.locator('#consulta select:visible').count(),0);
        assert((await q('#tema').textContent()).includes(title),slug);
        await press('#consulta [data-value="Capital Federal"]');
        await q('#consulta [name="localidad"]').fill('Caballito');
        await press('#consulta [type="submit"]');
        const out=new URL(await p.evaluate(()=>window.preview));
        assert.equal(out.origin+out.pathname,'https://wa.me/'+phone);
        const text=out.searchParams.get('text');
        for(const term of ['*WEC · ','*Artículo de WEC*','«'+title+'»','Caballito (CABA)'])assert(text.includes(term),slug);
        assert.equal(text.split(title).length,2,slug);
        assert(!text.includes('$'),slug);
        await press('#consulta .close');
        if(next==='/#calcular-tendido'){
          await press('.article-header a.secondary');
          await p.waitForURL(new URL(next,base).href);
          await p.waitForSelector('#quote:visible');
          assert(await q('#quote [name=sinPozo]').isChecked());
          assert.equal(await q('#quote [name=camara]').inputValue(),'0');
        }
      }
      console.log(safari?'WebKit':'Chrome',width,library,guides.length,'búsquedas, guías y consultas OK');
    }
    assert.deepEqual(errors,[]);
  } finally {await ctx.close();}
}

(async()=>{
  const browser=safari?await webkit.launch():await chromium.launch({channel:'chrome',headless:true});
  try{for(const width of widths)await check(browser,width);}finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
