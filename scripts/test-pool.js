'use strict';
const assert=require('node:assert/strict');
const interior=require('../assets/piscinas/calculadora.js');
const fees=require('../content/prices.json').piscinas;
const prices=[...fees.pintura,fees.venecitas];
const result=interior(8,4,1.5,1.5,prices);
assert.equal(result.sides,36);
assert.equal(result.bottom,32);
assert.equal(result.area,68);
assert.deepEqual(result.costs,prices.map(p=>68*p));
const slope=interior(8,4,1,2,prices);
assert.equal(slope.sides,36);
assert.equal(slope.bottom,4*Math.sqrt(65));
for(const v of [0,-1,NaN,'5',null,Infinity,40,0.25]){
 for(let i=0;i<4;i++){
  const args=[6,3,1,1.5];args[i]=v;
  assert.equal(interior(...args,prices),null);
 }
}
assert.equal(interior(6,3,2,1,prices),null);
assert.equal(interior(6,3,1,1.5,[100,50,200]),null);
assert.equal(interior(1,1,0.3,1.31,prices),null);
assert.equal(interior(1,1,0.3,1.3,prices).sides,3.2);
for(const [l,w,a,b] of [[1,1,0.3,0.3],[1.3,4,0.5,1.8],[3.13,1.56,1.18,1.18],[30,30,3,4]]) {
  const item=interior(l,w,a,b,prices);
  const floor=Math.sqrt(l*l+(b-a)*(b-a))*w;
  const expected=floor+(l+w)*(a+b);
  assert(Math.abs(item.area-expected)<1e-9);
  assert.deepEqual(item.costs,prices.map(rate=>Math.round(expected*rate+1e-7)));
}
console.log('OK: superficie, pendiente y referencias de piscinas.');
