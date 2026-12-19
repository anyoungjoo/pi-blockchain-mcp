// Screen text for other languages.
//   node tools/i18n.js export   writes i18n/en.json, the English source translators work from
//   node tools/i18n.js check    checks every server/i18n/<code>.json against it
// Text that takes values uses {0}, {1}; a translation must keep the same placeholders.
const fs = require("fs");
const path = require("path");
const ROOT = path.resolve(__dirname, "..");
const UI = path.join(ROOT, "server", "ui.html");
const SRC = path.join(ROOT, "i18n", "en.json");
const OUT = path.join(ROOT, "server", "i18n");

function englishTable() {
  const html = fs.readFileSync(UI, "utf8");
  const m = html.match(/const T = (\{[\s\S]*?\r?\n\});\r?\n/);
  if (!m) throw new Error("text table not found in server/ui.html");
  return Function("return " + m[1])().en;
}
function toTemplates(v) {
  if (typeof v === "function") return v(...Array.from({ length: v.length }, (_, i) => "{" + i + "}"));
  if (Array.isArray(v)) return v.map(toTemplates);
  if (v && typeof v === "object") { const o = {}; for (const k in v) o[k] = toTemplates(v[k]); return o; }
  return v;
}
const holes = s => (String(s).match(/\{\d\}/g) || []).sort().join(",");
function compare(en, tr, at, errs) {
  if (typeof en === "string") {
    if (typeof tr !== "string" || !tr.trim()) errs.push(at + ": missing");
    else if (holes(en) !== holes(tr)) errs.push(at + ": placeholders " + holes(en) + " vs " + holes(tr));
    else if (/[<>]/.test(tr) && !/[<>]/.test(en)) errs.push(at + ": contains < or >");
    return;
  }
  if (Array.isArray(en)) {
    if (!Array.isArray(tr) || tr.length !== en.length) { errs.push(at + ": list length"); return; }
    en.forEach((v, i) => compare(v, tr[i], at + "[" + i + "]", errs));
    return;
  }
  if (!tr || typeof tr !== "object") { errs.push(at + ": missing section"); return; }
  for (const k in en) compare(en[k], tr[k], at ? at + "." + k : k, errs);
  for (const k in tr) if (!(k in en)) errs.push((at ? at + "." + k : k) + ": extra key");
}

const cmd = process.argv[2];
if (cmd === "export") {
  fs.mkdirSync(path.dirname(SRC), { recursive: true });
  fs.writeFileSync(SRC, JSON.stringify(toTemplates(englishTable()), null, 2) + "\n");
  console.log("wrote " + path.relative(ROOT, SRC));
} else if (cmd === "check") {
  const en = toTemplates(englishTable());
  let bad = 0;
  const files = fs.existsSync(OUT) ? fs.readdirSync(OUT).filter(f => /^[a-z]{2,3}\.json$/.test(f)) : [];
  for (const f of files) {
    const errs = [];
    try { compare(en, JSON.parse(fs.readFileSync(path.join(OUT, f), "utf8")), "", errs); }
    catch (e) { errs.push("not valid JSON: " + e.message); }
    console.log((errs.length ? "FAIL " : "ok   ") + f + (errs.length ? "  " + errs.slice(0, 8).join(" | ") + (errs.length > 8 ? " | +" + (errs.length - 8) + " more" : "") : ""));
    if (errs.length) bad++;
  }
  console.log(files.length + " files, " + bad + " with problems");
  process.exit(bad ? 1 : 0);
} else {
  console.log("usage: node tools/i18n.js export|check");
}
