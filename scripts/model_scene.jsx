// Put .glb models in a lit 3D scene. Tested in After Effects 2026 (Advanced 3D renderer).
// Set MODELS (folder of .glb), ENV (image from studio_lights.py) and OUT.
var MODELS = "/tmp/models", ENV = "/tmp/studio.png", OUT = "/tmp/model_scene.txt";
(function () {
  var log = [];
  app.beginSuppressDialogs();
  try {
    var files = new Folder(MODELS).getFiles("*.glb"), n = files.length, cols = Math.ceil(Math.sqrt(n * 16 / 9));
    var c = app.project.items.addComp("model_scene", 1920, 1080, 1, 5, 30);
    c.renderer = "ADBE Calder"; // Advanced 3D
    var cw = 1920 / cols, ch = 1080 / Math.ceil(n / cols);
    for (var i = 0; i < n; i++) {
      var g = c.layers.add(app.project.importFile(new ImportOptions(files[i]))).property("ADBE Transform Group");
      // Only SET transform values on a model layer. Reading .value can fail with "divide by zero".
      g.property("ADBE Anchor Point").setValue([0, 0, 0]);
      g.property("ADBE Position").setValue([cw * (i % cols + 0.5), ch * (Math.floor(i / cols) + 0.5), 0]);
      g.property("ADBE Scale").setValue([14, 14, 14]);
      g.property("ADBE Rotate X").setValue(12); g.property("ADBE Rotate Y").setValue(-24);
    }
    var env = c.layers.add(app.project.importFile(new ImportOptions(new File(ENV))));
    var L = c.layers.addLight("environment", [960, 540]);
    L.lightType = LightType.ENVIRONMENT; L.lightSource = env; env.enabled = false;
    L.property("ADBE Light Options Group").property("ADBE Light Intensity").setValue(150);
    var k = c.layers.addLight("key", [960, 540]); k.lightType = LightType.POINT;
    k.property("ADBE Transform Group").property("ADBE Position").setValue([500, -300, -1200]);
    k.property("ADBE Light Options Group").property("ADBE Light Intensity").setValue(90);
    c.openInViewer(); log.push("ok models " + n);
  } catch (x) { log.push("ERR " + x + " line " + x.line); }
  app.endSuppressDialogs(false);
  var f = new File(OUT); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
})();
