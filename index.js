(function () {
  "use strict";

  var DEFAULT_LANG = "fr";
  var SUPPORTED = ["fr", "en"];
  var STORAGE_KEY = "locale";
  var translations = window.CV_TRANSLATIONS || {};

  var textNodes = document.querySelectorAll("[data-i18n]");
  var attrNodes = document.querySelectorAll("[data-i18n-attr]");
  var buttons = document.querySelectorAll(".lang-switch__btn");

  // Le HTML est rédigé en français : on le mémorise une fois pour pouvoir y revenir sans recharger.
  var french = {};
  textNodes.forEach(function (el) {
    var key = el.getAttribute("data-i18n");
    if (!(key in french)) french[key] = el.innerHTML.trim();
  });
  attrNodes.forEach(function (el) {
    parseAttrs(el).forEach(function (pair) {
      if (!(pair.key in french)) french[pair.key] = el.getAttribute(pair.attr);
    });
  });
  translations.fr = french;

  // data-i18n-attr="content:meta.description;title:autre.cle"
  function parseAttrs(el) {
    return el
      .getAttribute("data-i18n-attr")
      .split(";")
      .map(function (part) {
        var bits = part.split(":");
        return { attr: bits[0].trim(), key: (bits[1] || "").trim() };
      })
      .filter(function (pair) {
        return pair.attr && pair.key;
      });
  }

  function lookup(lang, key) {
    var dict = translations[lang] || {};
    return key in dict ? dict[key] : french[key];
  }

  function readStoredLang() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function storeLang(lang) {
    try {
      localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {
      /* stockage indisponible (navigation privée) : la langue ne sera simplement pas mémorisée */
    }
  }

  function initialLang() {
    var stored = readStoredLang();
    if (SUPPORTED.indexOf(stored) !== -1) return stored;
    var browser = (navigator.language || "").slice(0, 2).toLowerCase();
    return SUPPORTED.indexOf(browser) !== -1 ? browser : DEFAULT_LANG;
  }

  function applyLang(lang) {
    textNodes.forEach(function (el) {
      el.innerHTML = lookup(lang, el.getAttribute("data-i18n"));
    });
    attrNodes.forEach(function (el) {
      parseAttrs(el).forEach(function (pair) {
        el.setAttribute(pair.attr, lookup(lang, pair.key));
      });
    });
    document.documentElement.lang = lang;
    buttons.forEach(function (btn) {
      var active = btn.getAttribute("data-lang") === lang;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });
  }

  buttons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var lang = btn.getAttribute("data-lang");
      storeLang(lang);
      applyLang(lang);
    });
  });

  applyLang(initialLang());
})();
