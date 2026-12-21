// Shared by every page: mobile menu + log in / log out links.
(function () {
  const menuBtn = document.getElementById("menuBtn");
  const navRight = document.getElementById("navRight");
  if (menuBtn && navRight) {
    menuBtn.addEventListener("click", function () {
      const open = navRight.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open);
    });
  }

  // Cached lookup of the current user (null when logged out).
  let userPromise = null;
  window.getUser = function () {
    if (!userPromise) {
      userPromise = fetch("/api/me")
        .then(function (r) { return r.json(); })
        .then(function (d) { return d.user || null; })
        .catch(function () { return null; });
    }
    return userPromise;
  };

  window.getUser().then(function (user) {
    if (!user) return;
    document.querySelectorAll(".auth-link").forEach(function (a) {
      a.textContent = "Log out";
      a.setAttribute("href", "#");
      a.addEventListener("click", function (e) {
        e.preventDefault();
        fetch("/api/logout", { method: "POST" })
          .catch(function () {})
          .then(function () { window.location.href = "index.html"; });
      });
    });
  });
})();
