(function(){
"use strict";
var lessons=[
{
fr:{title:"Atelier 01 — Se repérer dans Excel",intro:"Vérifie que tu sais identifier les zones essentielles avant de commencer à travailler.",steps:["Repère le ruban et les commandes.","Sélectionne B3 dans la grille.","Lis l’adresse affichée dans la zone de nom."],question:"Quelle zone affiche l’adresse de la cellule active (par exemple B3) ?",options:[["formula","La barre de formule"],["name","La zone de nom"],["status","La barre d’état"]],answer:"name",success:"Exact. La zone de nom indique l’adresse de la cellule active.",error:"Regarde la petite zone située à gauche de la barre de formule : c’est la zone de nom."},
en:{title:"Lab 01 — Navigate the Excel interface",intro:"Check that you can identify the main areas before you start working.",steps:["Locate the ribbon and its commands.","Select B3 in the grid.","Read the address shown in the name box."],question:"Which area displays the active cell address (for example, B3)?",options:[["formula","The formula bar"],["name","The name box"],["status","The status bar"]],answer:"name",success:"Correct. The name box displays the active cell address.",error:"Look at the small area to the left of the formula bar: that is the name box."}
},
{
fr:{title:"Atelier 02 — Lire une plage",intro:"Une adresse de plage permet de savoir précisément quelles cellules tu manipules.",steps:["Repère la première cellule A1.","Repère la dernière cellule G10.","Compte les colonnes, les lignes, puis les cellules."],question:"Combien de cellules contient la plage A1:G10 ?",answer:"70",placeholder:"Nombre de cellules",success:"Exact : 7 colonnes × 10 lignes = 70 cellules.",error:"Une plage A1:G10 contient 7 colonnes et 10 lignes. Multiplie les deux nombres."},
en:{title:"Lab 02 — Read a cell range",intro:"A range address tells you exactly which cells you are working with.",steps:["Locate the first cell, A1.","Locate the last cell, G10.","Count columns and rows, then calculate the number of cells."],question:"How many cells are included in the range A1:G10?",answer:"70",placeholder:"Number of cells",success:"Correct: 7 columns × 10 rows = 70 cells.",error:"A1:G10 contains 7 columns and 10 rows. Multiply them."}
},
{
fr:{title:"Atelier 03 — Saisir et corriger une donnée",intro:"Tu vas modifier une quantité, puis revenir à la valeur d’origine pour vérifier ta manipulation.",steps:["Sélectionne la quantité de la ligne Liège / Stylo.","Remplace 45 par 46 et valide avec Entrée.","Annule avec Ctrl+Z et vérifie le retour à 45."],question:"Saisis d’abord 46 pour simuler la modification, puis vérifie-la.",placeholder:"Nouvelle quantité",success:"Simulation réussie : tu as identifié la valeur à modifier. Reproduis maintenant l’action dans le vrai classeur Excel, puis annule avec Ctrl+Z.",error:"La valeur attendue pour cette étape est 46. Vérifie la saisie."},
en:{title:"Lab 03 — Enter and correct a value",intro:"Change a quantity, then restore the original value to check your work.",steps:["Select the quantity for Liège / Pen.","Replace 45 with 46 and press Enter.","Undo with Ctrl+Z and check that the value returns to 45."],question:"First enter 46 to simulate the edit, then check it.",placeholder:"New quantity",success:"Simulation complete: you identified the value to change. Now repeat the action in the real Excel workbook, then undo it with Ctrl+Z.",error:"The expected value for this step is 46. Check your entry."}
},
{
fr:{title:"Atelier 04 — Comprendre les formats",intro:"Le format change l’affichage, pas la valeur numérique stockée dans la cellule.",steps:["La cellule contient la valeur 0,05.","Applique le format Pourcentage.","Vérifie que l’affichage devient 5 %."],question:"Quel affichage obtiens-tu avec la valeur 0,05 au format Pourcentage ?",options:[["5","5 %"],["0.05","0,05 %"],["500","500 %"]],answer:"5",success:"Exact. 0,05 est affiché comme 5 % : la valeur stockée n’a pas changé.",error:"Le format Pourcentage multiplie l’affichage par 100 : 0,05 devient 5 %."},
en:{title:"Lab 04 — Understand number formats",intro:"A number format changes how a value is displayed, not the stored numeric value.",steps:["The cell stores the value 0.05.","Apply Percentage format.","Check that the display becomes 5%."],question:"How is the stored value 0.05 displayed with Percentage format?",options:[["5","5%"],["0.05","0.05%"],["500","500%"]],answer:"5",success:"Correct. 0.05 is displayed as 5%; the stored value has not changed.",error:"Percentage format multiplies the display by 100: 0.05 becomes 5%."}
},
{
fr:{title:"Atelier 05 — Organiser une feuille",intro:"Une feuille bien organisée reste lisible lorsque les données grandissent.",steps:["Ajuste la largeur d’une colonne au contenu.","Fige la ligne des en-têtes pour la garder visible.","Utilise la poignée de recopie pour prolonger une série."],question:"Pour ajuster automatiquement la largeur d’une colonne, que fais-tu ?",options:[["double","Double-cliquer sur la limite droite de l’en-tête"],["drag","Faire glisser une cellule au milieu de la grille"],["merge","Fusionner les cellules de la colonne"]],answer:"double",success:"Exact. Le double-clic sur la limite ajuste la largeur au contenu.",error:"L’ajustement automatique se fait sur la limite droite de l’en-tête de colonne."},
en:{title:"Lab 05 — Organize a worksheet",intro:"A well-organized worksheet stays readable as the data grows.",steps:["Adjust a column width to fit its content.","Freeze the header row so it stays visible.","Use the fill handle to extend a series."],question:"How do you automatically fit a column to its content?",options:[["double","Double-click the right edge of the column header"],["drag","Drag a cell in the middle of the grid"],["merge","Merge the cells in the column"]],answer:"double",success:"Correct. Double-clicking the header edge fits the column to its content.",error:"AutoFit is performed on the right edge of the column header."}
},
{
fr:{title:"Atelier 06 — Construire une formule fiable",intro:"Combine des références relatives et une référence absolue pour recopier un calcul sans déplacer le taux.",steps:["Calcule quantité × prix unitaire.","Ajoute le taux situé en F1.","Bloque F1 avec les signes $ avant de recopier la formule."],question:"Quelle formule conserve le taux en F1 lorsque tu recopies vers le bas ?",placeholder:"Saisis la formule Excel",answer:"=B2*C2*(1+$F$1)",success:"Parfait. B2 et C2 s’adaptent à la ligne ; $F$1 reste fixe.",error:"Vérifie les parenthèses et les deux signes $ autour de F1."},
en:{title:"Lab 06 — Build a reliable formula",intro:"Combine relative references with an absolute reference so the rate stays fixed when you copy the formula.",steps:["Calculate quantity × unit price.","Add the rate stored in F1.","Lock F1 with dollar signs before copying the formula."],question:"Which formula keeps the rate in F1 fixed when copied down?",placeholder:"Enter the Excel formula",answer:"=B2*C2*(1+$F$1)",success:"Perfect. B2 and C2 adjust to the row; $F$1 stays fixed.",error:"Check the parentheses and the two dollar signs around F1."}
},
{
fr:{title:"Atelier 07 — Préparer un classeur fiable",intro:"Avant de transmettre ton travail, vérifie le format du fichier et le rendu à l’impression.",steps:["Enregistre une copie de travail au format .xlsx.","Contrôle l’orientation, les marges et l’aperçu.","Vérifie les feuilles, les liens et les données avant le partage."],question:"Quel format convient à un classeur Excel classique sans macro ?",options:[["xlsx",".xlsx"],["csv",".csv"],["xlsm",".xlsm"]],answer:"xlsx",success:"Exact. Le format .xlsx conserve les feuilles, les formules et la mise en forme.",error:"Le format classique sans macro est .xlsx. Le CSV ne conserve pas les feuilles multiples ni la mise en forme."},
en:{title:"Lab 07 — Prepare a reliable workbook",intro:"Before sharing your work, check the file format and the print layout.",steps:["Save a working copy as .xlsx.","Check orientation, margins and Print Preview.","Review worksheets, links and data before sharing."],question:"Which format is suitable for a standard Excel workbook without macros?",options:[["xlsx",".xlsx"],["csv",".csv"],["xlsm",".xlsm"]],answer:"xlsx",success:"Correct. The .xlsx format preserves worksheets, formulas and formatting.",error:"The standard macro-free format is .xlsx. CSV does not preserve multiple worksheets or formatting."}
}
];
var diagramSteps=[
{fr:[["01","Repérer","Ruban et outils"],["02","Sélectionner","Cellule B3"],["03","Lire","Zone de nom"]],en:[["01","Locate","Ribbon and tools"],["02","Select","Cell B3"],["03","Read","Name box"]]},
{fr:[["01","Classeur","Le fichier"],["02","Feuille","Un onglet"],["03","Plage","A1:C4 = 12 cellules"]],en:[["01","Workbook","The file"],["02","Worksheet","One tab"],["03","Range","A1:C4 = 12 cells"]]},
{fr:[["01","Sélectionner","Cellule B2"],["02","Saisir","Valeur 12"],["03","Valider","Entrée"]],en:[["01","Select","Cell B2"],["02","Enter","Value 12"],["03","Confirm","Enter"]]},
{fr:[["01","Valeur","0,05 stocké"],["02","Format","Pourcentage"],["03","Affichage","5 % à l’écran"]],en:[["01","Value","0.05 stored"],["02","Format","Percentage"],["03","Display","5% on screen"]]},
{fr:[["01","Ajuster","Largeur colonne"],["02","Figer","Ligne d’en-tête"],["03","Recopier","Poignée de recopie"]],en:[["01","Fit","Column width"],["02","Freeze","Header row"],["03","Fill","Fill handle"]]},
{fr:[["01","Calculer","=B2*C2"],["02","Bloquer","$F$1"],["03","Recopier","Taux inchangé"]],en:[["01","Calculate","=B2*C2"],["02","Lock","$F$1"],["03","Copy down","Rate stays fixed"]]},
{fr:[["01","Enregistrer","Format .xlsx"],["02","Prévisualiser","Aperçu impression"],["03","Contrôler","Avant partage"]],en:[["01","Save","Format .xlsx"],["02","Preview","Print Preview"],["03","Review","Before sharing"]]}
];
function escape(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");}
function miniVisual(index,step,x,lang){
 var t=lang==="fr";
 var tx=function(dx,dy,value,size){return '<text x="'+(x+dx)+'" y="'+dy+'" fill="#526b60" font-size="'+(size||10)+'" font-weight="700">'+escape(value)+'</text>';};
 if(index===0){
  if(step===0)return '<rect x="'+(x+18)+'" y="108" width="196" height="40" rx="5" fill="#eef3f6"/>'+tx(28,123,t?"Accueil":"Home",9)+tx(92,123,t?"Insertion":"Insert",9)+tx(28,139,t?"Mise en forme":"Formatting",8)+'<path d="M'+(x+28)+' 145h170" stroke="#9eb0bd"/>';
  if(step===1)return '<rect x="'+(x+18)+'" y="108" width="48" height="19" rx="3" fill="#fff" stroke="#167451" stroke-width="1.5"/>'+tx(29,121,"B3",10)+'<rect x="'+(x+76)+'" y="108" width="138" height="40" rx="4" fill="#eef3f6"/><path d="M'+(x+76)+' 128h138 M'+(x+122)+' 108v40 M'+(x+168)+' 108v40" stroke="#c3d0d7"/><rect x="'+(x+122)+'" y="128" width="46" height="20" fill="#d7eee3" stroke="#167451"/>';
  return '<rect x="'+(x+18)+'" y="108" width="196" height="40" rx="5" fill="#eef3f6"/>'+tx(27,123,"fx",10)+tx(53,135,t?"Bonjour":"Hello",12)+'<path d="M'+(x+45)+' 114v28" stroke="#c3d0d7"/>';
 }
 if(index===1){
  if(step===0)return '<rect x="'+(x+75)+'" y="106" width="76" height="44" rx="5" fill="#e7f1eb" stroke="#8eb49f"/><path d="M'+(x+88)+' 118h50 M'+(x+88)+' 127h50 M'+(x+88)+' 136h35" stroke="#4d8c6c" stroke-width="2"/>'+tx(27,157,t?"Fichier .xlsx":"Excel file",9);
  if(step===1)return '<rect x="'+(x+25)+'" y="110" width="184" height="35" rx="4" fill="#eef3f6"/><rect x="'+(x+43)+'" y="136" width="58" height="16" rx="3" fill="#d7eee3"/>'+tx(52,147,t?"Synthèse":"Summary",8)+tx(116,131,t?"Feuille 1":"Sheet 1",9);
  return '<rect x="'+(x+24)+'" y="108" width="184" height="44" rx="4" fill="#eef3f6"/><path d="M'+(x+24)+' 119h184 M'+(x+70)+' 108v44 M'+(x+116)+' 108v44 M'+(x+162)+' 108v44 M'+(x+24)+' 130h184" stroke="#b7c5ce"/><rect x="'+(x+70)+'" y="119" width="92" height="33" fill="#d7eee3" stroke="#167451"/>'+tx(28,164,"A1:C4",9);
 }
 if(index===2){
  if(step===0)return '<rect x="'+(x+28)+'" y="108" width="180" height="40" rx="4" fill="#eef3f6"/><rect x="'+(x+76)+'" y="108" width="48" height="40" fill="#d7eee3" stroke="#167451" stroke-width="1.5"/>'+tx(90,132,"B2",10);
  if(step===1)return '<rect x="'+(x+24)+'" y="108" width="188" height="40" rx="5" fill="#fff" stroke="#b7c5ce"/>'+tx(37,132,t?"Quantité":"Quantity",9)+'<rect x="'+(x+145)+'" y="114" width="52" height="27" rx="3" fill="#d7eee3"/>'+tx(161,132,"46",13);
  return '<rect x="'+(x+26)+'" y="108" width="70" height="38" rx="5" fill="#d7eee3" stroke="#167451"/>'+tx(45,133,"45",13)+'<path d="M'+(x+110)+' 128h35m-8 -7 8 7-8 7" fill="none" stroke="#167451" stroke-width="2"/><rect x="'+(x+158)+'" y="108" width="52" height="38" rx="5" fill="#eef3f6"/>'+tx(169,132,"↶",17);
 }
 if(index===3){
  if(step===0)return '<rect x="'+(x+27)+'" y="108" width="180" height="40" rx="5" fill="#eef3f6"/>'+tx(76,135,t?"Valeur : 0,05":"Value: 0.05",13);
  if(step===1)return '<rect x="'+(x+62)+'" y="108" width="94" height="40" rx="6" fill="#d7eee3" stroke="#167451"/>'+tx(102,135,"%",17);
  return '<rect x="'+(x+27)+'" y="108" width="180" height="40" rx="5" fill="#e7f1eb"/>'+tx(74,135,t?"Affiché : 5 %":"Displayed: 5%",13);
 }
 if(index===4){
  if(step===0)return '<path d="M'+(x+50)+' 108v40 M'+(x+100)+' 108v40 M'+(x+150)+' 108v40 M'+(x+30)+' 120h150" stroke="#a9bac4"/><path d="M'+(x+100)+' 104v-5m-5 5 5-5 5 5 M'+(x+150)+' 104v-5m-5 5 5-5 5 5" stroke="#167451" fill="none" stroke-width="2"/>'+tx(42,164,t?"Double-clic":"Double-click",9);
  if(step===1)return '<rect x="'+(x+25)+'" y="108" width="185" height="40" rx="4" fill="#eef3f6"/><rect x="'+(x+25)+'" y="108" width="185" height="14" fill="#d7eee3"/><path d="M'+(x+25)+' 124h185" stroke="#167451" stroke-width="3"/>'+tx(68,141,t?"Ligne 1 figée":"Row 1 frozen",9);
  return '<rect x="'+(x+30)+'" y="108" width="170" height="40" rx="4" fill="#eef3f6"/><rect x="'+(x+30)+'" y="108" width="170" height="13" fill="#d7eee3"/><path d="M'+(x+45)+' 128h135 M'+(x+45)+' 138h135" stroke="#9eb0bd"/><rect x="'+(x+192)+'" y="143" width="7" height="7" fill="#167451"/><path d="M'+(x+199)+' 146l10-9" stroke="#167451" stroke-width="2"/>';
 }
 if(index===5){
  if(step===0)return '<rect x="'+(x+25)+'" y="108" width="186" height="40" rx="5" fill="#eef3f6"/>'+tx(39,134,"=B2*C2",14);
  if(step===1)return '<rect x="'+(x+25)+'" y="108" width="186" height="40" rx="5" fill="#e7f1eb" stroke="#8eb49f"/>'+tx(43,134,"$F$1",16);
  return '<rect x="'+(x+25)+'" y="108" width="186" height="40" rx="5" fill="#eef3f6"/>'+tx(36,124,"D2  14,85 €",9)+tx(36,140,"D3  19,80 €",9)+tx(145,132,"$F$1",10);
 }
 if(step===0)return '<rect x="'+(x+65)+'" y="106" width="94" height="45" rx="5" fill="#e7f1eb" stroke="#8eb49f"/>'+tx(83,126,"EXCEL",9)+tx(83,141,".xlsx",13);
 if(step===1)return '<rect x="'+(x+77)+'" y="105" width="72" height="48" rx="3" fill="#fff" stroke="#9eb0bd"/><path d="M'+(x+87)+' 116h52 M'+(x+87)+' 125h52 M'+(x+87)+' 134h38" stroke="#a9bac4"/>'+tx(86,166,t?"Aperçu":"Preview",9);
 return '<rect x="'+(x+30)+'" y="108" width="176" height="42" rx="4" fill="#eef3f6"/>'+tx(42,123,"✓ "+(t?"Format":"Format"),9)+tx(42,137,"✓ "+(t?"Feuilles":"Sheets"),9)+tx(42,151,"✓ "+(t?"Données":"Data"),9);
}
function diagram(index,lang){
 var steps=diagramSteps[index][lang],panels=steps.map(function(s,i){
  var x=8+i*254;
  return '<g><rect x="'+x+'" y="8" width="236" height="176" rx="13" fill="#fff" stroke="#dce5e9"/><circle cx="'+(x+25)+'" cy="31" r="13" fill="#17344a"/><text x="'+(x+25)+'" y="35" text-anchor="middle" fill="#fff" font-size="10" font-weight="700">'+s[0]+'</text><text x="'+(x+18)+'" y="70" fill="#183246" font-size="15" font-weight="700">'+escape(s[1])+'</text><text x="'+(x+18)+'" y="89" fill="#60717e" font-size="11">'+escape(s[2])+'</text>'+miniVisual(index,i,x,lang)+'</g>';
 }).join("");
 return '<figure class="lesson-visual"><svg viewBox="0 0 760 192" role="img" aria-label="'+escape(steps.map(function(s){return s[1]+" — "+s[2];}).join("; "))+'" xmlns="http://www.w3.org/2000/svg"><defs><marker id="lesson-arrow-'+index+'" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#167451" stroke-width="1.2"/></marker></defs>'+panels+'<path d="M245 96h18 M499 96h18" stroke="#167451" stroke-width="2.5" marker-end="url(#lesson-arrow-'+index+')"/></svg><figcaption>'+(lang==="fr"?"Schéma de la manipulation — suis les flèches de gauche à droite.":"Workflow diagram — follow the arrows from left to right.")+'</figcaption></figure>';
}
function render(index,lang){
 var item=lessons[index],t=item[lang],steps=t.steps.map(function(s,i){return '<li><b>'+(i+1)+'</b><span>'+escape(s)+'</span></li>';}).join("");
 var controls="";
 if(t.options){controls='<select class="lesson-lab-answer" aria-label="'+escape(t.question)+'"><option value="">'+(lang==="fr"?"Choisir une réponse…":"Choose an answer…")+'</option>'+t.options.map(function(o){return '<option value="'+escape(o[0])+'">'+escape(o[1])+'</option>';}).join("")+'</select>';}
 else{controls='<input class="lesson-lab-answer" type="'+(index===2||index===1?"number":"text")+'" '+(index===1?'min="1" step="1"':'')+' placeholder="'+escape(t.placeholder|| (lang==="fr"?"Ta réponse…":"Your answer…"))+'" autocomplete="off">';}
 var extra=index===2?'<button type="button" class="lesson-lab-secondary" data-lab-reset>'+ (lang==="fr"?"Restaurer 45":"Restore 45")+'</button><p class="lesson-lab-state" data-lab-state>'+ (lang==="fr"?"Valeur actuelle : 45":"Current value: 45")+'</p>':index===4?'<p class="lesson-lab-hint">'+(lang==="fr"?"Astuce : la poignée de recopie est le petit carré en bas à droite de la sélection.":"Tip: the fill handle is the small square at the bottom-right of a selection.")+'</p>':index===5?'<div class="lesson-lab-result" data-lab-result>3 × 4,50 € × 1,10 = 14,85 €</div>':index===3?'<div class="lesson-lab-result" data-lab-result>0,05 → 5 %</div>':'';
 return '<section class="lesson-lab" data-lesson-lab="'+index+'"><div class="lesson-lab-heading"><span>'+(lang==="fr"?"À TOI DE JOUER":"YOUR TURN")+'</span><span>'+(lang==="fr"?"ATELIER GUIDÉ":"GUIDED PRACTICE")+' · '+String(index+1).padStart(2,"0")+'/07</span></div><h3>'+escape(t.title)+'</h3><p class="lesson-lab-intro">'+escape(t.intro)+'</p>'+diagram(index,lang)+'<ol class="lesson-lab-steps">'+steps+'</ol><div class="lesson-lab-task"><b>'+(lang==="fr"?"Vérifie ta compréhension":"Check your understanding")+'</b><label>'+escape(t.question)+'</label>'+controls+extra+'<button type="button" class="lesson-lab-check">'+(lang==="fr"?"Vérifier ma réponse":"Check my answer")+'　→</button><p class="lesson-lab-feedback" aria-live="polite"></p></div></section>';
}
function init(index,lang){
 var root=document.querySelector('[data-lesson-lab="'+index+'"]');if(!root)return;
 var check=root.querySelector(".lesson-lab-check"),answer=root.querySelector(".lesson-lab-answer"),feedback=root.querySelector(".lesson-lab-feedback");
 check.addEventListener("click",function(){
  var value=(answer.value||"").trim(),ok;
  if(index===1)ok=value==="70";
  else if(index===2)ok=value==="46";
  else if(index===5)ok=value.replace(/\s/g,"").toUpperCase()==="=B2*C2*(1+$F$1)";
  else ok=value===lessons[index][lang].answer;
  feedback.textContent=ok?lessons[index][lang].success:lessons[index][lang].error;
  feedback.className="lesson-lab-feedback "+(ok?"is-correct":"is-incorrect");
  if(index===2&&ok){var state=root.querySelector("[data-lab-state]");state.textContent=lang==="fr"?"Valeur actuelle : 46 — clique sur « Restaurer 45 » pour terminer.":"Current value: 46 — click “Restore 45” to finish.";}
  if(index===5&&ok){root.querySelector("[data-lab-result]").textContent=lang==="fr"?"Ligne 2 : 14,85 € · Ligne 3 : 19,80 € · F1 reste fixe.":"Row 2: €14.85 · Row 3: €19.80 · F1 stays fixed.";}
 });
 var reset=root.querySelector("[data-lab-reset]");
 if(reset)reset.addEventListener("click",function(){answer.value="";root.querySelector("[data-lab-state]").textContent=lang==="fr"?"Valeur actuelle : 45 — modification annulée.":"Current value: 45 — change undone.";feedback.textContent=lang==="fr"?"Dans le vrai classeur Excel, vérifie que Ctrl+Z ramène la quantité à 45.":"In the real Excel workbook, check that Ctrl+Z restores the quantity to 45.";feedback.className="lesson-lab-feedback is-correct";});
 if(index===3){var select=root.querySelector("select");select.addEventListener("change",function(){root.querySelector("[data-lab-result]").textContent=select.value==="5"?(lang==="fr"?"0,05 → 5 %":"0.05 → 5%"):(lang==="fr"?"0,05 → 0,05":"0.05 → 0.05");});}
}
window.renderLessonLab=render;
window.initLessonLab=init;
})();