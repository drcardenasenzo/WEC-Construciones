'use strict';
// Ejecutar con node scripts/test-quote.js sin instalar dependencias.
const assert = require('node:assert/strict');
const {calculate, message, meters, wellReference} = require('../assets/site.js');
const prices = require('../content/prices.json');
const well = (depth,diameter=null)=>wellReference(depth,diameter,prices.pozo);
const earth=prices.metro.primaria+prices.metro.zanjeo;
const hard=earth+prices.metro.picado_m2*prices.metro.franja;
const fixed = {well:well(4),chamber:{type:'septica',price:prices.camara.septica,label:'Cámara séptica'},
  pipes:[{meters:3.5,price:earth,label:'sobre tierra',surface:'en tierra'},
    {meters:2,price:hard,label:'bajo piso o cemento',surface:'cemento'}],travel:null};
assert.equal(well(4).price,1333800);
assert.equal(well(4).price, well(4,1.2).price);
assert.equal(well(6).price,1810350);
assert.equal(well(4,1.5).price,1885950);
assert.equal(well(5).price,1507950);
assert.equal(well(3).price,prices.pozo.base);
assert.equal(earth,116100);
assert.equal(hard,121365);
for (const paso of [0,NaN,Infinity,-1,1.23]) assert.equal(wellReference(4,1.2,{...prices.pozo,paso}),null);
assert(well(6,1.3).price>well(6).price);
assert.equal(well(0).price,0);
for(const [depth,width] of [[Infinity,null],[NaN,null],[1,null],[4,0],[4,1.75],[4,NaN],[6,1.5],[12,1.2],[-4,1.2]]) {
  assert.equal(well(depth,width),null);
}
assert.equal(calculate(fixed).total,2745630);
assert.equal(calculate({...fixed,travel:216000}).total,2961630);
assert.equal(calculate({...fixed,travel:0}).lines.at(-1)[1],0);
assert.equal(calculate({...fixed,well:well(0),chamber:{price:0},pipes:[],travel:1000}).total,0);
for (const meters of [NaN,Infinity,-3,2.555,1e25]) {
  assert.equal(calculate({...fixed,pipes:[{meters,price:earth}]}), null);
}
for (const invalid of [NaN,Infinity,-1,2.55,1e25,undefined]) {
  assert.equal(calculate({...fixed,travel:invalid}),null);
  assert.equal(calculate({...fixed,chamber:{price:invalid}}),null);
}
const areas = [prices.capital,...prices.provincia.flatMap(a=>a.partidos.map(()=>a.km))];
let tests=0;
for (const km of areas) {
  const travel=km*prices.movilidad_km;
  for (const depth of [0,3,4,4.5,5,5.8,6]) {
    for (const chamber of [0,prices.biodigestor,...Object.values(prices.camara)]) {
      for (const meters of [0,0.1,3,10.5]) {
        const labor = well(depth).price + chamber + Math.round(meters*earth) + 2*hard;
        const result = calculate({well:well(depth),chamber:{price:chamber},travel,
          pipes:[{meters,price:earth},{meters:2,price:hard}]});
        assert.equal(result.labor,labor);
        assert.equal(result.total,labor+travel);
        assert.equal(result.advance*2,result.total);
        tests++;
      }
    }
  }
}
const msg = message({place:'Moreno',estimate:calculate({...fixed,travel:0}),date:prices.fecha});
for (const term of ['*WEC · Presupuesto provisorio*','*TOTAL ESTIMADO  $2.745.630*','1.372.815','Materiales y equipos aparte','Moreno','1,2 m estimado',prices.fecha]) assert(msg.includes(term),term);
assert.match(msg,/Traslado \.+ \$0/);
assert.doesNotMatch(msg,/prueba|undefined/);
const pending=message({place:'Brandsen',estimate:calculate(fixed),date:prices.fecha,coverage:true});
assert.match(pending,/sin traslado/);
assert.match(pending,/confirmar si llegan/);
assert.match(pending,/\*SUBTOTAL  \$2\.745\.630\*/);
assert.doesNotMatch(pending,/TOTAL ESTIMADO|1\.372\.815|Traslado \.+ \$0/);
assert.doesNotMatch(message({place:'CABA',topic:'un biodigestor'}),/provisorio/);
assert.doesNotMatch(message({place:'CABA',estimate:calculate({...fixed,well:well(0)}),date:prices.fecha}),/5 días/);
for (const input of ['2,5','2.5']) assert.equal(meters(input),2.5);
for (const input of ['', '-1','1,355','abc','0x4']) assert(Number.isNaN(meters(input)));
assert.equal(meters('',true),0);
assert.equal(meters('1,25'),1.25);
assert.equal(meters('2.55'),2.55);
assert.equal(well('4'),null);
assert.equal(well(4,'1.2'),null);
const pipes=(meters,extra=0)=>calculate({...fixed,pipes:[{meters,price:earth},{meters:extra,price:hard}],travel:0});
assert.equal(pipes(2.55,0.01).total,well(4).price+prices.camara.septica+296055+1214);
assert.equal(pipes(99.95,0.05).total,well(4).price+prices.camara.septica+11604195+6068);
assert.equal(pipes(100,0.01),null);
const odd=pipes(2.55,0.01);
assert.equal(odd.advance,1196909.5);
const split=message({place:'Moreno',estimate:odd,date:prices.fecha});
assert.match(split,/Al iniciar [ .]*\$1\.196\.909,50/);
assert.match(split,/Al terminar [ .]*\$1\.196\.909,50/);
assert.doesNotMatch(split,/undefined|NaN/);
const ticket=require('../assets/ticket.js');
const approved=message({name:'Lucía',place:'Del Viso, Pilar, Provincia de Buenos Aires',
  estimate:calculate({...fixed,well:well(4,1.2),pipes:[{...fixed.pipes[0],meters:3},fixed.pipes[1]],travel:40500}),
  date:'28/12/26',description:'¿También pueden anular el pozo viejo?'});
