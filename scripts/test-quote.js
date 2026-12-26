'use strict';
// Ejecutar con node scripts/test-quote.js sin instalar dependencias.
const assert = require('node:assert/strict');
const {calculate, message, meters, wellReference} = require('../assets/site.js');
const prices = require('../content/prices.json');
const well = (depth,diameter=null)=>wellReference(depth,diameter,prices.pozo);
const earth=prices.metro.primaria+prices.metro.zanjeo;
const hard=earth+prices.metro.picado_m2*prices.metro.franja;
const fixed = {well:well(4),chamber:{price:prices.camara.septica,label:'Cámara séptica'},
  pipes:[{meters:3.5,price:earth,label:'sobre tierra'},{meters:2,price:hard,label:'bajo piso o cemento'}],travel:null};
assert.equal(well(4).price,988000);
assert.equal(well(4).price, well(4,1.2).price);
assert.equal(well(6).price,1341000);
assert.equal(well(4,1.5).price,1397000);
assert(well(5).price>well(4).price);
assert(well(6,1.3).price>well(6).price);
assert.equal(well(0).price,0);
for(const [depth,width] of [[Infinity,null],[NaN,null],[1,null],[4,0],[4,1.75],[4,NaN],[6,1.5],[12,1.2],[-4,1.2]]) {
  assert.equal(well(depth,width),null);
}
assert.equal(calculate(fixed).total,2033800);
assert.equal(calculate({...fixed,travel:160000}).total,2193800);
assert.equal(calculate({...fixed,travel:0}).lines.at(-1)[1],0);
assert.equal(calculate({...fixed,well:well(0),chamber:{price:0},pipes:[],travel:1000}).total,0);
for (const meters of [NaN,Infinity,-3,2.55,1e25]) {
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
        const labor = well(depth).price + chamber + meters*earth + 2*hard;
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
for (const term of ['provisorio','2.033.800','1.016.900','Materiales y equipos aparte','Moreno','sin adicional','1,2 m estimado',prices.fecha]) assert(msg.includes(term),term);
assert.doesNotMatch(msg,/prueba|undefined/);
const pending=message({place:'Brandsen',estimate:calculate(fixed),date:prices.fecha,coverage:true});
assert.match(pending,/sin traslado/);
assert.match(pending,/confirmar si llegan/);
assert.doesNotMatch(message({place:'CABA',topic:'un biodigestor'}),/provisorio/);
assert.doesNotMatch(message({place:'CABA',estimate:calculate({...fixed,well:well(0)}),date:prices.fecha}),/5 días/);
for (const input of ['2,5','2.5']) assert.equal(meters(input),2.5);
for (const input of ['', '-1','1,35','abc','0x4']) assert(Number.isNaN(meters(input)));
assert.equal(meters('',true),0);
assert.equal(meters('1,25',false,2),1.25);
console.log(tests + ' combinaciones verificadas, más casos de validación y mensajes.');
