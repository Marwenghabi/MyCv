(function () {
  "use strict";

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Barre de progression de lecture en haut de la page
  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);

  function updateProgress() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - doc.clientHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? doc.scrollTop / max : 0) + ")";
  }
  window.addEventListener("scroll", updateProgress, { passive: true });
  window.addEventListener("resize", updateProgress);
  updateProgress();

  // Sans IntersectionObserver ou si l'utilisateur limite les animations, tout reste simplement visible.
  if (reduceMotion || !("IntersectionObserver" in window)) return;

  // La classe n'est posée que si le JS tourne : sans JS, rien n'est masqué.
  document.documentElement.classList.add("js-anim");

  var selectors = [
    "section.resume-section h2",
    ".section-subtitle",
    ".resume-item",
    ".project-card",
    ".skill-group",
    ".dev-icons .list-inline-item",
    ".cert-list li",
    ".lang-list li",
    ".interest-list li",
    ".fa-ul li"
  ];

  var targets = document.querySelectorAll(selectors.join(","));

  // Décalage en cascade entre éléments frères (cartes d'une même grille, tuiles d'icônes…)
  targets.forEach(function (el) {
    var index = Array.prototype.indexOf.call(el.parentNode.children, el);
    el.style.setProperty("--reveal-delay", Math.min(index, 8) * 60 + "ms");
    el.classList.add("reveal");
  });

  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { rootMargin: "0px 0px -8% 0px", threshold: 0.12 }
  );

  targets.forEach(function (el) {
    observer.observe(el);
  });

  // Les chiffres clés comptent jusqu'à leur valeur à la première apparition
  document.querySelectorAll(".profile-stats strong").forEach(function (el) {
    var match = el.textContent.match(/^(\D*)(\d+)(.*)$/);
    if (!match) return;
    var prefix = match[1];
    var target = parseInt(match[2], 10);
    var suffix = match[3];
    var start = null;
    var duration = 1200;

    function step(time) {
      if (start === null) start = time;
      var progress = Math.min((time - start) / duration, 1);
      var eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = prefix + Math.round(target * eased) + suffix;
      if (progress < 1) window.requestAnimationFrame(step);
    }

    el.textContent = prefix + "0" + suffix;
    window.requestAnimationFrame(step);
  });
})();
