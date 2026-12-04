// Isolated adult relay contract; no browser, network or real chat IDs.
"use strict";
const assert = require("node:assert/strict");
class Port {
  #actors = new Map(); #views = new Map(); #attempts = new Map();
  #claims = new Map(); #inbox = new Map(); #answers = new Map();
  #journal = []; #epoch = 0;
  register(chat, project) {
    assert(!this.#actors.has(chat));
    const capability = Object.freeze({});
    this.#actors.set(chat, {project, capability});
    this.#views.set(chat, {chat, project, generation:1, idle:true});
    this.#inbox.set(chat, []);
    return capability;
  }
  #auth(chat, cap) { assert(this.#actors.get(chat)?.capability === cap, "unauthorized"); }
  observe(chat) { return {...this.#views.get(chat)}; }
  changeView(chat, patch) {
    const v=this.#views.get(chat);
    this.#views.set(chat,{...v,...patch,generation:v.generation+1});
  }
  propose(cap, p) {
    this.#auth(p.from,cap);
    assert(p.from!==p.to && this.#actors.has(p.to) && p.id && p.text.trim());
    assert(!this.#attempts.has(p.id),"replay");
    if(p.parent) {
      const parent=this.#attempts.get(p.parent);
      assert(parent?.to===p.from && this.#answers.has(p.parent),"no completed parent");
    }
    assert(!this.#claims.has(p.to),"recipient reserved");
    const v=this.#views.get(p.to);
    assert(v.chat===p.to && v.project===this.#actors.get(p.to).project && v.idle===true,"wrong or busy target");
    const a={...p,epoch:++this.#epoch,view:{...v},state:"claimed"};
    this.#attempts.set(p.id,a); this.#claims.set(p.to,p.id);
    this.#record(a,"claimed");
    return a.epoch;
  }
  #record(a,state) {a.state=state;this.#journal.push(Object.freeze({id:a.id,from:a.from,to:a.to,epoch:a.epoch,state}));}
  send(cap,id,epoch,mode="normal") {
    const a=this.#attempts.get(id); assert(a,"unknown attempt");this.#auth(a.from,cap);
    assert(a.epoch===epoch && a.state==="claimed" && this.#claims.get(a.to)===id,"stale or repeated");
    const v=this.#views.get(a.to);
    assert(v.chat===a.to && v.project===a.view.project && v.generation===a.view.generation && v.idle===true,"target changed");
    this.#record(a,"dispatch_intent");
    if(mode==="timeout_before_effect"){this.#record(a,"uncertain");return "uncertain";}
    // Sole synthetic effect boundary, synchronous; no external producer.
    this.#inbox.get(a.to).push(Object.freeze({id,from:a.from,to:a.to,text:a.text}));
    if(mode==="timeout_after_effect"){this.#record(a,"uncertain");return "uncertain";}
    this.#record(a,"visible");return "visible";
  }
  read(cap,chat){this.#auth(chat,cap);return this.#inbox.get(chat).map(x=>({...x}));}
  answer(cap,chat,id,text){
    this.#auth(chat,cap);
    const a=this.#attempts.get(id);
    assert(a?.to===chat && a.state==="visible" && !this.#answers.has(id) && text.trim(),"not answerable");
    this.#answers.set(id,Object.freeze({author:chat,text}));this.#record(a,"answered");
  }
  readAnswer(cap,chat,id){
    this.#auth(chat,cap);const a=this.#attempts.get(id);
    assert(a?.from===chat && a.state==="answered","no completed answer");
    const answer=this.#answers.get(id);
    this.#record(a,"closed");this.#claims.delete(a.to);return {...answer};
  }
  journal(){return this.#journal.map(x=>({...x}));}
}
function setup(){const p=new Port(),a=p.register("adult-A","teachers"),b=p.register("adult-B","watch"),c=p.register("adult-C","research");return {p,a,b,c};}
const msg={id:"one",from:"adult-A",to:"adult-B",text:"What evidence changes your decision?"};
let passed=0;function test(name,fn){fn();console.log("PASS "+name);passed++;}
test("two links, recipient authors next independently",()=>{
 const {p,a,b,c}=setup();const g=p.propose(a,msg);assert.equal(p.send(a,"one",g),"visible");
 const received=p.read(b,"adult-B")[0];assert.equal(received.text,msg.text);
 p.answer(b,"adult-B","one","A fresh source matters.");assert.equal(p.readAnswer(a,"adult-A","one").author,"adult-B");
 // Explicit separate participant choice, scripted in this fixture, not an LLM.
 const next={id:"two",from:"adult-B",to:"adult-C",text:"Can you challenge my evidence rule?",parent:"one"};
 const h=p.propose(b,next);assert.equal(p.send(b,"two",h),"visible");assert.equal(p.read(c,"adult-C")[0].from,"adult-B");
 p.answer(c,"adult-C","two","Check whether the source covers all events.");p.readAnswer(b,"adult-B","two");
 assert.equal(p.journal().filter(x=>x.state==="dispatch_intent").length,2);
});
test("forged author",()=>{const {p,b}=setup();assert.throws(()=>p.propose(b,msg),/unauthorized/);});
test("competing recipient reservation",()=>{const {p,a,c}=setup();p.propose(a,msg);assert.throws(()=>p.propose(c,{...msg,id:"two",from:"adult-C"}),/reserved/);});
for(const patch of [{chat:"wrong"},{project:"wrong"},{idle:false},{idle:null},{}])test("changed binding "+JSON.stringify(patch),()=>{const {p,a,b}=setup();const g=p.propose(a,msg);p.changeView("adult-B",patch);assert.throws(()=>p.send(a,"one",g),/changed/);assert.equal(p.read(b,"adult-B").length,0);});
for(const mode of ["timeout_before_effect","timeout_after_effect"])test(mode+" blocks retry and new claim",()=>{const {p,a,b}=setup();const g=p.propose(a,msg);assert.equal(p.send(a,"one",g,mode),"uncertain");assert.throws(()=>p.send(a,"one",g));assert.throws(()=>p.propose(a,{...msg,id:"two"}),/reserved/);assert.equal(p.read(b,"adult-B").length,mode==="timeout_after_effect"?1:0);});
test("old epoch cannot send",()=>{const {p,a}=setup();const g=p.propose(a,msg);assert.throws(()=>p.send(a,"one",g+1));});
test("no next link before completed response",()=>{const {p,a,b}=setup();p.propose(a,msg);assert.throws(()=>p.propose(b,{id:"two",from:"adult-B",to:"adult-C",text:"next",parent:"one"}),/completed/);});
test("old message ID cannot replay after close",()=>{const {p,a,b}=setup();const g=p.propose(a,msg);p.send(a,"one",g);p.answer(b,"adult-B","one","done");p.readAnswer(a,"adult-A","one");assert.throws(()=>p.propose(a,msg),/replay/);});
console.log("TOTAL "+passed+" PASS");
