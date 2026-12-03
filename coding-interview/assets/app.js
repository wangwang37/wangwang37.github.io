/* 面试手撕代码 20 题 —— 页面交互：语言切换、复制、练习模式、已掌握标记、手机目录 */
(function () {
  "use strict";

  var store = {
    get: function (k, d) {
      try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; }
    },
    set: function (k, v) {
      try { localStorage.setItem(k, v); } catch (e) { /* 隐私模式下忽略 */ }
    }
  };

  /* ---------- Python / Java 切换（全站记住选择） ---------- */
  function setLang(lang) {
    document.querySelectorAll(".code-group").forEach(function (g) {
      var pres = g.querySelectorAll("pre[data-lang]");
      var use = g.querySelector('pre[data-lang="' + lang + '"]') ? lang : (pres[0] && pres[0].dataset.lang);
      g.querySelectorAll(".tab").forEach(function (b) { b.classList.toggle("active", b.dataset.lang === use); });
      g.querySelectorAll("pre[data-lang]").forEach(function (p) { p.hidden = p.dataset.lang !== use; });
    });
    document.querySelectorAll(".lang-switch button").forEach(function (b) {
      b.classList.toggle("active", b.dataset.lang === lang);
    });
    store.set("ci-lang", lang);
  }

  document.addEventListener("click", function (e) {
    var t = e.target;
    if (t.closest(".lang-switch button")) { setLang(t.closest("button").dataset.lang); return; }
    var tab = t.closest(".code-bar .tab");
    if (tab) {
      // 记住点击前代码块在屏幕上的位置，切换后保持不跳动
      var group = tab.closest(".code-group");
      var before = group.getBoundingClientRect().top;
      setLang(tab.dataset.lang);
      var after = group.getBoundingClientRect().top;
      window.scrollBy(0, after - before);
      return;
    }
    var copy = t.closest(".code-bar .copy");
    if (copy) {
      var g = copy.closest(".code-group");
      var pre = g.querySelector("pre.code:not([hidden])");
      var text = pre ? pre.innerText : "";
      var done = function () {
        copy.textContent = "已复制";
        copy.classList.add("copied");
        setTimeout(function () { copy.textContent = "复制"; copy.classList.remove("copied"); }, 1500);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text); done(); });
      } else { fallbackCopy(text); done(); }
      return;
    }
    var reveal = t.closest(".reveal");
    if (reveal) { reveal.closest(".code-group").classList.add("revealed"); return; }
    if (t.closest(".nav-toggle")) { document.body.classList.toggle("nav-open"); return; }
    if (t.closest(".scrim") || t.closest(".sidebar a")) { document.body.classList.remove("nav-open"); }
    var mb = t.closest(".master-btn");
    if (mb) { toggleDone(mb.dataset.id); }
  });

  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) { /* 忽略 */ }
    document.body.removeChild(ta);
  }

  /* ---------- 练习模式 ---------- */
  var practice = document.getElementById("practice");
  function applyPractice(on) {
    document.body.classList.toggle("practice", on);
    if (!on) document.querySelectorAll(".code-group.revealed").forEach(function (g) { g.classList.remove("revealed"); });
    if (practice) practice.checked = on;
    store.set("ci-practice", on ? "1" : "0");
  }
  if (practice) practice.addEventListener("change", function () { applyPractice(practice.checked); });

  /* ---------- 已掌握 ---------- */
  function getDone() {
    try { return JSON.parse(store.get("ci-done", "[]")) || []; } catch (e) { return []; }
  }
  function toggleDone(id) {
    var d = getDone();
    var i = d.indexOf(String(id));
    if (i >= 0) d.splice(i, 1); else d.push(String(id));
    store.set("ci-done", JSON.stringify(d));
    renderDone();
  }
  function renderDone() {
    var d = getDone();
    document.querySelectorAll(".sidebar a[data-id]").forEach(function (a) {
      a.classList.toggle("done", d.indexOf(a.dataset.id) >= 0);
    });
    document.querySelectorAll("table.plist tr[data-id]").forEach(function (tr) {
      tr.classList.toggle("done", d.indexOf(tr.dataset.id) >= 0);
    });
    document.querySelectorAll(".master-btn").forEach(function (b) {
      var on = d.indexOf(b.dataset.id) >= 0;
      b.classList.toggle("done", on);
      b.textContent = on ? "✓ 已掌握（点击取消）" : "标记为「已掌握」";
    });
    var prog = document.querySelector(".progress");
    if (prog) {
      var total = document.querySelectorAll("table.plist tr[data-id]").length || 20;
      prog.querySelector(".count").textContent = d.length + " / " + total;
      prog.querySelector(".bar i").style.width = Math.round((d.length / total) * 100) + "%";
    }
  }

  /* ---------- 初始化 ---------- */
  if (window.hljs) {
    document.querySelectorAll("pre.code code").forEach(function (el) { window.hljs.highlightElement(el); });
  }
  setLang(store.get("ci-lang", "python"));
  applyPractice(store.get("ci-practice", "0") === "1");
  renderDone();
  var sidebar = document.querySelector(".sidebar");
  var active = document.querySelector(".sidebar a.active");
  if (sidebar && active) sidebar.scrollTop = active.offsetTop - sidebar.clientHeight / 2;
})();
