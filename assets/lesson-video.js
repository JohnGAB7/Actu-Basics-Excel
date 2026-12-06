/* Vidéo de démonstration en tête de chaque leçon du Niveau 1.
 *
 * Tant qu'une vidéo n'a pas d'identifiant YouTube, le site lit le fichier MP4 hébergé ici (videos/niveau-1/).
 * Dès qu'elle est publiée sur YouTube, il suffit de renseigner son identifiant ci-dessous (la partie après « v= »
 * dans l'adresse YouTube) : le site affiche alors le lecteur YouTube, et les visionnages sur le site comptent
 * comme vues YouTube.
 */
(function () {
  var YOUTUBE = {
    "f01-01-fr": "", "f01-01-en": "",
    "f01-02-fr": "", "f01-02-en": "",
    "f01-03-fr": "", "f01-03-en": "",
    "f01-04-fr": "", "f01-04-en": "",
    "f01-05-fr": "", "f01-05-en": "",
    "f01-06-fr": "", "f01-06-en": "",
    "f01-07-fr": "", "f01-07-en": ""
  };

  var LABELS = {
    fr: { kicker: "DÉMONSTRATION VIDÉO", subtitles: "Sous-titres français", transcript: "Lire la transcription",
          loading: "Chargement de la transcription…", failed: "La transcription ne peut pas être chargée pour le moment.",
          videoFailed: "La vidéo ne peut pas être chargée pour le moment. Réessaie plus tard ou poursuis avec la leçon ci-dessous." },
    en: { kicker: "VIDEO DEMONSTRATION", subtitles: "English subtitles", transcript: "Read the transcript",
          loading: "Loading the transcript…", failed: "The transcript cannot be loaded right now.",
          videoFailed: "The video cannot be loaded right now. Try again later or continue with the lesson below." }
  };

  function renderLessonVideo(index, lang) {
    if (index < 0 || index > 6) return "";
    lang = lang === "en" ? "en" : "fr";
    var key = "f01-0" + (index + 1) + "-" + lang;
    var l = LABELS[lang];
    var player, transcript = "";
    var id = YOUTUBE[key];
    if (id && /^[A-Za-z0-9_-]{6,20}$/.test(id)) {
      player = '<div class="lesson-video-frame"><iframe src="https://www.youtube.com/embed/' + id + '?rel=0" ' +
        'title="' + l.kicker + '" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; ' +
        'gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>';
    } else {
      var base = "./videos/niveau-1/actu-basics-" + key + "-v01";
      player = '<video class="lesson-video-player" controls preload="metadata" playsinline poster="' + base + '.jpg">' +
        '<source src="' + base + '.mp4" type="video/mp4">' +
        '<track kind="subtitles" src="' + base + '.vtt" srclang="' + lang + '" label="' + l.subtitles + '">' +
        '</video>' +
        '<p class="lesson-video-error" hidden>' + l.videoFailed + '</p>';
    }
    transcript = '<details class="lesson-video-transcript" data-vtt="./videos/niveau-1/actu-basics-' + key +
      '-v01.vtt" data-lang="' + lang + '"><summary>' + l.transcript + '</summary><div class="lesson-video-text"></div></details>';
    return '<section class="lesson-video" aria-label="' + l.kicker + '"><small>' + l.kicker + '</small>' + player + transcript + '</section>';
  }

  // Transcription : texte des sous-titres, sans minutage, chargé à la première ouverture.
  function vttToParagraphs(vtt) {
    var cues = vtt.replace(/\r/g, "").split(/\n\n+/), lines = [];
    cues.forEach(function (cue) {
      var parts = cue.split("\n").filter(function (line) {
        return line && line !== "WEBVTT" && !/^\d+$/.test(line) && line.indexOf("-->") < 0;
      });
      if (parts.length) lines.push(parts.join(" "));
    });
    var text = lines.join(" ").replace(/\s+/g, " ").trim();
    return text.split(/(?<=[.!?…])\s+(?=[A-ZÀ-Ý«])/).reduce(function (out, sentence, i) {
      if (i % 3 === 0) out.push([]);
      out[out.length - 1].push(sentence);
      return out;
    }, []).map(function (group) {
      var p = document.createElement("p");
      p.textContent = group.join(" ");
      return p;
    });
  }

  document.addEventListener("toggle", function (event) {
    var box = event.target;
    if (!box.classList || !box.classList.contains("lesson-video-transcript") || !box.open || box.dataset.loaded) return;
    var l = LABELS[box.dataset.lang] || LABELS.fr, target = box.querySelector(".lesson-video-text");
    box.dataset.loaded = "1";
    target.textContent = l.loading;
    fetch(box.dataset.vtt, { cache: "no-cache" }).then(function (res) {
      if (!res.ok) throw new Error(res.status);
      return res.text();
    }).then(function (vtt) {
      target.textContent = "";
      vttToParagraphs(vtt).forEach(function (p) { target.appendChild(p); });
    }).catch(function () {
      target.textContent = l.failed;
      delete box.dataset.loaded;
    });
  }, true);

  // Vidéo introuvable ou illisible : message clair à la place d'un lecteur vide.
  document.addEventListener("error", function (event) {
    var el = event.target, video = el && el.tagName === "SOURCE" ? el.parentNode : el;
    if (!video || !video.classList || !video.classList.contains("lesson-video-player")) return;
    var message = video.parentNode.querySelector(".lesson-video-error");
    if (message) message.hidden = false;
    video.hidden = true;
  }, true);

  window.renderLessonVideo = renderLessonVideo;
})();
