/* WP Landscaping & Hardscaping: shared page behaviour (no dependencies). */
(function () {
  "use strict";
  var cfg = window.WP_CONFIG || {};

  /* Contact details: one source of truth in config.js */
  document.querySelectorAll("[data-phone]").forEach(function (a) {
    if (cfg.phoneDisplay && a.hasAttribute("data-phone-text")) a.textContent = a.getAttribute("data-phone-text").replace("{phone}", cfg.phoneDisplay);
    if (cfg.phoneHref && a.tagName === "A") a.href = "tel:" + cfg.phoneHref;
  });
  document.querySelectorAll("[data-email]").forEach(function (a) {
    if (!cfg.email) return;
    a.textContent = cfg.email;
    if (a.tagName === "A") a.href = "mailto:" + cfg.email;
  });

  /* Mobile menu */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.textContent = "Menu";
        toggle.focus();
      }
    });
  }

  /* Season calendar: mark the current season */
  var month = new Date().getMonth(); // 0 = Jan
  var season = month === 11 || month <= 1 ? "winter" : month <= 4 ? "spring" : month <= 7 ? "summer" : "fall";
  var now = document.querySelector('.season[data-season="' + season + '"]');
  if (now) now.classList.add("is-now");

  /* Before / after slider */
  document.querySelectorAll(".ba").forEach(function (ba) {
    var input = ba.querySelector('input[type="range"]');
    if (!input) return;
    var set = function () { ba.style.setProperty("--pos", input.value + "%"); };
    input.addEventListener("input", set);
    set();
  });

  /* Gallery filters */
  var filters = document.querySelector(".filters");
  if (filters) {
    var items = document.querySelectorAll(".gallery [data-cat]");
    var status = document.getElementById("gallery-status");
    filters.addEventListener("click", function (e) {
      var btn = e.target.closest("button[data-filter]");
      if (!btn) return;
      var f = btn.getAttribute("data-filter");
      filters.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      var shown = 0;
      items.forEach(function (it) {
        var match = f === "all" || it.getAttribute("data-cat") === f;
        it.hidden = !match;
        if (match) shown++;
      });
      if (status) status.textContent = "Showing " + shown + " project" + (shown === 1 ? "" : "s");
    });
  }

  /* Footer year */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
