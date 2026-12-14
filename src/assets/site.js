// Small enhancements only: everything works without this file.
(function () {
  "use strict";
  var doc = document.documentElement;

  // Mobile menu
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); }
    });
  }

  // Key scheme switch (Player 1 keys / Player 2 keys / Gamepad), remembered between pages
  function setScheme(s) {
    if (s === "p1") delete doc.dataset.scheme; else doc.dataset.scheme = s;
    try { localStorage.setItem("gf-scheme", s); } catch (e) {}
    document.querySelectorAll(".scheme button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.dataset.scheme === s ? "true" : "false");
    });
  }
  var buttons = document.querySelectorAll(".scheme button");
  if (buttons.length) {
    setScheme(doc.dataset.scheme || "p1");
    buttons.forEach(function (b) { b.addEventListener("click", function () { setScheme(b.dataset.scheme); }); });
  }

  // Gallery filters
  document.querySelectorAll(".filters").forEach(function (bar) {
    var grid = document.getElementById(bar.dataset.for);
    bar.addEventListener("click", function (e) {
      var b = e.target.closest("button");
      if (!b) return;
      bar.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      var f = b.dataset.filter;
      grid.querySelectorAll("[data-cat]").forEach(function (fig) {
        fig.hidden = !(f === "all" || fig.dataset.cat.split(" ").indexOf(f) >= 0);
      });
    });
  });

  // Clips play when they come into view (muted), unless the reader prefers less motion
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var save = navigator.connection && navigator.connection.saveData;
  if (!calm && !save && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting) { v.preload = "auto"; var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        else if (!v.paused) v.pause();
      });
    }, { threshold: 0.6 });
    document.querySelectorAll("video[data-autoplay], .clip video").forEach(function (v) { io.observe(v); });
  }

  // A link to a FAQ answer opens it
  function openTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    var el = id && document.getElementById(id);
    if (el && el.tagName === "DETAILS") el.open = true;
  }
  openTarget();
  window.addEventListener("hashchange", openTarget);

  // Lightbox for screenshots
  var box = document.querySelector(".lightbox");
  if (box && typeof box.showModal === "function") {
    var img = box.querySelector("img"), cap = box.querySelector(".lightbox-caption");
    document.addEventListener("click", function (e) {
      var a = e.target.closest("a[data-lightbox]");
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      img.src = a.getAttribute("href");
      img.alt = a.dataset.caption || "";
      cap.textContent = a.dataset.caption || "";
      box.showModal();
    });
    box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
    box.addEventListener("close", function () { img.removeAttribute("src"); });
  }
})();
