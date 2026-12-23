/* 模擬テストの画面（exams/quiz.html）の動作の検査。ブラウザの代わりに、最小の偽の DOM でスクリプトを動かす。
   使い方:  node tools/test_exam_page.cjs   （先に python3 tools/build_exam.py） */
const fs = require("fs"), path = require("path"), vm = require("vm"), assert = require("assert");
const EXAMS = path.join(__dirname, "..", "exams");
const script = fs.readFileSync(path.join(EXAMS, "quiz.html"), "utf-8").match(/<script>\n([\s\S]*)<\/script>/)[1];
const MD = n => fs.readFileSync(path.join(EXAMS, n, "questions.md"), "utf-8");
const PAGE = "https://example.test/base/exams/quiz.html";

async function open({href = PAGE, store = new Map(), files = {"ccar-f": MD("ccar-f"), "ccao-f": MD("ccao-f")}} = {}) {
  const on = {}, listen = id => (type, f) => { on[id + ":" + type] = f; }, asked = [];
  const els = {}, el = id => els[id] ||= {id, style: {}, dataset: {}, hidden: false, textContent: "", innerHTML: "", value: "", focus() {}, click() {},
    scrollIntoView() {}, getBoundingClientRect: () => ({top: 0}), setAttribute() {}, addEventListener: listen(id)};
  const box = {URL, URLSearchParams, AbortSignal, console, window: {scrollTo() {}}, location: new URL(href),
    localStorage: {getItem: k => store.get(k) ?? null, setItem: (k, v) => store.set(k, String(v)), removeItem: k => store.delete(k)},
    document: {getElementById: el, documentElement: {style: {}, dataset: {}}, querySelectorAll: () => [], addEventListener: listen("document")},
    fetch: async (u, o) => { asked.push([u, o.cache]); const t = /^[^/]+\/questions\.md$/.test(u) ? files[u.split("/")[0]] : undefined; return {ok: t !== undefined, text: async () => t ?? "404"}; }};
  vm.createContext(box);
  vm.runInContext(script, box);
  const run = code => vm.runInContext(code, box);
  for (let i = 0; i < 50 && !run("typeof S !== 'undefined' && !!S"); i++) await new Promise(r => setTimeout(r, 5));
  // 画面に出ているボタンを押す（属性か id で選ぶ。画面になければ失敗）
  const click = sel => {
    const [, name, val] = sel.match(/^(?:data-)?([\w-]+)=(.*)$/) || [, "id", sel], b = {id: "", dataset: {}, disabled: false};
    if (name === "id") b.id = val; else {
      assert(Object.values(els).some(e => String(e.innerHTML).includes(`data-${name}="${val}"`)), "ボタンがない: " + sel); b.dataset[name] = val; }
    return on["document:click"]({target: {closest: () => b}});
  };
  return {run, els, store, asked, click, fire: (id, type, target) => on[id + ":" + type]({target})};
}
const later = (n, from, to) => { const s = MD(n); assert(s.includes(from), from); return {"ccar-f": MD("ccar-f"), "ccao-f": MD("ccao-f"), [n]: s.replace(from, to)}; };
const solve = (p, k) => p.run(`answer(${k ? JSON.stringify(k) : "Q[cur().ids[cur().pos]].answer"})`);
const Q3 = [...MD("ccao-f").matchAll(/^### Q3[（ ][\s\S]*?(?=^### Q4)/gm)].map(m => m[0]);

const tests = {
  async "2 つの問題集を切り替えられ、URL の ?set= で選べる"() {
    const p = await open({href: PAGE + "?set=ccao-f"});
    assert.equal(p.run("D.id"), "ccao"); assert.equal(p.run("D.source"), "live");
    p.run("setSet('ccar')"); assert.match(p.els.title.textContent, /CCAR-F/);
  },
  async "全問を正解すると満点になる"() {
    for (const id of ["ccar", "ccao"]) {
      const p = await open(); p.run(`setSet('${id}')`);
      const n = p.run("ALL.length");
      for (let i = 0; i < n; i++) { p.run(`go(${i})`); solve(p); }
      assert.equal(p.run("stats(cur()).ok"), n);
    }
  },
  async "questions.md を直すと、作り直さなくても画面に出る"() {
    const p = await open({files: later("ccar-f", "1.1 エージェントループ）\n", "1.1 直したテーマ）\n")});
    assert.equal(p.run("setOf('ccar').questions[0].theme"), "直したテーマ");
  },
  async "questions.md を、毎回確かめて読む"() {
    const p = await open(); assert.deepEqual(p.asked, [["ccar-f/questions.md", "no-cache"], ["ccao-f/questions.md", "no-cache"]]);
  },
  async "ボタンと選択で、切り替え・回答・移動・成績・やり直しができる"() {
    const p = await open(); p.click("set=ccao"); assert.equal(p.run("D.id"), "ccao"); p.click("set=ccar");
    const right = p.run("Q[1].answer"), wrong = right === "A" ? "B" : "A";
    p.click("key=" + wrong); assert.equal(p.run("cur().ans[1]"), wrong);
    assert.match(p.els.view.innerHTML, new RegExp(`class="opt ok" data-key="${right}"`)); assert.match(p.els.view.innerHTML, new RegExp(`class="opt ng" data-key="${wrong}"`));
    p.click("act=next"); assert.equal(p.run("cur().pos"), 1); p.click("prev"); assert.equal(p.run("cur().pos"), 0); p.click("skip"); assert.equal(p.run("cur().pos"), 1);
    p.click("jump=4"); assert.equal(p.run("cur().pos"), 4); p.click("toResult"); assert.match(p.els.view.innerHTML, /0 \/ 1問正解/);
    p.click("mode=review"); assert.deepEqual([...p.run("cur().ids")], [1]); p.click("key=" + right); assert.equal(p.run("wrongIn().length"), 0);
    p.click("mode=order"); p.click("jump=6"); p.click("key=" + (p.run("Q[7].answer") === "A" ? "B" : "A")); p.click("mode=review"); assert.deepEqual([...p.run("cur().ids")], [7]);
    p.click("mode=order"); p.fire("range", "change", {value: "d2"}); assert.equal(p.run("Q[cur().ids[0]].domain"), 2);
    p.fire("range", "change", {value: "all"}); p.click("restart"); p.els.dlgYes.onclick(); assert.equal(p.run("stats(cur()).done"), 0);
  },
  async "問題文と選択肢の記号は、HTML として動かない"() {
    const p = await open({files: later("ccar-f", "\n- A. ", "\n- A. <img src=x onerror=alert(1)> ")}); p.run("setSet('ccar')");
    assert(!p.els.view.innerHTML.includes("<img")); assert(p.els.view.innerHTML.includes("&lt;img"));
    const s = await open({files: later("ccar-f", "\n- A. ", "\n- A. x\n<img src=y>\n- A. ")}); s.run("setSet('ccar')");
    assert(!s.els.issues.innerHTML.includes("<img")); assert(s.els.issues.innerHTML.includes("&lt;img"));
  },
  async "書き誤りの版を開いて回答しても、読めなくなった問題の記録は、直すと戻る"() {
    const a = await open(); a.run("setSet('ccar')");
    const n = a.run("ALL.length"); for (let i = 0; i < n; i++) { a.run(`go(${i})`); a.run("answer('A')"); }
    const before = JSON.stringify(a.run("[cur().ans, S.wrong]"));
    for (const broken of [MD("ccar-f").replace(/^- D\. .*$/m, ""), MD("ccar-f").replace(/^## 分野2[\s\S]*?(?=^## 分野3)/m, ""), MD("ccar-f").replace(/^### Q(?!1 )(?=\d+ 正解)/gm, "### X")]) {
      const b = await open({store: a.store, files: {"ccar-f": broken, "ccao-f": MD("ccao-f")}});
      b.run("setSet('ccar')"); assert(b.run("ALL.length") < n); b.run("go(0)");
      const c = await open({store: a.store}); c.run("setSet('ccar')");
      assert.equal(JSON.stringify(c.run("[cur().ans, S.wrong]")), before);
    }
  },
  async "読めないときは、同梱の写しを使う"() {
    for (const o of [{files: {}}, {href: "file:///x/exams/quiz.html"}]) {
      const p = await open(o); assert.equal(p.run("D.source"), "copy"); assert(p.run("ALL.length") > 0);
    }
  },
  async "書き方の誤りは、その問題だけを外して知らせる"() {
    const p = await open({files: later("ccar-f", "\n- D. ", "\n- E. ")});
    p.run("setSet('ccar')");
    assert.equal(p.run("Q[1]"), undefined); assert(p.run("ALL.length") > 1);
    assert.equal(p.els.issuesBox.hidden, false); assert.match(p.els.issues.innerHTML, /Q1/);
  },
  async "解説のリンクは、公開サイトのページを指す"() {
    const p = await open(), a = p.run("setSet('ccar'), inline('[題](../../courses/x/README.md)')");
    assert.match(a, /href="https:\/\/example\.test\/base\/courses\/x\/README" target="_blank"/);
    const f = await open({href: "file:///x/exams/quiz.html"});
    assert.match(f.run("inline('[題](../../courses/x/README.md)')"), /href="https:\/\/sgtao\.github\.io\/learning-Claude-Academy\/courses\/x\/README"/);
    for (const bad of ["javascript:alert(1)", "//evil.test/a", "http://a.test", "\\\\evil.test/a", "\u0001javascript:alert`1`", "data:text/html,x"]) assert.equal(p.run(`inline('[題](${bad.replace(/[()]/g, "").replace(/\\/g, "\\\\")})')`).includes("<a "), false, bad);
    assert(!p.run(`inline('<img src=x onerror=alert(1)> [<b>](https://a.test/"x)')`).match(/<img|<b>|"x/));
  },
  async "前の版の記録（印なし）を引き継ぐ"() {
    const store = new Map([["ccao-quiz-v1", JSON.stringify({mode: "order", range: "p2", wrong: {30: true}, sessions: {"order@p2": {ids: Array.from({length: 23}, (_, i) => 26 + i), ans: {26: "A"}, pos: 1, result: false}}})]]);
    const p = await open({store, href: PAGE + "?set=ccao-f"});
    assert.equal(p.run("S.range"), "p2"); assert.equal(p.run("cur().ans[26]"), "A"); assert.equal(p.run("S.wrong[30]"), true);
  },
  async "問題を直すと、その問題の回答だけが消える"() {
    const a = await open({href: PAGE + "?set=ccao-f"});
    for (const i of [0, 1, 2]) { a.run(`go(${i})`); solve(a); }
    for (const from of ["Q[2].text", "Q[2].options[3]"]) {
      const t = a.run(from), p = await open({store: new Map(a.store), href: PAGE + "?set=ccao-f", files: later("ccao-f", t, t + "（直した）")});
      assert.deepEqual(Object.keys(p.run("cur().ans")), ["1", "3"]);
    }
    const old = a.run("Q[2].answer"), now = old === "A" ? "B" : "A";
    const s = MD("ccao-f").replace(`### Q2 正解 ${old}`, `### Q2 正解 ${now}`).replace(new RegExp(`\\| 2 \\| ${old}`), `| 2 | ${now}`);
    const p = await open({store: a.store, href: PAGE + "?set=ccao-f", files: {"ccar-f": MD("ccar-f"), "ccao-f": s}});
    assert.equal(p.run("Q[2].answer"), now); assert.deepEqual(Object.keys(p.run("cur().ans")), ["1", "3"]);
  },
  async "問題を足しても消しても、ほかの回答は残る"() {
    const a = await open({href: PAGE + "?set=ccao-f"});
    for (const i of [0, 3]) { a.run(`go(${i})`); solve(a); }
    assert.equal(Q3.length, 2);
    const cut = MD("ccao-f").replace(Q3[0], "").replace(Q3[1], "");
    const p = await open({store: a.store, href: PAGE + "?set=ccao-f", files: {"ccar-f": MD("ccar-f"), "ccao-f": cut}});
    assert.equal(p.run("Q[3]"), undefined); assert.deepEqual(Object.keys(p.run("cur().ans")), ["1", "4"]);
    const b = await open({store: p.store, href: PAGE + "?set=ccao-f"});         // 元に戻す＝1 問足す
    assert.equal(b.run("cur().ids[2]"), 3); assert.deepEqual(Object.keys(b.run("cur().ans")), ["1", "4"]);
  },
  async "手元の MD は、公開の問題の進捗と混ざらず、戻せる"() {
    const p = await open({href: PAGE + "?set=ccao-f"}); solve(p);
    p.run("globalThis.MDTEXT = " + JSON.stringify(MD("ccar-f")));
    const input = {files: [{name: "a.md", text: async () => p.run("MDTEXT")}], value: "a"};
    await p.fire("mdFile", "change", input); assert.equal(input.value, "");
    assert.equal(p.run("D.source"), "local"); assert.equal(p.run("D.key"), "ccar-quiz-v1:local"); assert.match(p.els.title.textContent, /CCAR-F/); assert.equal(p.run("stats(cur()).done"), 0);
    await p.run("openMd({name:'bad.md', text: async () => 'だめ'})");
    assert.equal(p.run("D.local"), "a.md"); assert.match(p.els.issuesHead.textContent, /bad\.md/);
    p.click("closeMd"); assert.equal(p.run("D.source"), "live"); assert.equal(p.run("D.id"), "ccar"); p.click("set=ccao");
    assert.equal(p.run("D.source"), "live"); assert.equal(p.run("stats(cur()).done"), 1);
  },
};
(async () => {
  let ng = 0;
  for (const [name, f] of Object.entries(tests)) try { await f(); console.log("ok  " + name); } catch (e) { ng++; console.log("NG  " + name + "\n    " + e.stack.split("\n").slice(0, 6).join("\n    ")); }
  process.exitCode = ng ? 1 : 0;
})();
