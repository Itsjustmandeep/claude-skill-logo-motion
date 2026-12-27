// Two-colour chasing letter reveal. Tested in After Effects 2026.
// Each letter is a centre-line path. For real logos, swap "art" for the letter's outline layer.
(function () {
  var OUT = "/tmp/letter_reveal.txt", log = [];
  try {
    var LETTERS = [["L", 560], ["O", 760], ["L", 1080], ["O", 1280]], Y = 540, WIDTH = 58;
    var STAGGER = 4 / 30, LEAD = 0.13, DUR = 0.8, START = 0.3;
    var c = app.project.items.addComp("letter_reveal", 1920, 1080, 1, 3, 30);
    c.motionBlur = true;
    function spine(ch, x) {
      var s = new Shape(), k = 0.5523, R = 130, cx = x + R;
      if (ch === "L") { s.vertices = [[x, Y - 150], [x, Y + 110], [x + 150, Y + 110]]; s.closed = false; }
      else {
        s.vertices = [[cx, Y - R], [cx + R, Y], [cx, Y + R], [cx - R, Y]];
        s.inTangents = [[-R * k, 0], [0, -R * k], [R * k, 0], [0, R * k]];
        s.outTangents = [[R * k, 0], [0, R * k], [-R * k, 0], [0, -R * k]]; s.closed = true;
      }
      return s;
    }
    function stroke(name, shape, w, col) {
      var l = c.layers.addShape(); l.name = name;
      l.property("ADBE Transform Group").property("ADBE Position").setValue([0, 0]);
      var v = l.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group").property("ADBE Vectors Group");
      v.addProperty("ADBE Vector Shape - Group").property("ADBE Vector Shape").setValue(shape);
      var st = v.addProperty("ADBE Vector Graphic - Stroke");
      st.property("ADBE Vector Stroke Width").setValue(w);
      st.property("ADBE Vector Stroke Color").setValue(col);
      return l;
    }
    function trim(l, at) {
      var v = l.property("ADBE Root Vectors Group").property(1).property("ADBE Vectors Group");
      var e = v.addProperty("ADBE Vector Filter - Trim").property("ADBE Vector Trim End");
      e.setValueAtTime(at, 0); e.setValueAtTime(at + DUR, 100);
      var a = [new KeyframeEase(0, 30)], b = [new KeyframeEase(0, 88)];
      e.setTemporalEaseAtKey(1, a, a); e.setTemporalEaseAtKey(2, b, b);
    }
    for (var i = 0; i < LETTERS.length; i++) {
      var sh = spine(LETTERS[i][0], LETTERS[i][1]), at = START + i * STAGGER;
      var art = stroke("letter_" + i, sh, WIDTH, [1, 1, 1, 1]);
      var acc = stroke("accent_" + i, sh, WIDTH, [0.2, 0.4, 1, 1]);
      var mat = stroke("matte_" + i, sh, WIDTH + 12, [1, 0, 0, 1]);
      trim(acc, at); trim(mat, at + LEAD);
      art.moveBefore(acc);
      art.setTrackMatte(mat, TrackMatteType.ALPHA);
      var o = acc.property("ADBE Transform Group").property("ADBE Opacity");
      o.setValueAtTime(1.6, 100); o.setValueAtTime(1.8, 0);
    }
    c.layers.addSolid([0.03, 0.04, 0.09], "bg", 1920, 1080, 1).moveToEnd();
    c.openInViewer(); log.push("ok layers " + c.numLayers);
  } catch (x) { log.push("ERR " + x + " line " + x.line); }
  var f = new File(OUT); f.open("w"); f.write(log.join("\n")); f.close();
})();
