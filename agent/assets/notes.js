/* AI Agent 学习笔记 —— 页面交互：代码高亮、复制、手机目录、当前小节高亮 */
(function () {
  "use strict";

  document.addEventListener("click", function (e) {
    var t = e.target;
    var copy = t.closest(".code-bar .copy");
    if (copy) {
      var pre = copy.closest(".code-group").querySelector("pre.code");
      var text = pre ? pre.innerText : "";
      var done = function () {
        copy.textContent = "已复制";
        copy.classList.add("copied");
        setTimeout(function () { copy.textContent = "复制"; copy.classList.remove("copied"); }, 1500);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () {});
      }
      return;
    }
    if (t.closest(".nav-toggle")) { document.body.classList.toggle("nav-open"); return; }
    if (t.closest(".scrim") || t.closest(".sidebar a")) { document.body.classList.remove("nav-open"); }
  });

  if (window.hljs) {
    document.querySelectorAll("pre.code code").forEach(function (el) { window.hljs.highlightElement(el); });
  }

  /* 左侧目录：滚动时高亮当前小节 */
  var links = Array.prototype.slice.call(document.querySelectorAll(".sidebar .sub-toc a"));
  var heads = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
  function spy() {
    var top = (parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0) + 8;
    var cur = -1;
    heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top <= top) cur = i; });
    links.forEach(function (a, i) { a.classList.toggle("current", i === cur); });
  }
  if (links.length) {
    window.addEventListener("scroll", spy, { passive: true });
    spy();
  }

  var sidebar = document.querySelector(".sidebar");
  var active = document.querySelector(".sidebar a.active");
  if (sidebar && active) sidebar.scrollTop = active.offsetTop - 80;
})();
