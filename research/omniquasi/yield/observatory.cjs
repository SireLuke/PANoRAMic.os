"use strict";
function validate(ledger) {
  const need=(ok,msg)=>{if(!ok) throw Error(msg)};
  need(ledger && ledger.schema_version===1 && Array.isArray(ledger.claims),"invalid ledger schema");
  const ids=new Set(), findings=new Map();
  const enums={cohort:["exploratory","confirmatory"],outcome:["confirmed","rejected","inconclusive","not_tested"],evidence_kind:["proof","formal","computational","empirical"],reproduction:["independent","same_implementation","none"],formal_status:["verified","not_verified","not_applicable"],criterion_status:["preregistered","retrospective"]};
  const fields=["claim_id","family","hypothesis","criterion","criterion_status","cohort","outcome","evidence_kind","source_pin","receipt","reproduction","reproduction_eligible","formal_status","unexpected_finding","reviewer","date"];
  for(const c of ledger.claims){
    need(c && typeof c==="object" && !Array.isArray(c),"invalid claim");
    need(Object.keys(c).length===fields.length && fields.every(k=>Object.hasOwn(c,k)),"invalid claim fields");
    for(const k of fields.filter(k=>!["unexpected_finding","reproduction_eligible"].includes(k))) need(typeof c[k]==="string" && c[k].trim()===c[k] && c[k].length>0 && !/[\u0000-\u001f\u007f]/.test(c[k]),"invalid "+k);
    need(/^[A-Z][A-Z0-9-]*$/.test(c.claim_id) && !ids.has(c.claim_id),"duplicate/invalid claim ID "+c.claim_id);ids.add(c.claim_id);
    for(const [k,v] of Object.entries(enums)) need(v.includes(c[k]),"invalid "+k+" in "+c.claim_id);
    need(/^\d{4}-\d{2}-\d{2}$/.test(c.date) && !Number.isNaN(Date.parse(c.date)) && new Date(c.date).toISOString().slice(0,10)===c.date,"invalid date");
    need(c.cohort!=="confirmatory" || c.criterion_status==="preregistered","confirmatory claim must be preregistered");
    need(/^[a-f0-9]{40}$/.test(c.source_pin),"source_pin must be full commit SHA");
    need(/^https:\/\/github\.com\/SireLuke\/PANoRAMic\.os\/(?:blob\/[a-f0-9]{40}\/[A-Za-z0-9._/-]+|pull\/[0-9]+(?:#[a-zA-Z0-9-]+)?)$/.test(c.receipt),"receipt must be a repo commit permalink or PR");
    need(typeof c.reproduction_eligible==="boolean","invalid reproduction eligibility");
    need(c.reproduction==="none" || c.reproduction_eligible,"ineligible reproduction");
    const resolved=["confirmed","rejected"].includes(c.outcome);
    need(resolved || (c.reproduction==="none" && c.formal_status!=="verified"),"unresolved claim cannot be credited as reproduced/formally verified");
    if(c.unexpected_finding!==null){
      const f=c.unexpected_finding;
      need(f && typeof f==="object" && Object.keys(f).length===2 && typeof f.id==="string" && /^[A-Z][A-Z0-9-]*$/.test(f.id) && typeof f.description==="string" && f.description.trim() && !/[\u0000-\u001f\u007f]/.test(f.description),"invalid finding");
      need(c.outcome!=="not_tested","untested claim cannot yield finding");
      need(!findings.has(f.id) || findings.get(f.id)===f.description,"conflicting finding ID");
      findings.set(f.id,f.description);
    }
  }
  return ledger;
}

function summarize(rows){
  const counts={confirmed:0,rejected:0,inconclusive:0,not_tested:0};
  for(const c of rows) counts[c.outcome]++;
  const resolved=rows.filter(c=>["confirmed","rejected"].includes(c.outcome));
  const repro=resolved.filter(c=>c.reproduction_eligible), formal=resolved.filter(c=>c.formal_status!=="not_applicable");
  const ratio=(n,d)=>({numerator:n,denominator:d,fraction:d?n/d:null});
  return {total:rows.length,counts,confirmation:ratio(counts.confirmed,resolved.length),rejection:ratio(counts.rejected,resolved.length),negative_to_pass:{rejected:counts.rejected,confirmed:counts.confirmed,ratio_text:counts.rejected+":"+counts.confirmed,quotient_status:counts.confirmed?"finite":counts.rejected?"zero_confirmations":"no_resolved_claims",quotient:counts.confirmed?counts.rejected/counts.confirmed:null},independent_reproduction:{...ratio(repro.filter(c=>c.reproduction==="independent").length,repro.length),excluded:resolved.length-repro.length},formal_verification:{...ratio(formal.filter(c=>c.formal_status==="verified").length,formal.length),excluded:resolved.length-formal.length},unexpected_findings:new Set(rows.flatMap(c=>c.unexpected_finding?[c.unexpected_finding.id]:[])).size};
}

function report(ledger){
  validate(ledger);
  const rows=[...ledger.claims].sort((a,b)=>a.claim_id<b.claim_id?-1:a.claim_id>b.claim_id?1:0);
  const grouped=k=>Object.fromEntries([...new Set(rows.map(c=>c[k]))].sort().map(v=>[v,summarize(rows.filter(c=>c[k]===v))]));
  return {schema_version:1,coverage:"registered claims only; not a complete historical census",overall:summarize(rows),by_family:grouped("family"),by_cohort:grouped("cohort"),by_date:grouped("date"),claims:rows};
}

function markdown(r){
  const safe=s=>String(s).replace(/[\\`*_{}\[\]<>()#+.!|&]/g,x=>"&#"+x.charCodeAt(0)+";");
  const pct=x=>x.fraction===null?"N/A ("+x.numerator+"/"+x.denominator+")":(100*x.fraction).toFixed(1)+"% ("+x.numerator+"/"+x.denominator+")";
  const o=r.overall, a=["# PAN Research Observatory","",r.coverage+". Selected ledger entries, not a representative sample; not certification or a forecast.","","Resolved claims: "+o.confirmation.denominator+" of "+o.total+(o.confirmation.denominator<10?" (small cohort; percentages descriptive only).":"."),"","| Metric | Value |","|---|---:|",...Object.entries(o.counts).map(([k,v])=>"| "+k+" | "+v+" |"),"| Confirmation | "+pct(o.confirmation)+" |","| Rejection | "+pct(o.rejection)+" |","| Negative : pass | "+o.negative_to_pass.ratio_text+(o.negative_to_pass.quotient_status==="finite"?"":o.negative_to_pass.quotient_status==="zero_confirmations"?" (no confirmations; quotient undefined)":" (no resolved claims; quotient undefined)")+" |","| Independent reproduction | "+pct(o.independent_reproduction)+" |","| Formal verification | "+pct(o.formal_verification)+" |","| Unexpected findings (Bob Ross Index) | "+o.unexpected_findings+" |"];
  for(const [label,groups] of [["Family",r.by_family],["Cohort",r.by_cohort],["Date",r.by_date]]){
    a.push("","## By "+label,"","| "+label+" | Confirmed | Rejected | Inconclusive | Untested | Findings |","|---|---:|---:|---:|---:|---:|");
    for(const [k,v] of Object.entries(groups))a.push("| "+safe(k)+" | "+[v.counts.confirmed,v.counts.rejected,v.counts.inconclusive,v.counts.not_tested,v.unexpected_findings].join(" | ")+" |");
  }
  a.push("","## Claim board","");
  for(const c of r.claims){
    a.push("### "+safe(c.claim_id)+" — "+safe(c.outcome),"",safe(c.family)+" / "+safe(c.cohort)+" / "+safe(c.date),"",safe(c.hypothesis),"","Criterion ("+safe(c.criterion_status)+"): "+safe(c.criterion),"","Evidence: "+safe(c.evidence_kind)+"; reproduction: "+safe(c.reproduction)+"; formal: "+safe(c.formal_status)+"; reviewer: "+safe(c.reviewer)+".","","Receipt: <"+c.receipt+">","");
    if(c.unexpected_finding)a.push("Finding "+safe(c.unexpected_finding.id)+": "+safe(c.unexpected_finding.description),"");
  }
  return a.join("\n")+"\n";
}

function selfTest(){
  const seed={"schema_version":1,"claims":[{"claim_id":"VERA-TENSOR-001-TRAIN","family":"Vera Tensor","hypothesis":"At least one of the 8! layouts has lower training span cost than alphabetical order for the fixed synthetic workload.","criterion":"Exhaustive minimum strictly below baseline; archived minimum 36 versus baseline 111. Deliberate matched and shifted controls remain in the receipt, not separate independent hypotheses.","criterion_status":"retrospective","cohort":"exploratory","outcome":"confirmed","evidence_kind":"computational","source_pin":"e74bef6802a99234c49f8fe9dd6b6cc2ffab9f37","receipt":"https://github.com/SireLuke/PANoRAMic.os/pull/308","reproduction":"none","reproduction_eligible":true,"formal_status":"not_applicable","unexpected_finding":null,"reviewer":"Val; Cosmo audit reported but durable audit receipt pending","date":"2026-12-14"}]};
  let n=0;const ok=(x)=>{if(!x)throw Error("fixture failed "+n);n++};const fails=x=>{let failed=false;try{validate(x)}catch{failed=true}ok(failed)};
  const c=seed.claims[0], f={id:"FIND-1",description:"A shared finding"};
  const fixture={schema_version:1,claims:[{...c,unexpected_finding:f,reproduction:"independent"},{...c,claim_id:"TEST-REJECT",outcome:"rejected",unexpected_finding:f,formal_status:"not_verified"},{...c,claim_id:"TEST-OPEN",outcome:"inconclusive"},{...c,claim_id:"TEST-UNTESTED",outcome:"not_tested"}]};
  const a=report(fixture).overall;
  ok(a.total===4 && a.confirmation.fraction===.5 && a.rejection.fraction===.5);
  ok(a.negative_to_pass.quotient===1 && a.unexpected_findings===1);
  ok(a.independent_reproduction.numerator===1 && a.independent_reproduction.denominator===2);
  ok(a.formal_verification.denominator===1 && a.formal_verification.excluded===1);
  ok(report({schema_version:1,claims:[]}).overall.confirmation.fraction===null);
  ok(JSON.stringify(report(fixture))===JSON.stringify(report({...fixture,claims:[...fixture.claims].reverse()})));
  ok(markdown(report(fixture)).includes("TEST-OPEN") && markdown(report(fixture)).includes("TEST-UNTESTED"));
  fails({...seed,claims:[c,c]}); fails({...seed,claims:[{...c,outcome:"pass"}]});fails({...seed,claims:[{...c,cohort:"confirmatory"}]});fails({...seed,claims:[{...c,date:"2026-02-30"}]});fails({...seed,claims:[{...c,outcome:"not_tested",reproduction:"independent"}]});fails({...seed,claims:[{...c,source_pin:"main"}]});fails({...seed,claims:[{...c,receipt:"https://evil.example"}]});fails({...seed,claims:[{...c,unexpected_finding:f},{...c,claim_id:"TEST-CONFLICT",unexpected_finding:{...f,description:"Conflict"}}]});
  const rejected=report({schema_version:1,claims:[{...c,outcome:"rejected"}]});
  const persisted=JSON.parse(JSON.stringify(rejected)).overall.negative_to_pass;
  ok(persisted.ratio_text==="1:0" && persisted.quotient===null && persisted.quotient_status==="zero_confirmations" && persisted.rejected===1 && persisted.confirmed===0);
  ok(markdown(rejected).includes("1:0 (no confirmations; quotient undefined)"));
  const empty=report({schema_version:1,claims:[]});
  ok(empty.overall.negative_to_pass.ratio_text==="0:0" && empty.overall.negative_to_pass.quotient_status==="no_resolved_claims" && markdown(empty).includes("0:0 (no resolved claims; quotient undefined)"));
  const positive=report(seed);
  ok(positive.overall.negative_to_pass.ratio_text==="0:1" && positive.overall.negative_to_pass.quotient===0 && positive.overall.negative_to_pass.quotient_status==="finite");
  ok(a.negative_to_pass.ratio_text==="1:1" && a.negative_to_pass.quotient_status==="finite");
  ok(markdown(positive).includes("small cohort; percentages descriptive only") && markdown(positive).includes("Bob Ross Index"));
  return n;
}

const fs=require("node:fs"), path=require("node:path");
const ledger=JSON.parse(fs.readFileSync(path.join(__dirname,"ledger.json"),"utf8"));
if(process.argv[2]==="--test"){console.log("PASS: "+selfTest()+" fixtures");validate(ledger);}
else {const out=process.argv[2];if(!out)throw Error("Usage: node observatory.cjs <output-directory> or --test");const r=report(ledger);fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,"metrics.json"),JSON.stringify(r,null,2)+"\n");fs.writeFileSync(path.join(out,"BOARD.generated.md"),markdown(r));}
