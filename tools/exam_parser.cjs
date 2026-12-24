/* 模擬テストの正本 exams/<名前>/questions.md を読む。ブラウザ（quiz.html に埋め込む）と Node の両方で使う、ただ 1 つのパーサ。
   例外を投げず、読めない問題は外して errors に入れる。

   使い方:  node tools/exam_parser.cjs check exams/ccar-f/questions.md   書式の点検（誤りか注意があれば終了コード 1）
            node tools/exam_parser.cjs table exams/ccar-f/questions.md   「正解一覧」の表を、解説の見出しから作って表示
            node tools/exam_parser.cjs json  exams/ccar-f/questions.md   読んだ結果を JSON で表示                          */
function parseExam(src) {
  const lines = src.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n").split("\n");
  const errors = [], warnings = [];
  const err = (line, msg, q) => errors.push({line, q, msg});
  const warn = (line, msg, q) => warnings.push({line, q, msg});
  const sec = {front: {}, ask: {}, answer: {}};      // 部 → 「## 題」 → 本文の行
  const domains = {}, asked = new Map(), solved = new Map();
  let part = "front", title = "", meta = "", domain = null, buf = null, cut = false, seenAsk = 0, seenAnswer = 0;

  lines.forEach((l, i) => {
    const n = i + 1; let m;
    if (part !== "front" && /^\s*```/.test(l)) err(n, "コードの枠（```）は使えません。短いコードを `…` で書きます");
    else {
      if (/^# 問題編\s*$/.test(l)) { part = "ask"; buf = null; cut = false; seenAsk = n; return; }
      if (/^# 解答・解説編\s*$/.test(l)) { part = "answer"; buf = null; cut = false; seenAnswer = n; return; }
      if (part === "front" && (m = l.match(/^# (.+)$/))) { if (!title) title = m[1].trim(); buf = null; return; }
      if (/^---+\s*$/.test(l)) { buf = null; cut = part !== "front"; return; }
      if (/^#/.test(l)) cut = false;
      if ((m = l.match(/^## (.+)$/)) && !/^Q\d/.test(m[1])) {
        const name = m[1].trim(), d = name.match(/^分野(\d+)[：:]\s*(.+)$/);
        if (part !== "ask") { buf = sec[part][name] = []; return; }
        if (d) { domain = d[1]; domains[d[1]] = d[2]; buf = null; return; }
        err(n, `「## 分野1：名前」の形ではない見出しです: ${name}`);
      } else if (/^#{1,6}\s*[QＱ]\s*[0-9０-９]/.test(l) && part !== "front") {
        buf = [];
        if (part === "ask") {
          m = l.match(/^### Q(\d+)\s*[（(](.+?)[）)]\s*(★\S*)?\s*$/);
          if (!m) return err(n, `問題の見出しは「### Q1（場面）」の形で書きます: ${l}`);
          const id = +m[1];
          if (asked.has(id)) return err(n, "同じ番号の問題が 2 つあります。後のほうを外しました", id);
          asked.set(id, {id, line: n, domain, scene: m[2], tag: m[3] || "", body: buf});
        } else {
          m = l.match(/^### Q(\d+)\s*正解\s*([A-D])\s*[（(](\d+\.\d+)\s+(.+)[）)]\s*(★\S*)?\s*$/);
          if (!m) return err(n, `解説の見出しは「### Q1 正解 A（1.1 テーマ名）」の形で書きます: ${l}`);
          const id = +m[1];
          if (solved.has(id)) return err(n, "同じ番号の解説が 2 つあります。後のほうを外しました", id);
          solved.set(id, {id, line: n, answer: m[2], code: m[3], theme: m[4], tag: m[5] || "", body: buf});
        }
        return;
      } else if (part !== "front" && /^# /.test(l)) err(n, `「# 」の見出しは、「# 問題編」と「# 解答・解説編」だけに使います: ${l}`);
    }
    if (cut && l.trim()) { cut = false; err(n, `「---」の後の文は読まれません。「---」を消してください: ${l.trim().slice(0, 30)}`); }
    if (part === "front" && !meta && /^作成日：/.test(l)) { meta = l.trim(); return; }
    if (buf) buf.push(l);
  });

  const text = b => (b || []).join("\n").trim();
  if (!title) err(1, "題（「# 」の行）がありません");
  if (!seenAsk) err(1, "「# 問題編」の行がありません");
  if (!seenAnswer) err(1, "「# 解答・解説編」の行がありません");

  const table = new Map();
  if (seenAnswer && !sec.answer["正解一覧"]) err(seenAnswer, "「## 正解一覧」の表がないので、正解を照合できません");
  for (const row of sec.answer["正解一覧"] || [])
    for (const m of row.matchAll(/\|\s*(\d+)\s*\|\s*([A-D])\s*(?=\|)/g)) table.set(+m[1], m[2]);

  const questions = [];
  for (const q of asked.values()) {
    const s = solved.get(q.id), opts = [], stem = [], bad = msg => err(q.line, msg + "。この問題を外しました", q.id);
    for (const l of q.body) {
      const m = l.match(/^- ([A-Z])[.．]\s*(.*)$/);
      if (m) opts.push([m[1], m[2].trim()]); else if (l.trim() && opts.length) { stem.length = 0; opts.push(["?", l]); } else stem.push(l);
    }
    const keys = opts.map(o => o[0]).join("");
    if (keys.includes("?")) bad(`選択肢の間か後に、選択肢ではない行があります（選択肢は 1 行ずつ書きます）: ${opts.find(o => o[0] === "?")[1].trim().slice(0, 30)}`);
    else if (keys !== "ABCD") bad(`選択肢が「- A. 」〜「- D. 」の順にそろっていません（今は ${keys || "なし"}）`);
    else if (opts.some(o => !o[1])) bad(`選択肢 ${opts.find(o => !o[1])[0]} が空です`);
    else if (!text(stem)) bad("問題文がありません");
    else if (!q.domain) bad("「## 分野1：名前」の見出しの下にありません");
    else if (!s) bad("解説（「### Q" + q.id + " 正解 A（1.1 テーマ名）」）がありません");
    else if (!text(s.body)) bad("解説の本文がありません");
    else if (table.has(q.id) && table.get(q.id) !== s.answer) bad(`正解が、正解一覧（${table.get(q.id)}）と解説の見出し（${s.answer}）で違います`);
    else {
      const explain = text(s.body), named = new Set();
      for (const m of explain.matchAll(/^- ([A-D](?:・[A-D])*)：/gm)) m[1].split("・").forEach(k => named.add(k));
      const lack = [..."ABCD"].filter(k => k !== s.answer && !named.has(k));
      if (lack.length) warn(s.line, `誤答の解説（「- ${lack[0]}：」）がありません: ${lack.join("、")}`, q.id);
      if (named.has(s.answer)) warn(s.line, `正解の ${s.answer} が、誤答として解説されています`, q.id);
      if (s.code.split(".")[0] !== q.domain) warn(s.line, `テーマ番号 ${s.code} が、分野${q.domain}と合いません`, q.id);
      if (new Set(opts.map(o => o[1])).size < 4) warn(q.line, "同じ文の選択肢があります", q.id);
      if (/^[ \t]+([-*]|\d+\.) /m.test(explain)) warn(s.line, "字下げした箇条書きは、箇条書きとして表示されません", q.id);
      if (sec.answer["正解一覧"] && !table.has(q.id)) warn(s.line, "正解一覧の表にありません", q.id);
      questions.push({id: q.id, domain: +q.domain, scene: q.scene, tag: q.tag || s.tag, text: text(stem), options: opts.map(o => o[1]),
        answer: s.answer, code: s.code, theme: s.theme, explain});
    }
  }
  for (const s of solved.values()) if (!asked.has(s.id)) warn(s.line, "解説だけがあり、問題がありません", s.id);
  for (const id of table.keys()) if (!asked.has(id)) warn(1, "正解一覧にありますが、問題がありません", id);
  questions.sort((a, b) => a.id - b.id);

  const total = asked.size, t = title.match(/(\d+)\s*問/);
  if (t && +t[1] !== total) warn(1, `題は ${t[1]}問、実際は ${total}問です`);
  for (const l of sec.front["この問題集について"] || []) {
    const m = l.match(/^\|\s*(?:(\d+)[.\s][^|]*|合計\s*)\|[^|]*\|\s*(\d+)問\s*\|\s*(?:Q(\d+)〜Q(\d+))?/);
    if (!m) continue;
    const ids = [...asked.values()].filter(q => !m[1] || q.domain === m[1]).map(q => q.id), name = m[1] ? "分野" + m[1] : "合計";
    if (ids.length !== +m[2]) warn(1, `配分の表は${name}が ${m[2]}問、実際は ${ids.length}問です`);
    if (m[3] && (Math.min(...ids) !== +m[3] || Math.max(...ids) !== +m[4])) warn(1, `配分の表は${name}が Q${m[3]}〜Q${m[4]}、実際は Q${Math.min(...ids)}〜Q${Math.max(...ids)}です`);
  }
  if (!questions.length) err(1, "読める問題が 1 つもありません");
  return {title, meta, about: text(sec.front["この問題集について"]), review: text(sec.answer["復習の進め方"]), refs: text(sec.answer["参照"]),
    domains, questions, errors, warnings,
    heads: [...solved.values()].filter(s => asked.has(s.id)).sort((a, b) => a.id - b.id).map(s => ({id: s.id, answer: s.answer, code: s.code, theme: s.theme, tag: s.tag}))};
}

function answerTable(exam, cols = 2) {
  const cell = exam.heads.map(q => `${q.id} | ${q.answer} | ${q.code} ${q.theme}${q.tag ? "★" : ""}`), h = Math.ceil(cell.length / cols);
  const rows = Array.from({length: h}, (_, i) => "| " + Array.from({length: cols}, (_, c) => cell[i + c * h] || " | | ").join(" | ") + " |");
  return ["|" + " Q | 正解 | テーマ |".repeat(cols), "|" + "---|".repeat(cols * 3), ...rows].join("\n");
}

if (typeof module !== "undefined") {
  module.exports = {parseExam, answerTable};
  if (require.main === module) {
    const [cmd, ...files] = process.argv.slice(2);
    if (!["check", "table", "json"].includes(cmd) || !files.length) { console.error("使い方: node tools/exam_parser.cjs check|table|json <questions.md>"); process.exit(2); }
    let ng = 0;
    for (const f of files) {
      const exam = parseExam(require("fs").readFileSync(f, "utf-8"));
      if (cmd === "json") { process.stdout.write(JSON.stringify(exam)); continue; }
      if (cmd === "table") { console.log(answerTable(exam)); continue; }
      for (const [k, list] of [["誤り", exam.errors], ["注意", exam.warnings]])
        for (const e of list) { ng++; console.log(`${k}: ${f}:${e.line}${e.q ? ` Q${e.q}` : ""} ${e.msg}`); }
      console.log(`${f}: ${exam.questions.length} 問、誤り ${exam.errors.length}、注意 ${exam.warnings.length}`);
    }
    process.exitCode = ng ? 1 : 0;
  }
}
