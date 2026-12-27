// Turn an SVG into an Illustrator file with one named layer per top-level group.
// After Effects then imports it as Composition - Retain Layer Sizes, one layer per part.
// Set SRC to a folder of .svg files, then File > Scripts > Other Script.
#target illustrator
var SRC = "~/Desktop/scenes";
(function () {
  var dir = new Folder(SRC), files = dir.getFiles("*.svg"), log = [];
  var old = app.userInteractionLevel;
  app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
  function direct(c) { var a = []; for (var i = 0; i < c.pageItems.length; i++) if (c.pageItems[i].parent == c) a.push(c.pageItems[i]); return a; }
  for (var q = 0; q < files.length; q++) {
    try {
      var d = app.open(files[q]), root = d.layers[0], i;
      if (root.layers.length) { for (i = root.layers.length - 1; i >= 0; i--) root.layers[i].move(d, ElementPlacement.PLACEATBEGINNING); }
      else {
        var t = direct(root);
        while (t.length == 1 && t[0].typename == "GroupItem") t = direct(t[0]);
        for (i = t.length - 1; i >= 0; i--) { var n = d.layers.add(); n.name = t[i].name || ("layer_" + (i + 1)); t[i].move(n, ElementPlacement.PLACEATBEGINNING); }
      }
      for (i = d.layers.length - 1; i >= 0; i--) if (!d.layers[i].pageItems.length && !d.layers[i].layers.length && d.layers.length > 1) d.layers[i].remove();
      var o = new IllustratorSaveOptions(); o.pdfCompatible = true; o.compressed = true;
      var count = d.layers.length;
      d.saveAs(new File(files[q].fsName.replace(/\.svg$/i, ".ai")), o); d.close(SaveOptions.DONOTSAVECHANGES);
      log.push(decodeURI(files[q].name) + ": " + count + " layers");
    } catch (e) { log.push(decodeURI(files[q].name) + ": failed, " + e); }
  }
  app.userInteractionLevel = old;
  var f = new File(SRC + "/layers.txt"); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
})();
