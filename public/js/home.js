// Home page: scrolling file-type strip + auto-changing example card.
(function () {
  // File-type strip (repeated so the loop is seamless)
  var formats = ["Screenshots", "JPEG", "PNG", "PDF", "DOCX", "Pasted text", "Links"];
  var row = formats.map(function (t) { return "<span>" + t.toUpperCase() + "</span><span>✦</span>"; }).join("");
  document.getElementById("track").innerHTML = row + row + row + row;

  var examples = [
    { title: "City metro to extend evening service hours from next month", file: "metro-notice.pdf", verdict: "REAL", cls: "", score: 94 },
    { title: "Government to give every student a free laptop from Monday", file: "whatsapp-forward.png", verdict: "FAKE", cls: "fake", score: 8 },
    { title: "Common painkiller linked to instant memory loss, viral post says", file: "health-post.jpg", verdict: "MISLEADING", cls: "mislead", score: 41 },
  ];

  var demo = document.getElementById("demo");
  var body = document.getElementById("demoBody");
  var bar = document.getElementById("scanbar");
  var title = document.getElementById("demoTitle");
  var file = document.getElementById("demoFile");
  var stamp = document.getElementById("demoStamp");
  var score = document.getElementById("demoScore");
  var lines = document.querySelectorAll(".lines span");
  var SCAN_MS = 1200;   // how long the scan bar takes
  var SHOW_MS = 1300;   // how long the verdict stays up
  var i = 0;
  var checking = document.querySelector(".demo-status .checking");
  var steps = ["Step 1 of 3: Reading the file…", "Step 2 of 3: Checking every claim…", "Step 3 of 3: Writing the verdict…"];

  function randomiseLines() {
    lines.forEach(function (s, idx) {
      s.style.width = (idx % 2 === 0 ? 100 : 55 + Math.floor(Math.random() * 40)) + "%";
    });
  }

  function cycle() {
    var ex = examples[i % examples.length];
    i++;
    demo.classList.remove("done");
    checking.textContent = steps[0];
    setTimeout(function () { checking.textContent = steps[1]; }, SCAN_MS / 3);
    setTimeout(function () { checking.textContent = steps[2]; }, (SCAN_MS * 2) / 3);
    title.textContent = ex.title;
    file.textContent = ex.file;
    stamp.textContent = ex.verdict;
    stamp.className = "stamp " + ex.cls;
    score.textContent = "Credibility " + ex.score + " / 100";
    randomiseLines();

    bar.style.transition = "none";
    bar.style.top = "0px";
    void bar.offsetWidth;
    bar.style.transition = "top " + SCAN_MS + "ms linear";
    bar.style.top = (body.clientHeight - 40) + "px";

    setTimeout(function () {
      demo.classList.add("done");
      setTimeout(cycle, SHOW_MS);
    }, SCAN_MS + 100);
  }
  cycle();
})();