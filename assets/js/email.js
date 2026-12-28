// Email links, on the homepage and in posts.
//
// Scrapers collect addresses by reading a page's code, so the address isn't
// in it. This script puts it together and adds it to the link only when
// someone points at, taps or tabs to the link. Without this script, a short
// note beside the homepage link says where to write, and links in posts go to
// the homepage.
//
// On the homepage, clicking the link also shows “Copy my address” below the
// sentence, for people whose device has no mail app to open.
(function () {
  var parts = ["hello", "freddiewrit", "es"];

  function address() {
    return parts[0] + "@" + parts[1] + "." + parts[2];
  }

  function offerCopy(main) {
    if (main.querySelector(".email-help")) return;

    var line = document.createElement("p");
    var button = document.createElement("button");
    line.className = "email-help";
    line.setAttribute("role", "status");
    button.type = "button";
    button.textContent = "Copy my address";
    button.addEventListener("click", function () {
      // If the browser won't copy, show the address so it can be copied by hand
      function showAddress() {
        button.textContent = address();
      }
      if (!navigator.clipboard) return showAddress();
      navigator.clipboard.writeText(address()).then(function () {
        button.textContent = "Copied";
      }, showAddress);
    });
    line.append("Mail app didn’t open? ", button);
    main.append(line);
    line.scrollIntoView({ block: "nearest" });
  }

  document.querySelectorAll("[data-email-link]").forEach(function (link) {
    function addAddress() {
      link.href = "mailto:" + address();
    }

    ["pointerenter", "touchstart", "focus", "click"].forEach(function (type) {
      link.addEventListener(type, addAddress, { once: true, passive: true });
    });

    var home = document.querySelector(".mark-home");
    if (home) {
      link.addEventListener("click", function () {
        offerCopy(home.parentElement);
      });
    }
  });
})();
