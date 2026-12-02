/* @ds-bundle: {"format":4,"namespace":"KG1","components":[]} */
/* KG1 の小さな道具 v0.1（2026-12-02）。React は使わない。単一 HTML のゲームに貼ってそのまま使える。
   window.KG1 = { icon, setMode, toast, sheet, tabs, seg, sfx, reducedMotion } */
(function () {
  "use strict";
  var doc = document;

  /* ---- アイコン（20px の格子、線 1.6、角は丸める。塗りは使わない） ---- */
  var P = {
    ops: '<path d="M3.5 13a6.5 6.5 0 1 1 13 0"/><path d="M10 13l3-4"/><circle cx="10" cy="13" r="1"/>',
    facility: '<path d="M3.5 9.5 10 4l6.5 5.5"/><path d="M5 8.5V16h10V8.5"/><path d="M8.5 16v-4h3v4"/>',
    manage: '<path d="M2.5 16 8 7l3 4.5 2-3 4.5 7.5z"/><path d="M7 9.5l1 1 1-1"/>',
    money: '<path d="M4 16V11"/><path d="M8 16V6"/><path d="M12 16V9"/><path d="M16 16V4"/>',
    log: '<path d="M5 3.5h7l3 3V16.5H5z"/><path d="M12 3.5v3h3"/><path d="M7.5 10h5M7.5 13h5"/>',
    play: '<path d="M6.5 4.5v11l9-5.5z"/>',
    pause: '<path d="M7 4.5v11M13 4.5v11"/>',
    step: '<path d="M5 4.5v11l7-5.5z"/><path d="M15 4.5v11"/>',
    menu: '<path d="M3.5 6h13M3.5 10h13M3.5 14h13"/>',
    close: '<path d="M5 5l10 10M15 5 5 15"/>',
    alert: '<path d="M10 3.5 17 16H3z"/><path d="M10 8.5v3.5"/><circle cx="10" cy="14" r=".6"/>',
    plus: '<path d="M10 4.5v11M4.5 10h11"/>',
    expand: '<path d="M4 8V4h4M16 8V4h-4M4 12v4h4M16 12v4h-4"/>',
    camera: '<path d="M3.5 7h3l1.5-2h4l1.5 2h3v8.5h-13z"/><circle cx="10" cy="11" r="2.6"/>',
    sound: '<path d="M4 8v4h3l4 3V5L7 8z"/><path d="M14 7.5a3.5 3.5 0 0 1 0 5"/>',
    mute: '<path d="M4 8v4h3l4 3V5L7 8z"/><path d="M14 8l4 4M18 8l-4 4"/>'
  };
  function icon(name, label) {
    var a = label ? ' role="img" aria-label="' + label + '"' : ' aria-hidden="true"';
    return '<svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"' + a + '>' + (P[name] || "") + "</svg>";
  }

  /* ---- 明暗：auto（OS に従う）/ light / dark。保存は try/catch で囲む ---- */
  function setMode(mode, key) {
    var root = doc.documentElement;
    if (mode === "light" || mode === "dark") root.setAttribute("data-mode", mode); else root.removeAttribute("data-mode");
    try { localStorage.setItem(key || "kg1-mode", mode || "auto"); } catch (e) {}
  }
  function loadMode(key) { try { setMode(localStorage.getItem(key || "kg1-mode") || "auto", key); } catch (e) {} }

  /* ---- トースト ---- */
  var toastEl, toastTimer;
  function toast(msg, ms) {
    if (!toastEl) { toastEl = doc.createElement("div"); toastEl.className = "kg1-toast"; toastEl.setAttribute("role", "status"); toastEl.setAttribute("aria-live", "polite"); (doc.querySelector(".kg1") || doc.body).appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.hidden = false;
    toastEl.style.animation = "none"; void toastEl.offsetWidth; toastEl.style.animation = "";
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { toastEl.hidden = true; }, ms || 2600);
  }

  /* ---- シート（スマホは下から、PC は中央）。Esc と背景のタップで閉じる。フォーカスを中に閉じ込める ---- */
  var lastFocus = null;
  function focusables(el) { return [].slice.call(el.querySelectorAll('button:not([disabled]),[href],input:not([disabled]),select,textarea,[tabindex]:not([tabindex="-1"])')); }
  function sheet(overlay, open, opts) {
    opts = opts || {};
    if (open === false) {
      overlay.hidden = true; overlay.onkeydown = null; overlay.onclick = null;
      if (lastFocus && lastFocus.focus) lastFocus.focus();
      return;
    }
    lastFocus = doc.activeElement; overlay.hidden = false;
    var box = overlay.querySelector(".kg1-sheet");
    box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true");
    var f = focusables(box); if (f[0]) f[0].focus();
    overlay.onkeydown = function (e) {
      if (e.key === "Escape" && !opts.required) sheet(overlay, false);
      if (e.key === "Tab") { var f = focusables(box), a = f[0], z = f[f.length - 1]; if (!a) return; if (e.shiftKey && doc.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && doc.activeElement === z) { e.preventDefault(); a.focus(); } }
    };
    overlay.onclick = function (e) { if (e.target === overlay && !opts.required) sheet(overlay, false); };
  }

  /* ---- タブ：role=tablist の中の button。左右キーで移動。onChange(index, button) ---- */
  function tabs(list, onChange) {
    var bs = [].slice.call(list.querySelectorAll("button"));
    list.setAttribute("role", "tablist");
    function pick(i, focus) {
      bs.forEach(function (b, j) { b.setAttribute("role", "tab"); b.setAttribute("aria-selected", String(i === j)); b.tabIndex = i === j ? 0 : -1; });
      if (focus) bs[i].focus();
      if (onChange) onChange(i, bs[i]);
    }
    bs.forEach(function (b, i) {
      b.addEventListener("click", function () { pick(i); });
      b.addEventListener("keydown", function (e) {
        var vertical = list.classList.contains("is-rail");
        var next = vertical ? "ArrowDown" : "ArrowRight", prev = vertical ? "ArrowUp" : "ArrowLeft";
        if (e.key === next) { e.preventDefault(); pick((i + 1) % bs.length, true); }
        if (e.key === prev) { e.preventDefault(); pick((i - 1 + bs.length) % bs.length, true); }
      });
    });
    var cur = bs.findIndex(function (b) { return b.getAttribute("aria-selected") === "true"; });
    pick(cur < 0 ? 0 : cur);
    return { pick: pick };
  }

  /* ---- セグメント：どれか 1 つを aria-pressed に ---- */
  function seg(group, onChange) {
    var bs = [].slice.call(group.querySelectorAll("button"));
    bs.forEach(function (b, i) { b.addEventListener("click", function () { bs.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); if (onChange) onChange(i, b); }); });
  }

  /* ---- 効果音：ファイルを使わずに合成する。最初は切っておき、プレイヤーが入れたら鳴らす ---- */
  var ac = null, sfxOn = false;
  var TONES = { tap: [[660, .03]], ok: [[660, .06], [880, .09]], good: [[523, .07], [659, .07], [784, .12]], bad: [[330, .09], [247, .16]], alert: [[880, .07], [0, .05], [880, .07]] };
  function sfx(name) {
    if (name === true || name === false) { sfxOn = name; return; }
    if (!sfxOn) return;
    try {
      ac = ac || new (window.AudioContext || window.webkitAudioContext)();
      var t = ac.currentTime;
      (TONES[name] || TONES.tap).forEach(function (n) {
        if (n[0]) { var o = ac.createOscillator(), g = ac.createGain(); o.type = "triangle"; o.frequency.value = n[0]; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.12, t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + n[1]); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + n[1] + .02); }
        t += n[1];
      });
    } catch (e) {}
  }

  function reducedMotion() { return !!(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches); }

  window.KG1 = { version: "0.1.0", icon: icon, icons: Object.keys(P), setMode: setMode, loadMode: loadMode, toast: toast, sheet: sheet, tabs: tabs, seg: seg, sfx: sfx, reducedMotion: reducedMotion };
})();
