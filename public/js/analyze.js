// Analyze page: upload / paste / link -> /api/analyze -> show verdict
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var mode = "file";
  var file = null;
  var busy = false;
  var MAX_BYTES = 10 * 1024 * 1024;
  var hints = { file: "Add a file to begin.", text: "Paste some text to begin.", link: "Add a link to begin." };

  // ---- Tabs ----
  document.querySelectorAll(".tab").forEach(function (tab) {
    tab.addEventListener("click", function () {
      mode = tab.dataset.tab;
      document.querySelectorAll(".tab").forEach(function (t) { t.setAttribute("aria-selected", t === tab); });
      ["file", "text", "link"].forEach(function (m) { $("panel-" + m).classList.toggle("hidden", m !== mode); });
      $("err").textContent = "";
      refresh();
    });
  });

  // ---- File picking ----
  function setFile(f) {
    if (!f) return;
    var ok = /\.(jpe?g|png|pdf|docx)$/i.test(f.name);
    if (!ok) { $("err").textContent = "That file type isn't supported. Use JPEG, PNG, PDF or DOCX."; return; }
    if (f.size > MAX_BYTES) { $("err").textContent = "That file is over 10 MB."; return; }
    $("err").textContent = "";
    file = f;
    $("chipName").textContent = f.name;
    $("chip").classList.add("show");
    refresh();
  }
  $("fileInput").addEventListener("change", function (e) { setFile(e.target.files[0]); });
  $("chipRemove").addEventListener("click", function () {
    file = null; $("fileInput").value = ""; $("chip").classList.remove("show"); refresh();
  });
  var drop = $("drop");
  ["dragenter", "dragover"].forEach(function (ev) {
    drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add("over"); });
  });
  ["dragleave", "drop"].forEach(function (ev) {
    drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove("over"); });
  });
  drop.addEventListener("drop", function (e) { setFile(e.dataTransfer.files[0]); });

  // ---- Enable the button only when there is input ----
  function hasInput() {
    if (mode === "file") return !!file;
    if (mode === "text") return $("textInput").value.trim().length >= 20;
    return /^https?:\/\/.+\..+/.test($("linkInput").value.trim());
  }
  function refresh() {
    $("checkBtn").disabled = busy || !hasInput();
    $("hint").textContent = hasInput() ? "Ready when you are." : hints[mode];
  }
  $("textInput").addEventListener("input", refresh);
  $("linkInput").addEventListener("input", refresh);

  // ---- Call the server ----
  async function analyze() {
    var form = new FormData();
    form.append("mode", mode);
    if (mode === "file") form.append("file", file);
    if (mode === "text") form.append("text", $("textInput").value);
    if (mode === "link") form.append("url", $("linkInput").value.trim());
    var res = await fetch("/api/analyze", { method: "POST", body: form });
    var data = await res.json().catch(function () { return {}; });
    if (!res.ok) throw new Error(data.error || "Something went wrong. Please try again.");
    return data;
  }

  $("checkBtn").addEventListener("click", async function () {
    busy = true;
    $("err").textContent = "";
    $("result").classList.add("hidden");
    $("working").classList.add("show");
    refresh();
    try {
      var r = await analyze();
      showResult(r);
      loadHistory();
    } catch (err) {
      $("err").textContent = err.message;
    } finally {
      busy = false;
      $("working").classList.remove("show");
      refresh();
    }
  });

  function showResult(r) {
    var stamp = $("resStamp");
    stamp.textContent = r.verdict.toUpperCase();
    stamp.className = "stamp " + (r.verdict === "fake" ? "fake" : r.verdict === "misleading" ? "mislead" : "");
    $("resScore").textContent = r.score;
    $("resMeter").style.width = "0";
    $("resSource").textContent = r.source || "";
    $("resNote").textContent = (r.engine === "ai" ? "AI check. " : "Basic check. ") + (r.note || "");
    var list = $("resReasons");
    list.innerHTML = "";
    r.reasons.forEach(function (t) {
      var li = document.createElement("li");
      li.textContent = t;
      list.appendChild(li);
    });
    $("result").classList.remove("hidden");
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { $("resMeter").style.width = r.score + "%"; });
    });
    $("result").scrollIntoView({ behavior: "smooth", block: "start" });
  }

  $("againBtn").addEventListener("click", function () {
    $("result").classList.add("hidden");
    $("err").textContent = "";
    file = null; $("fileInput").value = ""; $("chip").classList.remove("show");
    $("textInput").value = ""; $("linkInput").value = "";
    refresh();
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  // ---- History (only for logged-in users) ----
  async function loadHistory() {
    var user = await window.getUser();
    if (!user) { $("loginNudge").classList.remove("hidden"); return; }
    try {
      var res = await fetch("/api/history");
      if (!res.ok) return;
      var data = await res.json();
      var list = $("historyList");
      list.innerHTML = "";
      data.items.forEach(function (h) {
        var li = document.createElement("li");
        var v = document.createElement("span");
        v.className = "pill-v " + (h.verdict === "fake" ? "fake" : h.verdict === "misleading" ? "mislead" : "");
        v.textContent = h.verdict.toUpperCase();
        var s = document.createElement("span");
        s.textContent = h.source;
        var d = document.createElement("span");
        d.className = "note";
        d.textContent = h.score + "/100 · " + new Date(h.at).toLocaleDateString();
        li.append(v, s, d);
        list.appendChild(li);
      });
      $("history").classList.toggle("hidden", data.items.length === 0);
    } catch (e) { /* history is optional */ }
  }
  loadHistory();
  refresh();
})();
