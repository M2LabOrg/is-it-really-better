// Figures 1.7, 1.10, 1.14 and 1.18 and the result card of Chapter 1. All data come from figures/model.py
// (window.CH1: figdata.json and playground.json); the page only draws them.
(function(){
  "use strict";
  var D = window.CH1, PG = D.playground, $ = function(id){ return document.getElementById(id); };
  var calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var num = function(x, d){ var s = Math.abs(x).toFixed(d === undefined ? (x % 1 ? 1 : 0) : d); return (x < 0 && +s !== 0 ? "−" : "") + s; };
  var sgn = function(x, d){ return (x > 0 ? "+" : "") + num(x, d); };
  var on = function(id, f){ $(id).addEventListener("click", f); };
  // run step(i) for i = 0..n-1, quickly; a new call replaces the old one
  function runner(){ var t = null; return function(n, ms, step, done){ clearInterval(t); if (calm || !n) { for (var i = 0; i < n; i++) step(i, i === n - 1); if (done) done(); return; }
    var k = 0; t = setInterval(function(){ step(k, k === n - 1); if (++k >= n) { clearInterval(t); if (done) done(); } }, ms); }; }

  // ---------------------------------------------------------------- Figure 1.7: one question, asked again and again
  (function(){
    var n = 0, right = 0, go = runner(), rows = [].slice.call(document.querySelectorAll("#ask .tokrow")), dots = $("ask-dots"), MAX = D.picks.length;
    function mark(j){ rows.forEach(function(r, i){ r.classList.toggle("on", i === j); }); }
    function say(j){ var t = D.tokens[j]; $("ask-a").innerHTML = '15% of £240 is £<b class="tk">' + t[0] + '</b>, so you pay £' + t[2] + '. <span class="' + (t[3] ? "yes" : "no") + '">' + (t[3] ? "Right" : "Wrong: it should be £204") + "</span>"; }
    function one(show){ if (n >= MAX) return; var j = D.picks[n++], ok = D.tokens[j][3]; if (ok) right++;
      var d = document.createElement("i"); d.className = ok ? "ok" : ""; dots.appendChild(d); if (show) { mark(j); say(j); }
      $("ask-c").textContent = right + " of " + n + " told the right price (" + Math.round(100 * right / n) + "%)"; }
    var busy = false;
    on("ask-go", function(){ if (busy || n >= MAX) return; if (calm) return one(true); busy = true; $("ask-a").textContent = "15% of £240 is £ …";
      go(7, 70, function(i){ mark((i * 3 + n) % 4); }, function(){ busy = false; one(true); }); });
    on("ask-ten", function(){ if (busy) return; busy = true; go(Math.min(10 - n % 10, MAX - n), 60, function(){ one(true); }, function(){ busy = false; }); });
    on("ask-rs", function(){ go(0); busy = false; n = right = 0; dots.textContent = ""; mark(-1); $("ask-a").textContent = "15% of £240 is £ …"; $("ask-c").textContent = "No customer yet. Press play."; });
  })();

  // ---------------------------------------------------------------- Figure 1.10: Maya's comparison, repeated
  function grid(id){ var g = $(id); for (var i = 0; i < 40; i++) g.appendChild(document.createElement("i")); return g.children; }
  (function(){
    var A = grid("rr-a"), B = grid("rr-b"), n = 0, go = runner(), svg = $("rr-s"), W = 360, H = 158, y0 = 122, X = function(v){ return 18 + (v + 32.5) * (W - 36) / 65; };
    var ax = '<line class="ax" x1="10" x2="350" y1="' + y0 + '" y2="' + y0 + '"/><line class="zero" x1="' + X(0) + '" x2="' + X(0) + '" y1="14" y2="' + y0 + '"/>';
    [-30, -20, -10, 0, 10, 20, 30].forEach(function(v){ ax += '<text x="' + X(v) + '" y="' + (y0 + 15) + '" text-anchor="middle">' + sgn(v) + "</text>"; });
    ax += '<text x="' + X(0) + '" y="' + (H - 4) + '" text-anchor="middle">gain, in points</text><text x="12" y="11">looked worse</text><text x="348" y="11" text-anchor="end">looked better</text>';
    function draw(){
      var c = {}, s = ax, sum = 0, mx = 1, k; for (k = 0; k < n; k++) { var g = D.gains[k]; sum += g; c[g] = (c[g] || 0) + 1; mx = Math.max(mx, c[g]); }
      var st = Math.min(9.2, (y0 - 20) / mx), r = Math.max(2.3, Math.min(4.3, st * 0.62)); c = {};
      for (k = 0; k < n; k++) { var v = D.gains[k]; c[v] = (c[v] || 0) + 1; s += '<circle class="' + (k === n - 1 ? "last" : "d") + '" cx="' + X(v).toFixed(1) + '" cy="' + (y0 - 1 - r - (c[v] - 1) * st).toFixed(1) + '" r="' + r.toFixed(1) + '"/>'; }
      svg.innerHTML = s;
      if (!n) { $("rr-av").textContent = $("rr-bv").textContent = "0 of 40"; $("rr-g").textContent = $("rr-m").textContent = "…"; $("rr-n").textContent = "0"; $("rr-st").textContent = "Press play for Maya’s first evening."; [A, B].forEach(function(q){ for (var i = 0; i < 40; i++) q[i].className = ""; }); return; }
      var p = D.runs[n - 1], ra = 0, rb = 0; for (var i = 0; i < 40; i++) { A[i].className = p[0][i] === "1" ? "b" : ""; B[i].className = p[1][i] === "1" ? "o" : ""; ra += +p[0][i]; rb += +p[1][i]; }
      $("rr-av").textContent = ra + " of 40"; $("rr-bv").textContent = rb + " of 40"; $("rr-g").textContent = sgn(D.gains[n - 1]) + " points"; $("rr-m").textContent = n > 1 ? sgn(sum / n, 1) + " points" : "…"; $("rr-n").textContent = n;
      $("rr-st").textContent = n === 1 ? "Maya’s first evening." : n === 2 ? "The next morning." : n >= 200 ? "All 200 comparisons." : "Comparison " + n + "…";
    }
    on("rr-go", function(){ go(0); if (n < 200) { n++; draw(); } });
    on("rr-ten", function(){ go(Math.min(10, 200 - n), 110, function(){ n = Math.min(200, n + 1); draw(); }); });
    on("rr-all", function(){ go(0); n = 200; draw(); }); on("rr-rs", function(){ go(0); n = 0; draw(); });
    draw();
  })();

  // ---------------------------------------------------------------- Figure 1.14: the shuffle test
  (function(){
    var A = grid("sh-a"), B = grid("sh-b"), n = 0, go = runner(), svg = $("sh-s"), T = D.tops, W = 360, y0 = 128, bw = 21, X = function(g){ return 180 + g / 5 * bw; };
    function pile(el, k, cls){ var ix = []; for (var i = 0; i < 40; i++) ix.push(i); if (n) for (i = 39; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = ix[i]; ix[i] = ix[j]; ix[j] = t; } for (i = 0; i < 40; i++) el[ix[i]].className = i < k ? cls : ""; }
    function draw(){
      var h = {}, hit = 0, mx = 1, s = ""; for (var i = 0; i < n; i++) { var g = 2.5 * (2 * T[i] - 48); h[g] = (h[g] || 0) + 1; mx = Math.max(mx, h[g]); if (Math.abs(g) >= 15) hit++; }
      var top = Math.max(mx, 6);
      Object.keys(h).forEach(function(g){ var H = 100 * h[g] / top; s += '<rect class="' + (Math.abs(g) >= 15 ? "o" : "g") + '" x="' + (X(+g) - bw / 2 + 1) + '" y="' + (y0 - H) + '" width="' + (bw - 2) + '" height="' + H + '"/>'; });
      s += '<line class="ax" x1="8" x2="352" y1="' + y0 + '" y2="' + y0 + '"/>'; [-30, -15, 0, 15, 30].forEach(function(v){ s += '<text x="' + X(v) + '" y="' + (y0 + 15) + '" text-anchor="middle">' + sgn(v) + "</text>"; });
      [-15, 15].forEach(function(v){ s += '<line class="zero" x1="' + (X(v) - (v > 0 ? 1 : -1) * bw / 2) + '" x2="' + (X(v) - (v > 0 ? 1 : -1) * bw / 2) + '" y1="16" y2="' + y0 + '"/>'; });
      s += '<text x="180" y="156" text-anchor="middle">gap between the two piles, in points</text><text x="352" y="11" text-anchor="end">as large as Maya’s</text><text x="8" y="11">as large as Maya’s</text>';
      svg.innerHTML = s;
      var a = n ? 48 - T[n - 1] : 21, b = n ? T[n - 1] : 27; pile(A, a, n ? "g" : "b"); pile(B, b, n ? "g" : "o");
      $("sh-al").textContent = n ? "New pile 1" : "Without the four words"; $("sh-bl").textContent = n ? "New pile 2" : "With the four words"; $("sh-av").textContent = a + " right"; $("sh-bv").textContent = b + " right";
      $("sh-n").textContent = n.toLocaleString("en-GB"); $("sh-g").textContent = sgn(2.5 * (b - a)) + " points"; $("sh-h").textContent = hit; $("sh-p").textContent = n ? (hit / n).toFixed(2) : "…";
      $("sh-st").textContent = n ? (n >= T.length ? "All 2,000 shuffles." : "Shuffle " + n.toLocaleString("en-GB") + "…") : "Maya’s real piles. Press play to shuffle.";
    }
    on("sh-go", function(){ go(0); if (n < T.length) { n++; draw(); } });
    on("sh-hun", function(){ var to = Math.min(T.length, n + 100 - n % 100); go(25, 45, function(i, last){ n = last ? to : Math.min(to, n + 4); draw(); }); });
    on("sh-all", function(){ var from = n; go(20, 45, function(i, last){ n = last ? T.length : Math.round(from + (T.length - from) * (i + 1) / 20); draw(); }); });
    on("sh-rs", function(){ go(0); n = 0; draw(); });
    draw();
  })();

  // ---------------------------------------------------------------- Figure 1.18: plan a fair test
  (function(){
    var root = $("plan"), svg = $("pl-s"), go = runner(), W = 360, y0 = 138, w = 24, X = function(v){ return 12 + (v + 30) / 5 * w; }, shown = null, WORD = {"0.0": "does nothing", "0.3": "helps a little", "0.6": "helps", "1.0": "helps a lot"};
    var pick = function(k){ return root.querySelector('input[name="pl-' + k + '"]:checked').value; }, key = function(){ return pick("e") + "|" + pick("n") + "|" + pick("k"); };
    function plot(f){
      var s = '<line class="ax" x1="8" x2="352" y1="' + y0 + '" y2="' + y0 + '"/>', d = shown && PG[shown];
      if (d) { var mx = Math.max.apply(null, d.hist); d.hist.forEach(function(c, i){ var H = 108 * c / mx * f, v = -30 + 5 * i; if (c) s += '<rect class="' + (v >= 10 ? "o" : "g") + '" x="' + (X(v) + 1) + '" y="' + (y0 - H).toFixed(1) + '" width="' + (w - 2) + '" height="' + H.toFixed(1) + '"/>'; if (c && f === 1) s += '<text class="ct" x="' + (X(v) + w / 2) + '" y="' + (y0 - H - 3).toFixed(1) + '" text-anchor="middle">' + c + "</text>"; });
        s += '<line class="truth" x1="' + X(d["true"]) + '" x2="' + X(d["true"]) + '" y1="16" y2="' + y0 + '"/><text x="' + X(d["true"]) + '" y="11" text-anchor="middle">true gain ' + sgn(d["true"], d["true"] ? 1 : 0) + "</text>"; }
      else s += '<text x="180" y="80" text-anchor="middle">Press play to see 400 shop owners run this test.</text>';
      [-30, -20, -10, 0, 10, 20, 30, 40].forEach(function(v){ s += '<text x="' + X(v) + '" y="' + (y0 + 15) + '" text-anchor="middle">' + sgn(v) + "</text>"; });
      svg.innerHTML = s + '<text x="180" y="167" text-anchor="middle">gain each shop owner sees, in points</text>';
    }
    function tiles(){ var d = shown && PG[shown], n = +pick("n") * +pick("k"); $("pl-q").textContent = n.toLocaleString("en-GB");
      $("pl-big").textContent = d ? Math.round(400 * d.big) + " of 400" : "…"; $("pl-ok").textContent = d ? Math.round(400 * d.flag) + " of 400" : "…"; }
    function changed(){ go(0); shown = null; plot(1); tiles(); var k = key(); root.querySelectorAll("button.chip").forEach(function(b){ var y = b.dataset.p === k; b.classList.toggle("on", y); b.setAttribute("aria-pressed", y); });
      $("pl-st").textContent = "An idea that " + WORD[pick("e")] + ", tested on " + pick("n") + " questions, " + (pick("k") === "1" ? "one run" : pick("k") + " runs") + " of each version."; }
    root.querySelectorAll("input").forEach(function(i){ i.addEventListener("change", changed); });
    root.querySelectorAll("button.chip").forEach(function(b){ b.addEventListener("click", function(){ var p = b.dataset.p.split("|"); ["e", "n", "k"].forEach(function(x, j){ root.querySelector('input[name="pl-' + x + '"][value="' + p[j] + '"]').checked = true; }); changed(); }); });
    on("pl-go", function(){ shown = key(); go(14, 35, function(i, last){ plot(last ? 1 : (i + 1) / 14); }, tiles); });
    changed();
  })();

  // ---------------------------------------------------------------- the result card, saved as a picture
  on("card-save", async function(){
    var b = this, say = function(t){ $("card-st").textContent = t; }, c = document.createElement("canvas"); c.width = 1200; c.height = 675; var g = c.getContext("2d");
    var T = function(t, x, y, f, col){ g.font = f; g.fillStyle = col; g.fillText(t, x, y); }, S = "system-ui,-apple-system,'Segoe UI',sans-serif", R = "Georgia,serif";
    g.fillStyle = "#ffffff"; g.fillRect(0, 0, 1200, 675); g.strokeStyle = "#222"; g.lineWidth = 6; g.strokeRect(20, 20, 1160, 635);
    T("Does “take a deep breath” make AI smarter?", 70, 115, "700 46px " + R, "#222");
    T("+15", 70, 255, "700 96px " + S, "#c4561c"); T("points, one evening", 75, 300, "28px " + S, "#5b5b57");
    T("−5", 430, 255, "700 96px " + S, "#c4561c"); T("points, the next morning", 435, 300, "28px " + S, "#5b5b57");
    T("+14.75", 790, 255, "700 96px " + S, "#2f7d45"); T("points, “step by step”", 795, 300, "28px " + S, "#5b5b57");
    T("On 40 questions, chance alone makes a gap of 15 points about one time in four.", 70, 400, "30px " + R, "#222");
    T("“Step by step” was tested ten times over, and its error bar (8 to 21) stays clear of zero.", 70, 446, "30px " + R, "#222");
    T("Ask for the error bar before you believe the gain.", 70, 520, "700 32px " + R, "#222");
    T("Simulated assistant, not a real AI model · Is It Really Better?, Chapter 1 · m2lab.io/books", 70, 610, "24px " + S, "#5b5b57");
    var blob = await new Promise(function(r){ c.toBlob(r, "image/png"); }), name = "take-a-deep-breath.png";
    try { var dl = window.claude && typeof window.claude.use === "function" ? await window.claude.use("downloads") : null;
      if (dl) { await dl.save({filename: name, data: blob}); say("Saved."); return; }
      var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 1500); say("Downloaded."); }
    catch(e) { if (!e || e.code !== "declined") say("Could not save here."); }
  });
})();
