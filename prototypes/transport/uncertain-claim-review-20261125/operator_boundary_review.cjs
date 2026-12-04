// Offline specification witnesses derived from operator sender blob 5778c9858259159788b638e760fa21da3d42bced.
// No browser, network, real identities or production integration.
// node operator_boundary_review.cjs
"use strict";
const assert=require("node:assert/strict");
const target="fixture-target", marker="FIXTURE-MARKER";
const good={url:target,ids:["B"],visible:1,responded:true,role:"assistant",busy:false,exactBody:true,replyTo:"message-1"};
// Translations of final predicates, not execution of the Python adapter.
const oldVisible=s=>!!(s&&s.visible===1);
const oldFinished=s=>!!(s&&s.responded&&s.role==="assistant"&&!s.busy);
const candidateVisible=s=>!!(s&&s.url===target&&s.ids?.length===1&&s.ids[0]==="B"&&s.visible===1&&s.exactBody===true);
const candidateFinished=s=>candidateVisible(s)&&s.responded===true&&s.role==="assistant"&&s.busy===false&&s.replyTo==="message-1";
let n=0;
function test(name,fn){fn();n++;console.log("PASS "+name)}
test("receipt after polling exhaustion on wrong URL",()=>{const s={...good,url:"other"};assert(oldVisible(s));assert(!candidateVisible(s));});
test("response on different chat",()=>{const s={...good,ids:["other"]};assert(oldFinished(s));assert(!candidateFinished(s));});
test("marker collision with different body",()=>{const s={...good,exactBody:false};assert(oldVisible(s));assert(!candidateVisible(s));});
test("unrelated later assistant response",()=>{const s={...good,replyTo:"other-message"};assert(oldFinished(s));assert(!candidateFinished(s));});
test("unknown busy",()=>{const s={...good,busy:null};assert(oldFinished(s));assert(!candidateFinished(s));});
test("positive bound receipt",()=>{assert(candidateVisible(good));assert(candidateFinished(good));});
test("different markers are not same recipient lock",()=>{const logs=new Set();const claim=id=>{if(logs.has(id))return false;logs.add(id);return true};assert(claim("A"));assert(claim("B"));assert(!claim("A"));});
test("signature string not proof of author",()=>{const body=marker+" — Vri";assert(body.includes(marker)&&body.includes("— Vri"));assert(!({body,authenticatedAuthor:null}).authenticatedAuthor);});
test("coordinate observation can be stale",()=>{const observed={generation:1,x:10,y:10};const current={generation:2,x:10,y:10};assert(observed.x===current.x&&observed.y===current.y);assert(observed.generation!==current.generation);});
test("timeout does not distinguish effect from no effect",()=>{const a={reply:"timeout",effect:false},b={reply:"timeout",effect:true};assert(a.reply===b.reply&&a.effect!==b.effect);});
console.log("TOTAL "+n+" PASS (specification witnesses, not adapter execution)");