assert(approved.startsWith('*WEC · Presupuesto provisorio*\n*Lucía* · Del Viso, Pilar (PBA)'));
for (const line of ['Pozo ......... $1.333.800','Cám. séptica ... $762.750','3 m en tierra .. $348.300',
  '2 m cemento .... $242.730','Mano de obra . $2.687.580','Traslado ........ $40.500',
  '*TOTAL ESTIMADO  $2.728.080*','Al iniciar ... $1.364.040','Al terminar .. $1.364.040',
  '*Consulta*\n¿También pueden anular el pozo viejo?','_Ref. 28/12/26 · A confirmar en obra._']) assert(approved.includes(line),line);
for (const text of [approved,split,pending,message({estimate:pipes(99.95,0.05),date:prices.fecha})]) {
  const chunks=text.split('```');
  assert(chunks.length>1 && chunks.length%2===1);
  for(let i=1;i<chunks.length;i+=2) for(const line of chunks[i].split('\n')) {
    assert(line.length<=25 && (!line.includes('$') || line.length===25),line);
  }
}
const literal=approved+'\nFrente + fondo & patio #1. Avance 50 %.';
const encoded=ticket.url('https://wa.me/123?text=anterior',literal);
assert.deepEqual(new URL(encoded).searchParams.getAll('text'),[literal]);
assert.equal(pipes(3,2).total,2687580);
// Verificar los ejemplos publicados contra el motor real de la calculadora.
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const noChamber=(meters,extra=0)=>calculate({...fixed,well:well(4,1.2),chamber:{price:0},
  pipes:[{meters,price:earth},{meters:extra,price:hard}],travel:0}).total;
const examples={
  'cuanto-cuesta-pozo-ciego':[well(4,1.2).price,well(6,1.2).price,noChamber(5),noChamber(3,2)],
  'pozo-nuevo-y-anulacion-del-anterior':[noChamber(3,2),pipes(3,2).total],
  'precio-pozo-ciego-y-camara-septica':[pipes(0).total,pipes(3,2).total]
};
for (const [slug,expected] of Object.entries(examples)) {
  const doc=readFileSync(join(__dirname,'../guias',slug,'index.html'),'utf8');
  const text=doc.split('<article>')[1].split('</article>')[0];
  const amounts=new Set(text.match(/\$[0-9.]*\d/g));
  assert.deepEqual(amounts,new Set(expected.map(n=>'$'+n.toLocaleString('es-AR'))),slug);
}
const cabaText=message({place:'Flores, Capital Federal',estimate:{...pipes(3,2),network:true},date:prices.fecha,guide:'Pozo y cámara'});
assert.match(cabaText,/red cloacal/);
assert.match(cabaText,/Pozo y cámara/);
assert.doesNotMatch(cabaText,/5 días/);
console.log(tests + ' combinaciones verificadas, más casos de validación y mensajes.');
