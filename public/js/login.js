// Login / sign-up form
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var signup = false;

  // Already logged in? Go straight to the analyzer.
  window.getUser().then(function (u) { if (u) window.location.replace("analyze.html"); });

  function setMode(isSignup) {
    signup = isSignup;
    $("title").textContent = signup ? "Create account" : "Log in";
    $("modeTag").textContent = signup ? "Join TATHYA" : "Welcome back";
    $("sub").textContent = signup ? "Save your checks and come back to them later." : "Sign in to see your past checks.";
    $("submitBtn").textContent = signup ? "Create account" : "Log in";
    $("switchText").textContent = signup ? "Already have an account?" : "New to TATHYA?";
    $("switchBtn").textContent = signup ? "Log in" : "Create an account";
    $("nameField").classList.toggle("hidden", !signup);
    $("rememberRow").classList.toggle("hidden", signup);
    $("password").autocomplete = signup ? "new-password" : "current-password";
    $("msg").textContent = "";
  }
  $("switchBtn").addEventListener("click", function () { setMode(!signup); });

  $("form").addEventListener("submit", async function (e) {
    e.preventDefault();
    var name = $("name").value.trim();
    var email = $("email").value.trim();
    var password = $("password").value;
    var msg = $("msg");

    if (signup && !name) { msg.textContent = "Please enter your name."; return; }
    if (!/^\S+@\S+\.\S+$/.test(email)) { msg.textContent = "Please enter a valid email address."; return; }
    if (password.length < 8) { msg.textContent = "Password must be at least 8 characters."; return; }

    $("submitBtn").disabled = true;
    msg.textContent = "Please wait…";
    try {
      var res = await fetch(signup ? "/api/signup" : "/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: name, email: email, password: password, remember: $("remember").checked }),
      });
      var data = await res.json().catch(function () { return {}; });
      if (!res.ok) throw new Error(data.error || "Something went wrong. Please try again.");
      msg.textContent = "Success! Taking you to the analyzer…";
      window.location.href = "analyze.html";
    } catch (err) {
      msg.textContent = err.message;
      $("submitBtn").disabled = false;
    }
  });
})();
