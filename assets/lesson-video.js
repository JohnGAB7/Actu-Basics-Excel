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
    fr: { kicker: "DÉMONSTRATION VIDÉO", subtitles: "Sous-titres français" },
    en: { kicker: "VIDEO DEMONSTRATION", subtitles: "English subtitles" }
  };

  function renderLessonVideo(index, lang) {
    if (index < 0 || index > 6) return "";
    lang = lang === "en" ? "en" : "fr";
    var key = "f01-0" + (index + 1) + "-" + lang;
    var l = LABELS[lang];
    var player;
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
        '</video>';
    }
    return '<section class="lesson-video" aria-label="' + l.kicker + '"><small>' + l.kicker + '</small>' + player + '</section>';
  }

  window.renderLessonVideo = renderLessonVideo;
})();
