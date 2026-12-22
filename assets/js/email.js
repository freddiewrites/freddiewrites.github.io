// Email links, on the homepage and in posts.
//
// Scrapers collect addresses by reading a page's code, so the address isn't
// in it. This script puts it together and adds it to the link only when
// someone points at, taps or tabs to the link. Without this script, a short
// note beside the homepage link says where to write, and links in posts go to
// the homepage.
(function () {
  var parts = ["hello", "freddiewrit", "es"];

  document.querySelectorAll("[data-email-link]").forEach(function (link) {
    function addAddress() {
      link.href = "mailto:" + parts[0] + "@" + parts[1] + "." + parts[2];
    }

    ["pointerenter", "touchstart", "focus", "click"].forEach(function (type) {
      link.addEventListener(type, addAddress, { once: true, passive: true });
    });
  });
})();
