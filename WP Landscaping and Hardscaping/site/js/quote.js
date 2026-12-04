/* WP Landscaping & Hardscaping: project planner + three-step quote form. */
(function () {
  "use strict";
  var cfg = window.WP_CONFIG || {};
  var STORE = "wp-planner-v1";

  function money(n) {
    if (n >= 1000) return "$" + (Math.round(n / 100) * 100).toLocaleString("en-US");
    return "$" + Math.round(n).toLocaleString("en-US");
  }

  /* ---------------- Planner ---------------- */
  var rowsEl = document.getElementById("planner-rows");
  var rangeEl = document.getElementById("planner-range");
  var listEl = document.getElementById("planner-list");
  var planner = cfg.planner || [];
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(STORE) || "{}"); } catch (e) { saved = {}; }

  function plannerState() {
    var picked = [];
    planner.forEach(function (p) {
      var cb = document.getElementById("pl-" + p.id);
      var qty = document.getElementById("pl-" + p.id + "-qty");
      if (cb && cb.checked) {
        var q = p.fixed ? 1 : Math.max(0, parseFloat(qty.value) || 0);
        picked.push({ id: p.id, name: p.name, qty: q, unit: p.unit, low: p.low * q, high: p.high * q, fixed: p.fixed });
      }
    });
    return picked;
  }

  function renderTotal() {
    if (!rangeEl) return;
    var picked = plannerState();
    var store = {};
    picked.forEach(function (p) { store[p.id] = p.qty; });
    try { localStorage.setItem(STORE, JSON.stringify(store)); } catch (e) {}
    listEl.innerHTML = "";
    if (!picked.length) {
      rangeEl.textContent = "Pick a project";
      var li = document.createElement("li");
      li.textContent = "Tick what you're thinking about and set rough sizes.";
      listEl.appendChild(li);
      return;
    }
    var lo = 0, hi = 0;
    picked.forEach(function (p) {
      lo += p.low; hi += p.high;
      var li = document.createElement("li");
      li.textContent = p.name + (p.fixed ? "" : " (" + p.qty.toLocaleString("en-US") + " " + p.unit + ")") + ": " + money(p.low) + " to " + money(p.high);
      listEl.appendChild(li);
    });
    rangeEl.textContent = money(lo) + " to " + money(hi);
  }

  if (rowsEl) {
    planner.forEach(function (p) {
      var row = document.createElement("div");
      row.className = "p-row";
      var has = Object.prototype.hasOwnProperty.call(saved, p.id);
      row.innerHTML =
        '<input type="checkbox" id="pl-' + p.id + '"' + (has ? " checked" : "") + ">" +
        '<label for="pl-' + p.id + '">' + p.name + "</label>" +
        (p.fixed
          ? '<span class="unit">priced per project<input type="hidden" id="pl-' + p.id + '-qty" value="1"></span>'
          : '<span class="unit"><label class="visually-hidden" for="pl-' + p.id + '-qty">' + p.name + " size in " + p.unit + "</label>" +
            '<input type="number" inputmode="decimal" min="0" step="any" id="pl-' + p.id + '-qty" value="' + (has ? saved[p.id] : p.def) + '"' + (has ? "" : " disabled") + ">" + p.unit + "</span>");
      rowsEl.appendChild(row);
      var cb = row.querySelector('input[type="checkbox"]');
      var qty = row.querySelector('input[type="number"]');
      cb.addEventListener("change", function () { if (qty) qty.disabled = !cb.checked; renderTotal(); });
      if (qty) qty.addEventListener("input", renderTotal);
    });
    renderTotal();

    var toForm = document.getElementById("planner-to-form");
    if (toForm) toForm.addEventListener("click", function () {
      // carry the picked services into step 1 of the form
      var picked = plannerState();
      var map = { pavers: "Pavers and patios", wall: "Retaining walls", kitchen: "Outdoor kitchens and fire pits", drain: "Grading and drainage", sod: "Sod installation", beds: "Landscape installation", straw: "Pine straw, mulch and rock", irrigation: "Irrigation", lighting: "Landscape lighting", tree: "Tree removal and trimming" };
      picked.forEach(function (p) {
        var box = document.querySelector('input[name="services"][value="' + map[p.id] + '"]');
        if (box) box.checked = true;
      });
    });
  }

  /* ---------------- Quote form ---------------- */
  var form = document.getElementById("quote-form");
  if (!form) return;
  var steps = Array.prototype.slice.call(form.querySelectorAll("fieldset[data-step]"));
  var markers = Array.prototype.slice.call(document.querySelectorAll(".form-steps li"));
  var back = document.getElementById("q-back");
  var next = document.getElementById("q-next");
  var submit = document.getElementById("q-submit");
  var statusEl = document.getElementById("q-status");
  var current = 0;

  // ?service=pavers style deep links from service pages
  var params = new URLSearchParams(location.search);
  var pre = params.get("service");
  if (pre) {
    var box = form.querySelector('input[name="services"][value="' + pre + '"]');
    if (box) box.checked = true;
  }

  function show(i) {
    current = i;
    steps.forEach(function (s, n) { s.hidden = n !== i; });
    markers.forEach(function (m, n) {
      m.classList.toggle("done", n < i);
      if (n === i) m.setAttribute("aria-current", "step"); else m.removeAttribute("aria-current");
    });
    back.hidden = i === 0;
    next.hidden = i === steps.length - 1;
    submit.hidden = i !== steps.length - 1;
  }

  function setError(field, msg) {
    var err = document.getElementById(field.getAttribute("data-err") || (field.id + "-err"));
    if (msg) field.setAttribute("aria-invalid", "true"); else field.removeAttribute("aria-invalid");
    if (err) err.textContent = msg || "";
  }

  function validateStep(i) {
    var ok = true, first = null;
    var fs = steps[i];
    if (i === 0) {
      var any = fs.querySelectorAll('input[name="services"]:checked').length > 0;
      var err = document.getElementById("services-err");
      err.textContent = any ? "" : "Pick at least one service so we know what to look at.";
      if (!any) { ok = false; first = fs.querySelector('input[name="services"]'); }
    }
    fs.querySelectorAll("[required]").forEach(function (f) {
      var v = (f.value || "").trim(), msg = "";
      if (!v) msg = f.getAttribute("data-msg") || "This is needed.";
      else if (f.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = "Enter an email like name@example.com.";
      else if (f.type === "tel" && v.replace(/\D/g, "").length < 10) msg = "Enter a 10-digit phone number.";
      setError(f, msg);
      if (msg) { ok = false; if (!first) first = f; }
    });
    var zip = fs.querySelector("#q-zip");
    if (zip && zip.value.trim() && !/^\d{5}(-\d{4})?$/.test(zip.value.trim())) {
      setError(zip, "Enter a 5-digit ZIP code."); ok = false; if (!first) first = zip;
    }
    if (first) first.focus();
    return ok;
  }

  next.addEventListener("click", function () { if (validateStep(current)) { show(current + 1); steps[current].querySelector("legend").focus(); } });
  back.addEventListener("click", function () { show(current - 1); steps[current].querySelector("legend").focus(); });
  form.querySelectorAll("input, select, textarea").forEach(function (f) {
    f.addEventListener("input", function () { if (f.getAttribute("aria-invalid")) setError(f, ""); });
  });

  function summary() {
    var fd = new FormData(form);
    var lines = [];
    lines.push("Services: " + fd.getAll("services").join(", "));
    var plan = plannerState();
    if (plan.length) lines.push("Planner: " + plan.map(function (p) { return p.name + (p.fixed ? "" : " " + p.qty + " " + p.unit); }).join("; "));
    [["Property type", "propertyType"], ["Street address", "address"], ["City", "city"], ["ZIP", "zip"], ["Timeline", "timeline"], ["Budget", "budget"], ["Have plans/drawings", "plans"], ["Name", "name"], ["Phone", "phone"], ["Email", "email"], ["Best way to reach", "contactPref"], ["Details", "message"]]
      .forEach(function (pair) { var v = fd.get(pair[1]); if (v && String(v).trim()) lines.push(pair[0] + ": " + String(v).trim()); });
    var photos = form.querySelector("#q-photos");
    if (photos && photos.files.length) lines.push("Photos: " + photos.files.length + " attached" + (cfg.formEndpoint ? "" : " (please attach them to this email)"));
    return lines.join("\n");
  }

  function done(text, viaEmail) {
    var wrap = document.getElementById("quote-wrap");
    wrap.innerHTML =
      '<div class="success" tabindex="-1" id="q-done"><h2>Request sent</h2>' +
      (viaEmail
        ? "<p>Your email app should have opened with your request filled in. Press send there and we'll call you back within one business day. If nothing opened, call us or email <a href=\"mailto:" + cfg.email + "\">" + cfg.email + "</a> and paste the summary below.</p>"
        : "<p>Thanks. We have your request and will call you within one business day to set up a site walk.</p>") +
      '<p><strong>What you sent</strong></p><div class="summary-box"></div>' +
      '<p style="margin-top:1.25rem"><a class="btn btn--green" href="index.html">Back to home</a></p></div>';
    wrap.querySelector(".summary-box").textContent = text;
    document.getElementById("q-done").focus();
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validateStep(current)) return;
    if (form.querySelector('input[name="company"]').value) return; // honeypot: bots fill this
    var text = summary();
    if (cfg.formEndpoint) {
      submit.disabled = true;
      statusEl.textContent = "Sending...";
      var fd = new FormData(form);
      fd.append("summary", text);
      fetch(cfg.formEndpoint, { method: "POST", body: fd, headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); done(text, false); })
        .catch(function () {
          submit.disabled = false;
          statusEl.textContent = "That didn't go through. Check your connection and press Send again, or call " + cfg.phoneDisplay + ".";
        });
    } else {
      var subject = "Quote request: " + (new FormData(form).get("name") || "website visitor");
      window.location.href = "mailto:" + cfg.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text);
      done(text, true);
    }
  });

  show(0);
})();
