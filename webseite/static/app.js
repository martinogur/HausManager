// Hausmeister Helden – kleine Helfer. Besucherstatistik (Microsoft Clarity) lädt nur nach Einwilligung.
(function () {
  var WA = "4952413389748";
  var MAIL = "info@haus-meister-helden.de";

  // Menü
  var t = document.querySelector(".nav-toggle"), n = document.getElementById("nav");
  if (t && n) {
    t.addEventListener("click", function () {
      var o = n.classList.toggle("open");
      t.setAttribute("aria-expanded", o ? "true" : "false");
    });
    n.addEventListener("click", function (e) { if (e.target.tagName === "A") { n.classList.remove("open"); t.setAttribute("aria-expanded", "false"); } });
  }

  // Einblenden beim Scrollen
  var els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add("in"); }); }

  // Preisrechner – Preise kommen aus portal/app/vertrieb/preisliste.json (von build.py eingebettet, netto, Cent)
  var calc = document.getElementById("rechner"), PE = document.getElementById("hh-preise");
  if (calc && PE) {
    var PR = JSON.parse(PE.textContent), WD = PR.wd;
    var W = 52 / 12, $ = function (id) { return calc.querySelector("#" + id); };
    var num = function (id) { var v = parseFloat($(id).value); return isNaN(v) || v < 0 ? 0 : v; };
    var total = $("summe"), list = $("aufstellung"), cta = $("rechner-cta");
    var eur = function (v) { return v.toLocaleString("de-DE", { minimumFractionDigits: 0, maximumFractionDigits: 0 }) + " €"; };
    function upd() {
      var on = {}; calc.querySelectorAll("input[name=l]").forEach(function (c) { on[c.value] = c.checked; });
      calc.querySelectorAll(".calc-grid .field").forEach(function (f) { f.hidden = !on[f.getAttribute("data-for")]; });
      var rows = [], sum = 0, text = [];
      if (on.reinigung) {
        var th = Math.max(1, num("r-th")), et = Math.max(1, num("r-et")), z = $("r-int").value === "z";
        var proR = th * (PR.th_grund + PR.th_etage * et) / 100 * (z ? 1 + PR.th_zuschlag : 1), v = proR * (z ? W / 2 : W);
        sum += v; rows.push(["Treppenhausreinigung (" + (z ? "14-täglich" : "wöchentlich") + ")", eur(v)]);
        text.push("Treppenhaus " + th + "x" + et + " Etagen " + (z ? "14-täglich" : "wöchentlich"));
      }
      if (on.garten) { var g = num("r-qm") * 0.35; sum += g; rows.push(["Gartenpflege (" + num("r-qm") + " m²)", eur(g)]); text.push("Garten " + num("r-qm") + " m²"); }
      if (on.muell) { var m = num("r-ab") * (PR.mu_termin + 2 * PR.mu_leerung) / 100; sum += m; rows.push(["Mülltonnen-Service", eur(m)]); text.push("Mülltonnen " + num("r-ab") + " Termine/Monat"); }
      var wtxt = "";
      if (on.winter) {
        var lfm = num("r-m"), mehr = Math.max(0, lfm - WD.grund_meter);
        var streu = (WD.streu_bis_25m + WD.streu_je_weiterer_m * mehr) / 100, raeum = (WD.raeum_bis_25m + WD.raeum_je_weiterer_m * mehr) / 100;
        var eur2 = function (v) { return v.toLocaleString("de-DE", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
        rows.push(["Winterdienst: Bereitstellung je Saison", eur2(WD.bereitstellung / 100)]);
        rows.push(["… je Streueinsatz / Räumen + Streuen (" + lfm + " m)", eur2(streu) + " / " + eur2(raeum)]);
        rows.push(["… oder Saisonpauschale, alle Einsätze inkl.", eur2((PR.wd_grund + PR.wd_lfm * lfm) / 100)]);
        rows.push(["… privat inkl. 19 % MwSt.: Bereitstellung / je Streueinsatz", eur2(WD.bereitstellung / 100 * 1.19) + " / " + eur2(streu * 1.19)]);
        wtxt = " + Winterdienst (Bereitstellung " + eur2(WD.bereitstellung / 100) + "/Saison + " + eur2(streu) + " je Einsatz)";
        text.push("Winterdienst " + lfm + " m");
      }
      total.textContent = (sum || !on.winter) ? eur(sum) : "– €";
      list.innerHTML = rows.length ? rows.map(function (r) { return "<li><span>" + r[0] + "</span><b>" + r[1] + "</b></li>"; }).join("") + (sum ? "<li><span>inkl. 19 % MwSt.</span><b>" + eur(sum * 1.19) + "</b></li>" : "") : "<li><span>Bitte mindestens eine Leistung wählen</span></li>";
      var msg = "Hallo Hausmeister Helden, ich hätte gern ein Festpreis-Angebot: " + (text.join(", ") || "Hausmeisterservice") + ". Richtwert laut Rechner: ca. " + eur(sum) + " netto/Monat" + wtxt + ".";
      cta.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(msg);
    }
    calc.addEventListener("input", upd); calc.addEventListener("change", upd); upd();
  }

  // Anfrageformular: baut eine WhatsApp-Nachricht oder E-Mail – es werden keine Daten auf dem Server gespeichert.
  var f = document.getElementById("anfrage");
  if (f) {
    function text() {
      var d = new FormData(f), s = "Anfrage über die Webseite\n";
      [["name", "Name"], ["firma", "Firma/Verwaltung"], ["telefon", "Telefon"], ["ort", "Objekt/Ort"], ["leistung", "Leistung"], ["nachricht", "Nachricht"]].forEach(function (k) {
        var v = (d.get(k[0]) || "").toString().trim(); if (v) s += k[1] + ": " + v + "\n";
      });
      return s;
    }
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!f.reportValidity()) return;
      var via = e.submitter && e.submitter.value === "mail" ? "mail" : "wa";
      ev(via === "mail" ? "formular_email" : "formular_whatsapp");
      if (via === "mail") {
        var h = document.getElementById("anfrage-hilfe"), hw = document.getElementById("hilfe-wa");
        if (hw) hw.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(text());
        if (h) setTimeout(function () { h.hidden = false; }, 1200);
      }
      if (via === "mail") location.href = "mailto:" + MAIL + "?subject=" + encodeURIComponent("Anfrage Hausmeisterservice") + "&body=" + encodeURIComponent(text());
      else window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(text()), "_blank", "noopener");
    });
    var hk = document.getElementById("hilfe-kopieren");
    if (hk) hk.addEventListener("click", function () {
      var t = text();
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { hk.textContent = "Kopiert ✓"; ev("formular_text_kopiert"); },
        function () { window.prompt("Text markieren und kopieren:", t); });
    });
    var begonnen = false;
    f.addEventListener("focusin", function () { if (!begonnen) { begonnen = true; ev("formular_begonnen"); } });
  }
  if (calc) { var rb = false; calc.addEventListener("input", function () { if (!rb) { rb = true; ev("rechner_benutzt"); } }); }

  // Klicks auf Kontaktwege zählen (nur wenn Statistik erlaubt)
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a"); if (!a) return;
    var h = a.getAttribute("href") || "";
    if (a.id === "rechner-cta") ev("rechner_anfrage_whatsapp");
    else if (h.indexOf("tel:") === 0) ev("klick_anruf");
    else if (h.indexOf("wa.me") > -1) ev("klick_whatsapp");
    else if (h.indexOf("mailto:") === 0) ev("klick_email");
  });

  // Einwilligung für die Besucherstatistik (Microsoft Clarity)
  var CID = (document.querySelector("meta[name=hh-clarity]") || {}).content || "", KEY = "hh-statistik";
  function wahl(v) { try { if (v) localStorage.setItem(KEY, v); return localStorage.getItem(KEY); } catch (x) { return null; } }
  function laden() {
    if (!CID || window.clarity) return;
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, "clarity", "script", CID);
    window.clarity("consentv2", { ad_Storage: "denied", analytics_Storage: "granted" });
  }
  function banner() {
    if (document.getElementById("statistik-banner")) return;
    var b = document.createElement("div"); b.id = "statistik-banner"; b.className = "consent"; b.setAttribute("role", "dialog"); b.setAttribute("aria-label", "Besucherstatistik");
    b.innerHTML = '<p><b>Dürfen wir zählen?</b> Mit Ihrer Erlaubnis nutzen wir Microsoft Clarity (setzt Cookies), um zu sehen, wie unsere Seite genutzt wird und was wir besser machen können. Ohne Erlaubnis läuft keine Statistik. <a href="datenschutz.html#statistik">Mehr erfahren</a></p>' +
      '<div class="btn-row"><button type="button" class="btn btn-ghost" data-v="nein">Ablehnen</button><button type="button" class="btn btn-ghost" data-v="ja">Statistik erlauben</button></div>';
    b.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-v"); if (!v) return;
      var vorher = wahl(); wahl(v); b.remove();
      if (v === "ja") laden();
      else if (vorher === "ja") { if (window.clarity) window.clarity("consentv2", { ad_Storage: "denied", analytics_Storage: "denied" }); location.reload(); }
    });
    document.body.appendChild(b);
  }
  if (CID) {
    if (wahl() === "ja") laden(); else if (!wahl()) banner();
    document.querySelectorAll("[data-statistik]").forEach(function (l) { l.addEventListener("click", function (e) { e.preventDefault(); banner(); }); });
  }
  function ev(name) { if (window.clarity && wahl() === "ja") try { window.clarity("event", name); } catch (x) {} }
})();
