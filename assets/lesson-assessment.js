(function(){
"use strict";
var data=null,storageKey="ab-excel-assessment-v2";
function read(){try{return JSON.parse(localStorage.getItem(storageKey)||'{"passed":[],"best":{},"attempts":{}}');}catch(e){return {passed:[],best:{},attempts:{}};}}
function write(s){try{localStorage.setItem(storageKey,JSON.stringify(s));}catch(e){}}
function isPassed(i){return read().passed.indexOf(i)>-1;}
window.lessonAssessmentIsPassed=isPassed;
window.renderLessonAssessment=function(index,lang){
 var n=String(index+1).padStart(2,"0"),fr=lang==="fr";
 return '<section class="lesson-assessment" data-assessment="'+index+'" data-language="'+lang+'"><div class="assessment-top"><div><span class="assessment-kicker">'+(fr?"VALIDATION DES ACQUIS":"KNOWLEDGE CHECK")+'</span><h3>'+(fr?"Vérifie que tu maîtrises cette leçon":"Check that you have mastered this lesson")+'</h3><p>'+(fr?"10 questions · 1 point par bonne réponse · seuil de réussite : 8/10":"10 questions · 1 point per correct answer · pass mark: 8/10")+'</p></div><a class="study-sheet-link" href="./fiches/fiche-'+n+'.html?lang='+lang+'" target="_blank" rel="noopener">'+(fr?"Ouvrir la fiche illustrée ↗":"Open illustrated study sheet ↗")+'</a></div><div class="assessment-questions" data-assessment-questions><p class="assessment-loading">'+(fr?"Préparation des questions…":"Preparing questions…")+'</p></div><div class="assessment-actions"><button type="button" class="assessment-submit" data-assessment-submit disabled>'+(fr?"Corriger mes réponses":"Grade my answers")+'</button><span class="assessment-hint">'+(fr?"La leçon suivante se débloque après une note d’au moins 8/10.":"The next lesson unlocks after a score of at least 8/10.")+'</span></div><div class="assessment-result" data-assessment-result aria-live="polite"></div></section>';
};
window.initLessonAssessment=async function(index,lang){
 var root=document.querySelector('[data-assessment="'+index+'"]');if(!root)return;
 var fr=lang==="fr",target=root.querySelector("[data-assessment-questions]"),submit=root.querySelector("[data-assessment-submit]"),result=root.querySelector("[data-assessment-result]");
 try{if(!data){var response=await fetch("./data/assessments.json",{cache:"no-cache"});if(!response.ok)throw new Error(response.status);data=await response.json();}
 var questions=data.lessons[index];if(!questions||questions.length!==10)throw new Error("Assessment bank incomplete");
 target.innerHTML=questions.map(function(q,i){var opts=q.options[lang]||q.options.fr;return '<fieldset class="assessment-question"><legend><span>'+(i+1).toString().padStart(2,"0")+'</span>'+escapeHtml(q.question[lang]||q.question.fr)+'</legend><div class="assessment-options">'+opts.map(function(option,k){return '<label><input type="radio" name="assessment-'+index+'-'+i+'" value="'+k+'"><span>'+escapeHtml(option)+'</span></label>';}).join("")+'</div><p class="assessment-explanation" data-explanation="'+i+'"></p></fieldset>';}).join("");
 submit.disabled=false;
 var saved=read(),attempt=saved.attempts[index]||0,best=saved.best[index];
 if(best!==undefined)root.querySelector(".assessment-hint").textContent=fr?"Meilleure note : "+best+"/10 · Tentatives : "+attempt:"Best score: "+best+"/10 · Attempts: "+attempt;
 submit.addEventListener("click",function(){
  if(submit.dataset.retry==="true"){submit.dataset.retry="false";result.innerHTML="";result.className="assessment-result";root.querySelectorAll("input[type=radio]").forEach(function(input){input.disabled=false;input.checked=false;});root.querySelectorAll(".assessment-explanation").forEach(function(el){el.textContent="";el.className="assessment-explanation";});submit.textContent=fr?"Corriger mes réponses":"Grade my answers";return;}
  var answers=questions.map(function(q,i){var checked=root.querySelector('input[name="assessment-'+index+'-'+i+'"]:checked');return checked?Number(checked.value):-1;});
  if(answers.some(function(a){return a<0;})){result.className="assessment-result is-warning";result.textContent=fr?"Réponds aux cinq questions avant de demander la correction.":"Answer all five questions before submitting.";return;}
  var score=answers.reduce(function(total,a,i){return total+(a===questions[i].answer?data.pointsPerQuestion:0);},0),maxScore=questions.length*data.pointsPerQuestion,state=read();
  state.attempts[index]=(state.attempts[index]||0)+1;state.best[index]=Math.max(state.best[index]===undefined?0:state.best[index],score);
  if(score>=data.passingScore&&state.passed.indexOf(index)<0)state.passed.push(index);
  write(state);
  root.querySelector(".assessment-hint").textContent=fr?"Meilleure note : "+state.best[index]+"/10 · Tentatives : "+state.attempts[index]:"Best score: "+state.best[index]+"/10 · Attempts: "+state.attempts[index];
  questions.forEach(function(q,i){var good=answers[i]===q.answer,ex=root.querySelector('[data-explanation="'+i+'"]');ex.textContent=(good?(fr?"Bonne réponse. ":"Correct. "):(fr?"À revoir. ":"Review this. "))+((q.explanation[lang]||q.explanation.fr));ex.className="assessment-explanation "+(good?"is-right":"is-wrong");});
  var passed=score>=data.passingScore;
  result.className="assessment-result "+(passed?"is-success":"is-warning");
  result.innerHTML='<strong>'+(fr?"Résultat : ":"Score: ")+score+'/'+maxScore+' — '+(passed?(fr?"Leçon validée":"Lesson passed"):(fr?"Seuil non atteint":"Pass mark not reached"))+'</strong><p>'+(passed?(fr?"Bravo. La leçon suivante est maintenant accessible.":"Well done. The next lesson is now unlocked."):(fr?"Il faut obtenir au moins 8/10. Relis les explications, puis recommence le questionnaire.":"You need at least 8/10. Review the explanations and try the assessment again."))+'</p>'+(passed&&index<6?'<button type="button" class="assessment-next" data-next-lesson="'+(index+1)+'">'+(fr?"Passer à la leçon suivante →":"Continue to the next lesson →")+'</button>':'');
  submit.textContent=fr?"Recommencer le questionnaire":"Retry the assessment";
  submit.dataset.retry="true";
  submit.disabled=false;
  root.querySelectorAll("input[type=radio]").forEach(function(input){input.disabled=true;});
  if(passed){window.dispatchEvent(new CustomEvent("ab-assessment-passed",{detail:{index:index,score:score}}));}
  var next=root.querySelector("[data-next-lesson]");if(next)next.addEventListener("click",function(){window.dispatchEvent(new CustomEvent("ab-open-lesson",{detail:{index:index+1}}));});
 });
 }catch(e){target.textContent=fr?"Le questionnaire n’a pas pu être chargé. Réessaie plus tard.":"The assessment could not be loaded. Please try again later.";}
};
function escapeHtml(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");}
})();