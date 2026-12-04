(function(){
"use strict";
var lang="fr";
var productNames={binder:{fr:"Classeur",en:"Binder"},pen:{fr:"Stylo",en:"Pen"},notebook:{fr:"Cahier",en:"Notebook"}};
var salesData={
  week1:[{id:"binder",qty:12,price:4.9},{id:"pen",qty:45,price:1.2},{id:"notebook",qty:20,price:2.8}],
  week2:[{id:"binder",qty:15,price:4.9},{id:"pen",qty:38,price:1.2},{id:"notebook",qty:27,price:2.8}]
};
var words={fr:{formulaOk:"Bonne formule. Vous avez correctement fixé la cellule du taux.",formulaBad:"Pas encore. Vérifiez que B2 et C2 restent relatives et que $F$1 reste absolue.",salesOk:"Exact. Vous avez identifié la plus forte contribution.",salesBad:"Ce n’est pas le bon produit. Comparez les montants après remise.",choose:"Choisir un produit…",week1:"Semaine 1",week2:"Semaine 2"},en:{formulaOk:"Correct. You fixed the tax-rate cell properly.",formulaBad:"Not yet. Keep B2 and C2 relative, and make $F$1 absolute.",salesOk:"Correct. You identified the highest contribution.",salesBad:"Not quite. Compare the amounts after discount.",choose:"Choose a product…",week1:"Week 1",week2:"Week 2"}};
function money(n){return new Intl.NumberFormat(lang==="fr"?"fr-BE":"en-IE",{style:"currency",currency:"EUR"}).format(n);}
function setLang(next){
  lang=next;
  document.documentElement.lang=lang;
  document.querySelectorAll("[data-fr][data-en]").forEach(function(el){el.innerHTML=el.dataset[lang];});
  document.querySelectorAll(".language button").forEach(function(b){b.classList.toggle("selected",b.dataset.lang===lang);});
  var title=document.body.dataset["title"+(lang==="fr"?"Fr":"En")];
  if(title)document.title=title;
  var formulaInput=document.getElementById("formulaInput");
  if(formulaInput)formulaInput.placeholder=formulaInput.dataset["placeholder"+(lang==="fr"?"Fr":"En")];
  var answer=document.getElementById("topAnswer");
  if(answer){
    answer.setAttribute("aria-label",answer.dataset[(lang==="fr"?"fr":"en")+"AriaLabel"]);
    answer.options[0].text=words[lang].choose;
  }
  var p=document.querySelector('#salesPeriod option[value="week1"]'),q=document.querySelector('#salesPeriod option[value="week2"]');
  if(p)p.textContent=words[lang].week1;
  if(q)q.textContent=words[lang].week2;
  renderSales();
}
function checkFormula(){
  var v=document.getElementById("formulaInput").value.replace(/\s/g,"").toUpperCase(),ok=/^=B2\*C2\*\(1\+\$F\$1\)$/.test(v),box=document.getElementById("formulaFeedback");
  box.className="feedback "+(ok?"success":"error");
  box.textContent=ok?words[lang].formulaOk:words[lang].formulaBad;
  if(ok){
    var rate=Number(document.getElementById("tax-rate-cell").dataset.rate);
    [0,1,2].forEach(function(i){
      var result=document.getElementById("tax-result-"+i),row=result.parentElement;
      var qty=Number(row.querySelector('[data-field="quantity"]').dataset.value),price=Number(row.querySelector('[data-field="unit-price"]').dataset.value);
      result.textContent=money(qty*price*(1+rate));
    });
  }
}
function renderSales(){
  var data=salesData[document.getElementById("salesPeriod").value],discount=Number(document.getElementById("salesDiscount").value),rows=document.getElementById("salesRows"),gross=0,net=0,rank=[];
  rows.innerHTML=data.map(function(d){
    var amount=d.qty*d.price,after=amount*(1-discount);
    gross+=amount;net+=after;rank.push({id:d.id,value:after});
    return '<tr><td>'+productNames[d.id][lang]+'</td><td>'+d.qty+'</td><td>'+money(d.price)+'</td><td>'+money(after)+'</td></tr>';
  }).join("");
  document.getElementById("grossRevenue").textContent=money(gross);
  document.getElementById("netRevenue").textContent=money(net);
  document.getElementById("topProduct").textContent=productNames[rank.sort(function(a,b){return b.value-a.value;})[0].id][lang];
  document.getElementById("salesFeedback").textContent="";
  document.getElementById("salesFeedback").className="feedback";
  document.getElementById("topAnswer").value="";
}
function checkTop(){
  var data=salesData[document.getElementById("salesPeriod").value],discount=Number(document.getElementById("salesDiscount").value);
  var best=data.map(function(d){return {id:d.id,value:d.qty*d.price*(1-discount)};}).sort(function(a,b){return b.value-a.value;})[0].id;
  var ok=document.getElementById("topAnswer").value===best,box=document.getElementById("salesFeedback");
  box.className="feedback "+(ok?"success":"error");
  box.textContent=ok?words[lang].salesOk:words[lang].salesBad;
}
document.querySelectorAll(".language button").forEach(function(b){b.addEventListener("click",function(){setLang(b.dataset.lang);});});
document.getElementById("checkFormula").addEventListener("click",checkFormula);
document.getElementById("formulaInput").addEventListener("keydown",function(e){if(e.key==="Enter")checkFormula();});
document.getElementById("showExplanation").addEventListener("click",function(){var el=document.getElementById("formulaExplanation");el.hidden=!el.hidden;});
document.getElementById("salesPeriod").addEventListener("change",renderSales);
document.getElementById("salesDiscount").addEventListener("change",renderSales);
document.getElementById("resetSales").addEventListener("click",function(){document.getElementById("salesPeriod").value="week1";document.getElementById("salesDiscount").value="0";renderSales();});
document.getElementById("checkTop").addEventListener("click",checkTop);
setLang("fr");
})();