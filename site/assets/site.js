/* LearnerSim site: the theme toggle, shared by the hand-written pages. The page follows the system's light or dark
   setting until a reader picks one; the choice is remembered in this browser only, and the page works without it. */
(function () {
  var root = document.documentElement;
  var KEY = "learnersim-theme";
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) { /* storage blocked: the choice lasts this page only */ } }
  var t = stored();
  if (t === "light" || t === "dark") root.setAttribute("data-theme", t);
  root.classList.add("js");
  function current() {
    var a = root.getAttribute("data-theme");
    if (a) return a;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  document.addEventListener("DOMContentLoaded", function () {
    var b = document.getElementById("theme-btn");
    if (!b) return;
    function label() {
      b.setAttribute("aria-pressed", current() === "dark" ? "true" : "false");
    }
    b.hidden = false;
    label();
    b.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      save(next);
      label();
    });
  });
})();
