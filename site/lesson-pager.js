/* Una clase por vez en Religion: marca la clase visible (aria-current) y lleva el foco a su titulo.
   Sin JavaScript el recorrido funciona igual con CSS :target y los botones de cada clase. */
(function () {
  var pager = document.querySelector("[data-lesson-pager]");
  if (!pager) return;
  var lessons = pager.querySelectorAll(".lesson");
  var links = pager.querySelectorAll(".class-steps a");
  function current() {
    var id = decodeURIComponent(location.hash.slice(1));
    var target = id && document.getElementById(id);
    for (var i = 0; i < lessons.length; i++) if (lessons[i] === target || (target && lessons[i].contains(target))) return i;
    return 0;
  }
  function mark(moveFocus) {
    var n = current();
    for (var i = 0; i < links.length; i++) {
      if (i === n) links[i].setAttribute("aria-current", "page");
      else links[i].removeAttribute("aria-current");
    }
    if (moveFocus && lessons[n]) {
      var h = lessons[n].querySelector("h2");
      if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
      var top = pager.querySelector(".class-index") || lessons[n]; top.scrollIntoView();
    }
  }
  window.addEventListener("hashchange", function () {
    var id = decodeURIComponent(location.hash.slice(1)), t = id && document.getElementById(id), inner = t && !t.classList.contains("lesson");
    mark(!inner);
    if (inner && t.scrollIntoView) t.scrollIntoView();
  });
  function openFold() { var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1))); var d = t && t.closest && t.closest("details"); if (d) d.open = true; }
  window.addEventListener("hashchange", openFold); openFold();
  var folds = document.querySelectorAll("details.lesson-fold, details.source-fold"), reopen = [];
  window.addEventListener("beforeprint", function () { reopen = []; for (var i = 0; i < folds.length; i++) if (!folds[i].open) { folds[i].open = true; reopen.push(folds[i]); } });
  window.addEventListener("afterprint", function () { for (var i = 0; i < reopen.length; i++) reopen[i].open = false; reopen = []; });
  mark(false);
})();
