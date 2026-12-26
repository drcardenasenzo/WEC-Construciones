/*
 * Variantes de entrega. Conserva los originales y no modifica su encuadre.
 * Para regenerarlas se usa Node y sharp. El sitio publicado no los necesita.
 */
const path = require('node:path');
const fs = require('node:fs/promises');
const sharp = require('sharp');
const assets = path.join(__dirname, '..', 'assets');
const target = path.join(assets,'opt');
const covers = ['pozos','biodigestores','camaras','piscinas/deck','piscinas/venecitas','piscinas/pintada','albanileria/ladrillos','albanileria/patio','albanileria/bano'];
const jobs = [];
async function generate(asset, width, name, format='avif', quality=54) {
  const img = sharp(path.join(assets,asset+'.webp')).resize({width,withoutEnlargement:true});
  const output = path.join(target, name+'.'+format);
  await fs.mkdir(path.dirname(output),{recursive:true});
  const result = await (format==='avif' ? img.avif({quality,effort:5}) : img.webp({quality:81})).toFile(output);
  if(result.width!==width) throw new Error(asset+' ancho inesperado');
  console.log(name, result.width, result.height, result.size);
}
async function run() {
  const guidesOnly=process.argv.includes('--guides');
  if (!guidesOnly) {
    for (const name of covers) {
      for (const w of [960,1536]) jobs.push([name,w,name+'-'+w]);
    }
    jobs.push(['pozos-vertical',760,'pozos-vertical-760']);
    for (const name of ['pozo-revestido','pozos','biodigestores','camaras','pozo-cierre','pozo-interior','pozo-obra','camara']) jobs.push([name,600,name+'-600']);
    for (const file of (await fs.readdir(path.join(assets,'piscinas/muestras'))).sort()) {
      if(!/^[vb]\d+\.webp$/.test(file)) continue;
      const stem = file.slice(0,-5);
      jobs.push(['piscinas/muestras/'+stem,144,'muestras/'+stem,'webp']);
    }
  }
  // Misma imagen y encuadre, dimensionados para las tarjetas y la lectura.
  for (const folder of ['guias','piscinas','albanileria']) {
    for (const file of (await fs.readdir(path.join(assets,folder))).sort()) {
      if (!file.endsWith('.webp') || file.endsWith('-sm.webp')) continue;
      const key=folder+'/'+file.slice(0,-5);
      const {width}=await sharp(path.join(assets,folder,file)).metadata();
      const small=folder==='guias'?400:600;
      const large=Math.min(width,960);
      jobs.push([key,small,key+'-'+small,'avif',55]);
      if (large>small*1.1 && !covers.includes(key)) jobs.push([key,large,key+'-'+large,'avif',57]);
    }
  }
  async function worker() {
    while (jobs.length) await generate(...jobs.shift());
  }
  await Promise.all([worker(),worker()]);
}
run().catch(e=>{console.error(e);process.exitCode=1});
