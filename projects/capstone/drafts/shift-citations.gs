// Google Docs Apps Script: add SHIFT to every citation number in the doc.
// Catches [7], [7, 8] and [7]–[9] in the text, and typed "7." lines
// under the REFERENCE heading. Auto-numbered list items renumber themselves.
const SHIFT = 3;

function shiftCitations() {
  const body = DocumentApp.getActiveDocument().getBody();
  const pattern = '\\[[0-9][0-9, –-]*\\]';

  // collect first, then edit back to front so offsets stay valid
  const hits = [];
  let r = body.findText(pattern);
  while (r) {
    hits.push({ t: r.getElement().asText(), s: r.getStartOffset(), e: r.getEndOffsetInclusive() });
    r = body.findText(pattern, r);
  }
  hits.reverse().forEach(h => {
    const old = h.t.getText().slice(h.s, h.e + 1);
    const neu = old.replace(/\d+/g, n => String(Number(n) + SHIFT));
    h.t.deleteText(h.s, h.e);
    h.t.insertText(h.s, neu);
  });

  // typed (not auto-numbered) reference lines like "7. G. Tzanetakis ..."
  let inRefs = false, lines = 0;
  body.getParagraphs().forEach(p => {
    const txt = p.getText();
    if (/^\s*REFERENCE/i.test(txt)) { inRefs = true; return; }
    if (!inRefs || p.getType() !== DocumentApp.ElementType.PARAGRAPH) return;
    const m = txt.match(/^(\s*)(\d+)\./);
    if (m) {
      const t = p.editAsText(), s = m[1].length;
      t.deleteText(s, s + m[2].length - 1);
      t.insertText(s, String(Number(m[2]) + SHIFT));
      lines++;
    }
  });

  DocumentApp.getUi().alert(hits.length + ' citations and ' + lines + ' typed reference lines shifted by ' + SHIFT + '.');
}
