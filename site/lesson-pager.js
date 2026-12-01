/* Una clase por vez en Religion: marca la clase visible (aria-current) y lleva el foco a su titulo.
   Sin JavaScript el recorrido funciona igual con CSS :target y los botones de cada clase. */
(function () {
  var pager = document.querySelector("[data-lesson-pager]");
  if (!pager) return;
  var lessons = pager.querySelectorAll(".lesson");
  var links = pager.querySelectorAll(".class-steps a");
  function current() {
    var id = decodeURIComponent(location.hash.slice(1));
    for (var i = 0; i < lessons.length; i++) if (lessons[i].id === id) return i;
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
  window.addEventListener("hashchange", function () { mark(true); });
  mark(false);
})();
