const pptxgen = require("pptxgenjs");
const path = require("path");
// directory of the pptx skill that provides scripts/apply_theme.js
const SK = process.env.PPTX_SKILL_DIR;
if (!SK) throw new Error("set PPTX_SKILL_DIR to the pptx skill directory");
const { applyTheme } = require(SK + "/scripts/apply_theme.js");
const P = path.join(__dirname, "figures") + path.sep;
const OUT = process.argv[2];

const THEME = {
  name: "SAO Simple",
  headFontFace: "Malgun Gothic", bodyFontFace: "Malgun Gothic",
  colors: { dk1: "1F242B", lt1: "FFFFFF", dk2: "666E75", lt2: "F2F4F7", accent1: "29639C", accent2: "C2410C",
    accent3: "9AA5B1", accent4: "A9B0B7", accent5: "D5D9DE", accent6: "E3EAFB", hlink: "29639C", folHlink: "666E75" },
};
const H = THEME.colors;
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625
pres.theme = { headFontFace: "Malgun Gothic", bodyFontFace: "Malgun Gothic" };
pres.title = "SAO 논문 발표";
const C = pres.SchemeColor;
const INK = C.text1, MUTED = C.text1, CARD = C.background2, BLUE = C.accent1, WARN = C.accent2, WHITE = C.background1, HAIR = C.accent5, TINT = C.accent6;
const MX = 0.45, CW = 9.1;

pres.defineSlideMaster({
  title: "TITLE", background: { color: H.lt1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 1.3, w: 8.4, h: 1.0, fontSize: 24, bold: true, color: INK, align: "center", valign: "middle", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "authors", type: "body", x: 0.8, y: 2.55, w: 8.4, h: 0.35, fontSize: 14, color: INK, align: "center", valign: "middle", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "affil", type: "body", x: 0.8, y: 2.92, w: 8.4, h: 0.3, fontSize: 11, color: MUTED, align: "center", valign: "middle", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "venue", type: "body", x: 0.8, y: 3.6, w: 8.4, h: 0.35, fontSize: 14, color: BLUE, align: "center", valign: "middle", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT", background: { color: H.lt1 },
  objects: [
    { placeholder: { options: { name: "kicker", type: "body", x: MX, y: 0.3, w: CW, h: 0.22, fontSize: 9, bold: true, color: BLUE, margin: 0, valign: "middle" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: MX, y: 0.55, w: CW, h: 0.5, fontSize: 20, bold: true, color: INK, margin: 0, valign: "middle", align: "left" }, text: "" } },
  ],
  slideNumber: { x: 9.05, y: 5.2, w: 0.5, h: 0.22, fontSize: 9, color: H.dk2, align: "right", margin: 0 },
});

function R(str, base = {}) {
  const out = [];
  str.split(/(_\{[^}]*\}|\^\{[^}]*\}|\*\*[^*]+\*\*)/g).filter((s) => s !== "").forEach((s) => {
    if (s.startsWith("_{")) out.push({ text: s.slice(2, -1), options: { ...base, subscript: true } });
    else if (s.startsWith("^{")) out.push({ text: s.slice(2, -1), options: { ...base, superscript: true } });
    else if (s.startsWith("**")) out.push({ text: s.slice(2, -2), options: { ...base, bold: true } });
    else out.push({ text: s, options: { ...base } });
  });
  return out;
}
const NP = (x) => x.replace(/([가-힣])\.$/, "$1");
function BL(str) {
  const parts = str.split(/(?<=[가-힣a-zA-Z)]\.)\s+(?=\S)/).map(NP);
  if (parts.length < 2) return null;
  const runs = [];
  parts.forEach((p, i) => {
    const r = R(p);
    r[0].options.bullet = { indent: 10 };
    r[r.length - 1].options.breakLine = i < parts.length - 1;
    runs.push(...r);
  });
  return runs;
}
const T = (s, text, x, y, w, h, o = {}) => {
  let body = text, extra = {};
  if (typeof text === "string") {
    const b = (o.fontSize || 12) > 10.5 && !o.noBullet ? BL(text) : null;
    body = b || R(NP(text));
    if (b) extra = { paraSpaceAfter: 3, valign: "top" };
  }
  return s.addText(body, { x, y, w, h, fontSize: 12, color: INK, margin: 0, valign: "top", isTextBox: true, ...o, ...extra });
};
const EQM = require("./eq/meta.json");
const EQD = path.join(__dirname, "eq") + path.sep;
// place a rendered equation inside box (x,y,bw,bh) at nominal font size pt; shrinks to fit
function EQ(s, name, x, y, bw, bh, pt = 14, align = "center") {
  const m = EQM[name]; if (!m) throw new Error("no eq " + name);
  const k = 0.4306 * pt / 72; let w = m.w * k, h = m.h * k;
  const f = Math.min(1, bw / w, bh / h); w *= f; h *= f;
  const ix = align === "left" ? x : align === "right" ? x + bw - w : x + (bw - w) / 2;
  s.addImage({ path: EQD + name + ".png", x: ix, y: y + (bh - h) / 2, w, h, altText: name, objectName: "eq-" + name });
}
function LIST(s, arr, x, y, w, h, fs = 12) {
  const runs = arr.map((a, j) => ({ text: a, options: { bullet: { indent: 10 }, breakLine: j < arr.length - 1 } }));
  s.addText(runs, { x, y, w, h, fontSize: fs, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 3 });
}
const card = (s, x, y, w, h, color = CARD, name = "card") =>
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color }, line: { type: "none" }, objectName: name });
const label = (s, text, x, y, w, o = {}) => T(s, text, x, y, w, 0.24, { fontSize: 9.5, bold: true, color: BLUE, valign: "middle", ...o });
const DY = 0.65;
function takeaway(s, text, sub, y = 4.3) {
  T(s, text, MX, 1.12 - DY, CW, 0.62, { fontSize: 12.5, color: INK, valign: "top" });
  if (sub) T(s, sub, MX + 0.1, y, CW - 0.2, 0.4, { fontSize: 10, color: MUTED });
}
// speaker notes come from script.md ("## N. title" sections, in slide order)
const SCRIPT = (() => {
  const md = require("fs").readFileSync(path.join(__dirname, "script.md"), "utf8");
  const out = {};
  md.split(/^## /m).slice(1).forEach((sec) => {
    const m = sec.match(/^(\d+)\. [^\n]*\n([\s\S]*)$/);
    if (m) out[Number(m[1])] = m[2].trim();
  });
  return out;
})();
let SLIDE_NO = 1; // slide 1 is the title slide
function slide(section, kicker, title, notes) {
  SLIDE_NO += 1;
  if (SCRIPT[SLIDE_NO]) notes = SCRIPT[SLIDE_NO];
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(kicker, { placeholder: "kicker" });
  s.addText(R(title), { placeholder: "title" });
  s.addNotes(notes);
  const sh = (o) => ({ ...o, y: o.y + DY });
  const aT = s.addText.bind(s), aS = s.addShape.bind(s), aI = s.addImage.bind(s), aB = s.addTable.bind(s);
  s.addText = (x, o) => aT(x, sh(o)); s.addShape = (k, o) => aS(k, sh(o)); s.addImage = (o) => aI(sh(o)); s.addTable = (r, o) => aB(r, sh(o));
  return s;
}
const bN = { type: "none" }, bH = { type: "solid", pt: 0.5, color: H.accent5 }, bR = { type: "solid", pt: 1, color: H.dk1 };
function table(s, head, rows, x, y, w, colW, o = {}) {
  const fs = o.fontSize || 12, m = [0, 0.08, 0, 0.08];
  const hrow = head.map((t, i) => ({ text: t, options: { fontSize: fs, bold: true, color: INK, align: i === 0 ? "left" : "center", valign: "middle", border: [bR, bN, bR, bN], margin: m } }));
  const body = rows.map((r, ri) => r.map((c, i) => {
    const hl = o.hl === ri || (o.hlCol === i), mu = (o.muted || []).includes(ri);
    return { text: R(c), options: { fontSize: fs, color: hl ? BLUE : mu ? MUTED : INK, bold: hl, italic: mu, align: i === 0 ? "left" : "center", valign: "middle", border: [bN, bN, ri === rows.length - 1 ? bR : bH, bN], margin: m } };
  }));
  s.addTable([hrow, ...body], { x, y, w, colW, rowH: o.rowH || 0.36, objectName: o.name || "table" });
}

// 1 ─ Title
pres.addSection({ title: "Intro" });
{
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Intro" });
  s.addText("Single-Rollout Asynchronous Optimization\nfor Agentic Reinforcement Learning", { placeholder: "title" });
  s.addText("Zhenyu Hou      Yujiang Li      Jie Tang      Yuxiao Dong", { placeholder: "authors" });
  s.addText("Tsinghua University  ·  Z.AI", { placeholder: "affil" });
  s.addText("arXiv:2607.07508", { placeholder: "venue" });
  s.addNotes(SCRIPT[1] || "");
}

{
  const s = slide("Intro", "BACKGROUND: AGENTIC RL", "Action과 observation이 번갈아 나옴",
    "먼저 agent trajectory의 구조입니다. 논문은 trajectory를 a0, o0, a1, o1 순서로 씁니다. Action은 model이 생성한 token이고, observation은 환경이 돌려준 token입니다. 아래 문구는 coding agent 예시입니다.\n\n두 가지를 기억해 두시면 됩니다. 첫째, rollout 길이가 제각각입니다. SWE-Bench는 최대 300 turn까지 갑니다. 둘째, observation은 model이 만든 token이 아닙니다. 이 두 가지가 뒤에서 문제가 됩니다.");
  const seq = [["a0", "파일 검색", 1], ["o0", "검색 결과", 0], ["a1", "Code 열람", 1], ["o1", "Code 내용", 0], ["a2", "Patch 실행", 1], ["o2", "Test log", 0]];
  const bw = 1.38, g = 0.164;
  seq.forEach(([t, d, act], i) => {
    const x = MX + i * (bw + g);
    card(s, x, 1.5, bw, 0.7, act ? BLUE : CARD, "token");
    EQ(s, t, x, 1.5, bw, 0.7, 20);
    T(s, d, x, 2.28, bw, 0.26, { fontSize: 11, color: act ? INK : MUTED, align: "center", valign: "middle" });
  });
  const w = (CW - 0.2) / 2;
  [["ACTION", "Model이 생성한 token", "Tool call, code, reasoning"], ["OBSERVATION", "환경이 돌려준 token", "Model이 생성하지 않음"]].forEach(([k, v, d], i) => {
    const x = MX + i * (w + 0.2);
    card(s, x, 2.85, w, 1.05);
    label(s, k, x + 0.22, 2.95, w - 0.44);
    T(s, v, x + 0.22, 3.22, w - 0.44, 0.3, { fontSize: 14, bold: true, valign: "middle" });
    T(s, d, x + 0.22, 3.53, w - 0.44, 0.26, { fontSize: 11, color: MUTED, valign: "middle" });
  });
  takeaway(s, "Model이 생성한 action과 환경이 돌려준 observation이 번갈아 나옴. Rollout 길이는 task마다 크게 다름.", "SWE-Bench Verified는 최대 300 turn, context는 128k token.", 4.15);
}
{
  const s = slide("Intro", "BACKGROUND: PPO", "PPO 학습 loop: rollout → advantage → update",
    "PPO가 어떻게 학습하는지 그림으로 먼저 보겠습니다.\n\n[1] 현재 policy로 rollout을 생성합니다. 이 시점의 policy가 나중에 old policy가 됩니다.\n\n[2] Value model이 trajectory의 각 token 위치에서 value, 즉 앞으로 받을 reward의 기대값을 예측합니다.\n\n[3] 실제로 받은 reward와 value의 차이로 advantage를 계산합니다. GAE를 씁니다.\n\n[4] Advantage가 양수인 token의 확률은 높이고 음수인 token의 확률은 낮추도록 policy를 update합니다. 이때 importance ratio로 보정하고 clip합니다. Value model도 실제 return에 맞게 update합니다.\n\n그리고 update된 policy로 다시 rollout을 생성합니다.\n\n[Bottom] 아래는 rollout 하나를 token 단위로 펼친 그림입니다. Policy가 prompt 다음부터 token을 하나씩 생성하고, 끝나면 환경이 채점해서 reward를 줍니다. 이 예시에서는 성공해서 1입니다.\n\nCritic은 각 token을 생성하기 직전에, 이대로 가면 reward를 얼마나 받을지 기대값을 예측합니다. 이것이 value입니다. 처음에는 0.60이었고 뒤로 갈수록 0.90까지 올라갑니다.\n\nAdvantage는 실제 결과에서 이 기대를 뺀 값입니다. 첫 token은 기대가 0.60이었는데 결과가 1이니 +0.40이고, 마지막 token은 기대가 이미 0.90이었으니 +0.10입니다. 같은 성공이라도 기대가 낮았던 시점의 token이 더 큰 advantage를 받습니다. 예상 밖으로 잘된 선택을 더 강하게 강화한다는 뜻입니다.\n\n숫자는 예시이고, 가장 단순한 경우를 그린 것입니다. 실제 식은 뒤에서 다룹니다.");
  takeaway(s, "Advantage = 실제 결과 − 그 token을 생성하기 전의 기대(value)임. 기대가 낮았는데 잘되면 크게 올리고, 기대만큼이면 거의 바꾸지 않음.");
  const steps = [
    ["1", "Rollout", "Policy가 token을 생성하고, 환경이 reward를 줌"],
    ["2", "Value", "Critic이 각 token 직전의 기대값을 예측함"],
    ["3", "Advantage", "실제 결과에서 기대를 뺌"],
    ["4", "Update", "Ratio를 clip하며 policy를 update함"],
  ];
  const g = 0.36, w = (CW - 3 * g) / 4, y0 = 1.3, h = 1.05;
  steps.forEach(([n, k, d], i) => {
    const x = MX + i * (w + g);
    card(s, x, y0, w, h, i === 3 ? TINT : CARD, "step-" + n);
    T(s, n, x + 0.18, y0 + 0.1, 0.3, 0.34, { fontSize: 18, bold: true, color: BLUE, valign: "middle" });
    T(s, k, x + 0.5, y0 + 0.1, w - 0.6, 0.34, { fontSize: 14, bold: true, valign: "middle" });
    T(s, d, x + 0.18, y0 + 0.5, w - 0.36, 0.48, { fontSize: 10.5 });
    if (i < 3) s.addShape(pres.shapes.LINE, { x: x + w + 0.05, y: y0 + h / 2, w: g - 0.1, h: 0, line: { color: H.accent1, width: 1.5, endArrowType: "triangle" } });
  });
  const xa = MX + w / 2, xb = MX + 3 * (w + g) + w / 2, yb = y0 + h + 0.25;
  s.addShape(pres.shapes.LINE, { x: xb, y: y0 + h, w: 0, h: 0.25, line: { color: H.accent1, width: 1.5 } });
  s.addShape(pres.shapes.LINE, { x: xa, y: yb, w: xb - xa, h: 0, line: { color: H.accent1, width: 1.5 } });
  s.addShape(pres.shapes.LINE, { x: xa, y: y0 + h + 0.02, w: 0, h: 0.23, line: { color: H.accent1, width: 1.5, beginArrowType: "triangle" } });
  s.addShape(pres.shapes.RECTANGLE, { x: MX + CW / 2 - 1.9, y: yb - 0.14, w: 3.8, h: 0.28, fill: { color: WHITE }, line: { type: "none" }, objectName: "loop-label-bg" });
  T(s, "Update된 policy로 다시 rollout (반복)", MX + CW / 2 - 1.9, yb - 0.14, 3.8, 0.28, { fontSize: 11, bold: true, color: BLUE, align: "center", valign: "middle" });
  // token-level view of one rollout
  const lx = MX, tx = MX + 2.05, cwid = 0.95, cg = 0.08, ry = 2.95, rs = 0.27, r0 = 0.44;
  const cols = [["Prompt", null], ["y1", 0], ["y2", 1], ["y3", 2], ["…", null], ["yT", 3], ["환경이 채점", null]];
  const widths = [0.95, cwid, cwid, cwid, 0.5, cwid, 1.05];
  const rowsV = [["1", "결과: 최종 reward", ["1", "1", "1", "1"]], ["2", "기대: 생성 전의 value", ["0.60", "0.62", "0.75", "0.90"]], ["3", "Advantage = 결과 − 기대", ["+0.40", "+0.38", "+0.25", "+0.10"]]];
  T(s, "1", lx, ry, 0.2, 0.36, { fontSize: 11, bold: true, color: BLUE, valign: "middle" });
  T(s, "Rollout: token을 하나씩 생성", lx + 0.22, ry, 1.8, 0.36, { fontSize: 10.5, bold: true, valign: "middle", noBullet: true });
  rowsV.forEach(([n, lab], r) => {
    const y = ry + r0 + r * rs;
    T(s, n, lx, y, 0.2, rs, { fontSize: 11, bold: true, color: BLUE, valign: "middle" });
    T(s, lab, lx + 0.22, y, 1.8, rs, { fontSize: 10.5, bold: r === 2, valign: "middle", noBullet: true });
    s.addShape(pres.shapes.LINE, { x: lx, y: y, w: CW, h: 0, line: { color: H.accent5, width: 0.5 } });
  });
  let cx = tx;
  cols.forEach(([c, vi], k) => {
    const w = widths[k];
    if (c === "…") T(s, "…", cx, ry, w, 0.36, { fontSize: 14, align: "center", valign: "middle" });
    else if (vi === null) {
      card(s, cx, ry, w, 0.36, c === "Prompt" ? CARD : TINT, "chip");
      T(s, c, cx, ry, w, 0.36, { fontSize: 10.5, bold: c !== "Prompt", color: c === "Prompt" ? INK : BLUE, align: "center", valign: "middle" });
    } else {
      card(s, cx, ry, w, 0.36, BLUE, "token-chip");
      EQ(s, c, cx, ry + 0.03, w, 0.3, 16);
      rowsV.forEach(([, , v], r) => {
        const val = v[vi], adv = r === 2, rew1 = false;
        T(s, val, cx, ry + r0 + r * rs, w, rs, { fontSize: 10.5, bold: adv || rew1, color: adv ? (val.startsWith("−") ? WARN : BLUE) : rew1 ? BLUE : INK, align: "center", valign: "middle" });
      });
    }
    cx += w + cg;
  });
  T(s, "기대가 낮았던 token일수록 같은 성공에서 더 큰 advantage를 받음", MX, ry + r0 + 3 * rs + 0.08, CW, 0.28, { fontSize: 12, bold: true, color: BLUE, valign: "middle", noBullet: true });
  T(s, "숫자는 예시임. Reward는 끝에 한 번 주어지고 모든 token이 그 결과를 공유함 (γ = λ = 1 기준, 자세한 식은 뒤 장).", MX, ry + r0 + 3 * rs + 0.38, CW - 0.6, 0.24, { fontSize: 9.5, valign: "middle", noBullet: true });
}
{
  const s = slide("Intro", "BACKGROUND: PPO", "PPO에 등장하는 model 세 가지",
    "PPO에는 model이 세 개 등장합니다.\n\n[Left] Policy model입니다. 우리가 학습하려는 LLM 자체이고, actor라고도 부릅니다. Prompt를 받아 token을 생성하고, 매 step gradient로 update됩니다.\n\n[Middle] Old policy입니다. Rollout을 만들 때의 policy를 그대로 복사해 둔 snapshot입니다. 학습하지 않고 고정해 두며, importance ratio의 분모, 즉 기준점으로만 씁니다. Reference라고 부르기도 합니다.\n\n[Right] Critic, 즉 value model입니다. 지금까지 생성된 token을 보고, 이대로 가면 최종 reward를 얼마나 받을지 예측합니다. Advantage를 계산할 때만 쓰고, 학습이 끝나면 쓰지 않습니다.\n\n[Bottom] 참고로 GRPO 원 논문 등에서 reference model은 KL penalty용으로 고정한 초기 model을 뜻하기도 합니다. 이 논문의 objective에는 KL 항이 없습니다.");
  takeaway(s, "학습되는 것은 policy와 critic 두 개임. Old policy는 학습하지 않는 기준점임.");
  const cols = [
    ["ACTOR", "Policy model", "pi_theta", ["학습 대상인 LLM", "Prompt를 받아 token을 생성함", "매 step gradient로 update됨"]],
    ["REFERENCE", "Old policy", "pi_old", ["Rollout을 만들 때의 policy snapshot", "학습하지 않고 고정함", "Importance ratio의 분모로 쓰임"]],
    ["CRITIC", "Value model", "v_phi", ["지금까지의 token을 보고 최종 reward를 예측함", "Advantage 계산에 쓰임", "학습이 끝나면 쓰지 않음"]],
  ];
  const w = (CW - 0.4) / 3;
  cols.forEach(([k, v, e, ls], i) => {
    const x = MX + i * (w + 0.2);
    card(s, x, 1.3, w, 2.45, i === 1 ? CARD : CARD);
    label(s, k, x + 0.22, 1.4, 1.6);
    T(s, v, x + 0.22, 1.7, 1.9, 0.34, { fontSize: 15, bold: true, valign: "middle" });
    EQ(s, e, x + w - 0.95, 1.66, 0.75, 0.42, 18, "right");
    LIST(s, ls, x + 0.22, 2.25, w - 0.44, 1.4, 11.5);
  });
  T(s, "Reference model은 KL penalty용으로 고정한 초기 model을 뜻하기도 함 (GRPO 원 논문 등). 이 논문의 objective에는 KL 항이 없음.", MX + 0.1, 3.95, CW - 0.2, 0.3, { fontSize: 10, noBullet: true });
}
{
  const s = slide("Intro", "BACKGROUND: CRITIC", "Critic: LLM이 숫자 하나를 출력하게 만든 model",
    "Critic이 어떻게 생겼는지 보겠습니다.\n\n[Top] Policy는 token sequence를 받아 LLM backbone을 거치고, LM head에서 다음 token의 확률 분포를 냅니다. Vocabulary 크기만큼의 출력입니다.\n\n[Bottom] Critic은 같은 구조의 LLM을 하나 더 둔 것입니다. 다만 마지막에 확률 분포 대신 숫자 하나를 냅니다. 이 숫자가 value이고, 여기서부터 계속 진행했을 때 받을 reward의 기대값입니다. 각 token 위치마다 value가 하나씩 나옵니다.\n\n[Bottom note] 그래서 PPO는 model이 하나 더 필요하고 memory가 약 두 배 듭니다. GRPO가 critic을 없앤 이유입니다. 이 논문에서는 policy와 같은 SFT model로 critic을 초기화하고, attention은 freeze한 채 MoE layer만 학습합니다. 크기를 보면, 이 model의 hidden state는 2,048차원이고 vocabulary는 151,936개입니다. 그래서 LM head는 parameter가 약 3억 1천만 개입니다. Value head는 숫자 하나만 내면 되므로, linear layer 하나라면 약 2천 개입니다. Head만 보면 critic이 훨씬 작지만, 30B인 backbone이 같은 크기라 model 전체로는 거의 같습니다. Hidden과 vocabulary 크기는 공개된 model 설정값이고, value head의 구조는 논문에 나와 있지 않아서 linear layer 하나로 가정했습니다.");
  takeaway(s, "Policy와 같은 구조의 LLM을 하나 더 두고, 각 token 위치에서 숫자 하나(value)를 출력함. Value는 거기서부터 계속했을 때 받을 reward의 기대값임.");
  const rowsD = [
    ["POLICY (ACTOR)", ["Token sequence", "LLM backbone\nhidden 2,048", "LM head\n2,048 → 151,936", "다음 token의 확률 분포\n(vocabulary 151,936개)"], false],
    ["CRITIC (VALUE MODEL)", ["Token sequence", "LLM backbone (별도 copy)\nhidden 2,048", "Value head\n2,048 → 1", "Scalar 1개: value"], true],
  ];
  const g = 0.36, bw = (CW - 3 * g) / 4;
  rowsD.forEach(([lab, boxes, crit], r) => {
    const y = 1.3 + r * 1.3;
    label(s, lab, MX, y, 4);
    boxes.forEach((b, i) => {
      const x = MX + i * (bw + g), last = i === 3;
      card(s, x, y + 0.28, bw, 0.72, last ? (crit ? BLUE : TINT) : CARD, "box");
      T(s, b, x + 0.06, y + 0.28, bw - 0.12, 0.72, { fontSize: 11, noBullet: true, bold: last, color: last && crit ? WHITE : INK, align: "center", valign: "middle" });
      if (i < 3) s.addShape(pres.shapes.LINE, { x: x + bw + 0.05, y: y + 0.64, w: g - 0.1, h: 0, line: { color: H.accent1, width: 1.5, endArrowType: "triangle" } });
    });
  });
  LIST(s, ["Head 크기: LM head는 2,048 × 151,936 ≈ 3.1억 parameter, value head는 linear 1층이면 약 2천 parameter", "Backbone은 같은 크기라, model이 하나 더 필요해 memory가 약 2배 듦 (GRPO가 critic을 없앤 이유)", "이 논문: policy와 같은 SFT model로 초기화하고, attention은 freeze, MoE layer만 학습함"], MX + 0.1, 3.72, CW - 0.2, 0.7, 10.5);
  T(s, "Hidden과 vocabulary 크기는 Qwen3-30B-A3B의 공개 config 기준. Value head의 구조는 논문에 없어 linear 1층으로 가정함.", MX + 0.1, 4.47, CW - 0.2, 0.25, { fontSize: 10, noBullet: true });
}
{
  const s = slide("Intro", "BACKGROUND: CRITIC", "Critic은 실제 reward를 정답으로, 매 step 학습함",
    "Critic은 언제, 무엇으로 학습할까요.\n\n[Top] 무엇으로 학습하느냐. Rollout이 끝나면 그 trajectory의 reward가 확정됩니다. Critic의 예측 V가 실제 return R에 가까워지도록, 둘의 차이의 제곱을 줄입니다. 단순한 regression입니다.\n\n[Bottom left] 학습 전에는 pretraining으로 초기화합니다. 처음부터 value가 엉망이면 advantage도 엉망이 되어 policy 학습이 무너지기 때문입니다.\n\n[Bottom middle] 학습 중에는 매 step, policy와 같은 batch로 함께 update합니다. SAO는 policy를 한 번 update할 때 critic을 두 번 update합니다.\n\n[Bottom right] 학습이 끝나면 critic은 쓰지 않습니다. 배포하는 것은 policy뿐입니다.");
  takeaway(s, "Rollout이 끝나 reward가 확정되면, critic의 예측이 그 값에 가까워지도록 update함. Policy와 같은 batch로, 같은 step에 함께 학습함.");
  card(s, MX, 1.3, CW, 1.0);
  label(s, "VALUE LOSS", MX + 0.22, 1.38, 3);
  EQ(s, "vloss", MX + 0.22, 1.62, 4.2, 0.62, 18, "left");
  LIST(s, ["V: 그 token 위치에서 critic이 예측한 value", "R: 그 trajectory가 실제로 받은 reward"], MX + 4.9, 1.5, 4.0, 0.65, 11);
  const cols = [
    ["학습 전", "Pretraining", "미리 학습해 초기화함. Value가 부정확하면 advantage도 부정확해짐."],
    ["학습 중", "매 step update", "Policy와 같은 batch로 함께 학습함. SAO는 policy 1번에 critic 2번 (K = 2)."],
    ["학습 후", "사용하지 않음", "배포하는 것은 policy뿐임."],
  ];
  const w = (CW - 0.4) / 3;
  cols.forEach(([k, v, d], i) => {
    const x = MX + i * (w + 0.2);
    card(s, x, 2.5, w, 1.75);
    label(s, k, x + 0.22, 2.6, w - 0.44);
    T(s, v, x + 0.22, 2.9, w - 0.44, 0.34, { fontSize: 14, bold: true, valign: "middle" });
    T(s, d, x + 0.22, 3.35, w - 0.44, 0.8, { fontSize: 11 });
  });
}
{
  const s = slide("Intro", "BACKGROUND: ADVANTAGE", "Advantage: 그 token 이후 전망이 좋아졌는가",
    "Advantage를 직관적으로 보겠습니다.\n\nCritic은 매 token 위치에서 '이대로 가면 성공할 것 같은 정도'를 예측합니다. 어떤 token을 생성한 뒤 이 값이 올랐다면 그 token은 좋은 선택이었고, 떨어졌다면 나쁜 선택이었습니다. 이 변화량이 advantage입니다.\n\n[Table] 예를 들어 tool call이 제대로 맞아서 value가 0.60에서 0.75로 올랐다면 advantage는 양수이고, 그 token들의 확률을 높입니다. 반대로 잘 가다가 오타 하나로 0.90에서 0.10으로 떨어졌다면 advantage는 크게 음수이고, 바로 그 token의 확률을 낮춥니다.\n\n중요한 점은, 최종 결과가 실패여도 앞에서 잘한 token은 벌을 받지 않는다는 것입니다. 최종 reward 하나로 trajectory 전체를 평가하는 방식과의 차이입니다.\n\n숫자는 설명을 위한 예시입니다.");
  takeaway(s, "Critic의 value가 token 전후로 얼마나 변했는지가 advantage임. 올랐으면 좋은 token, 떨어졌으면 나쁜 token임.");
  table(s, ["상황 (예시)", "Value 변화", "Advantage", "Policy update"], [
    ["Tool call이 맞음", "0.60 → 0.75", "양수", "그 token의 확률을 높임"],
    ["영향이 없는 token", "0.60 → 0.60", "0에 가까움", "거의 변화 없음"],
    ["오타 하나로 실패", "0.90 → 0.10", "크게 음수", "그 token의 확률을 낮춤"],
  ], MX, 1.35, CW, [2.6, 2.0, 1.9, 2.6], { rowH: 0.46, name: "advantage-example" });
  LIST(s, ["최종 결과가 실패여도, 앞에서 잘한 token은 벌을 받지 않음", "최종 reward 하나로 trajectory 전체를 평가하는 방식과의 차이임"], MX + 0.1, 3.45, CW - 0.2, 0.6, 12);
  T(s, "숫자는 설명을 위한 예시임. 실제 계산은 GAE로 여러 token의 변화를 합침.", MX + 0.1, 4.2, CW - 0.2, 0.25, { fontSize: 10, noBullet: true });
}
{
  const s = slide("Intro", "BACKGROUND: PPO", "PPO: advantage가 큰 token을, old policy에서 멀어지지 않게",
    "PPO를 간단히 복습하겠습니다.\n\n[Top] 먼저 advantage입니다. 그 token이 평균적인 기대보다 얼마나 좋았는지를 나타냅니다. 양수이면 그 token의 확률을 높이고, 음수이면 낮춥니다. PPO는 value model, 즉 critic을 따로 학습하고 GAE로 advantage를 구합니다.\n\n[Middle] 다음은 importance ratio입니다. Rollout data는 update 전의 old policy가 만들었는데, 그 data로 현재 policy를 학습하므로 보정이 필요합니다. 현재 policy가 그 token에 준 확률을 old policy가 준 확률로 나눈 값이고, 1이면 두 policy가 같다는 뜻입니다.\n\n[Bottom] PPO는 이 둘을 곱한 값을 최대화합니다. 다만 ratio가 1에서 너무 멀어지면 clip합니다. 한 번에 너무 크게 update하지 않기 위해서입니다.");
  const rows = [
    ["1. ADVANTAGE (GAE)", "gae", "그 token이 기대보다 얼마나 좋았는지를 나타냄. Critic의 value로 계산함."],
    ["2. IMPORTANCE RATIO", "ratio", "현재 policy와 old policy의 확률 비. 1이면 두 policy가 같음."],
    ["3. CLIPPED OBJECTIVE", "clip", "둘을 곱해 최대화함. Ratio가 1에서 ε 이상 벗어나면 clip함."],
  ];
  rows.forEach(([k, f, d], i) => {
    const y = 1.3 + i * 1.07;
    card(s, MX, y, CW, 0.97);
    label(s, k, MX + 0.22, y + 0.08, 3);
    EQ(s, f, MX + 0.22, y + 0.3, 5.1, 0.6, 16, "left");
    T(s, d, MX + 5.55, y + 0.14, 3.4, 0.62, { fontSize: 11, valign: "middle" });
  });
  takeaway(s, "Advantage가 양수인 token의 확률은 높이고, 음수인 token의 확률은 낮춤. Old policy가 만든 rollout을 쓰므로 importance ratio로 보정하고, ratio는 clip함.", null, 4.35);
}
{
  const s = slide("Intro", "BACKGROUND: PPO VS GRPO", "차이는 advantage를 구하는 방법임",
    "PPO와 GRPO는 같은 clipped objective를 씁니다. 차이는 advantage를 어떻게 구하느냐입니다.\n\n[Left] PPO는 value model로 구합니다. Rollout 하나만 있어도 되지만, value model을 따로 학습해야 하고 memory가 약 두 배 듭니다.\n\n[Right] GRPO는 value model을 없앴습니다. 대신 같은 prompt에서 rollout을 여러 개 뽑고, 그 group의 평균 reward와 비교합니다. 그래서 group이 꼭 필요합니다.\n\n이 group이 asynchronous 학습에서 문제가 됩니다.");
  card(s, MX, 1.3, CW, 0.78);
  label(s, "공통: CLIPPED OBJECTIVE", MX + 0.22, 1.36, 4);
  EQ(s, "clip", MX + 0.22, 1.6, 4.6, 0.42, 14, "left");
  T(s, "두 방법 모두 이 식을 최대화함. 다른 것은 advantage를 구하는 식뿐임.", MX + 5.1, 1.42, 3.8, 0.55, { fontSize: 11, valign: "middle" });
  const w = (CW - 0.2) / 2;
  const cols = [
    ["PPO의 ADVANTAGE", "adv_ppo", ["Token마다 다른 값", "Critic(value model)이 필요함", "Rollout 1개로 계산할 수 있음"]],
    ["GRPO의 ADVANTAGE", "adv_grpo", ["Trajectory i의 모든 token에 같은 값", "Critic이 필요 없음", "같은 prompt의 rollout G개가 필요함 (실험: 8개)"]],
  ];
  cols.forEach(([k, e, ls], i) => {
    const x = MX + i * (w + 0.2);
    card(s, x, 2.22, w, 1.95);
    label(s, k, x + 0.22, 2.3, w - 0.44);
    EQ(s, e, x + 0.22, 2.58, w - 0.44, 0.62, 14, "left");
    LIST(s, ls, x + 0.22, 3.32, w - 0.44, 0.8, 11);
  });
  T(s, "GRPO 예: 8개 중 2개 성공이면 성공한 trajectory의 모든 token은 약 +1.73, 실패한 쪽은 약 −0.58 (GRPO 식은 원 논문 기준)", MX + 0.1, 4.25, CW - 0.2, 0.25, { fontSize: 10, noBullet: true });
  takeaway(s, "두 방법은 같은 clipped objective를 쓰고, advantage를 구하는 방법만 다름. GRPO는 value model을 없앤 대신 rollout group이 필요함.", null, 4.15);
}
// 2 ─ Problem
{
  const s = slide("Intro", "BACKGROUND: ASYNCHRONOUS RL", "Asynchronous RL: rollout과 update를 동시에 돌림",
    "문제로 들어가기 전에 asynchronous가 무엇인지부터 보겠습니다.\n\n[Left] 기존 방식은 synchronous입니다. Policy가 batch 전체의 rollout을 생성하고, 다 모이면 그때 update합니다. 그리고 다시 rollout을 생성합니다. 문제는 agent task에서 rollout 길이가 제각각이라는 점입니다. 짧은 rollout은 금방 끝나는데 가장 긴 rollout을 기다려야 해서, 그동안 GPU가 쉽니다.\n\n[Right] Asynchronous는 rollout 생성과 update를 분리해서 동시에 돌립니다. Rollout은 끝나는 대로 학습에 들어가고, 빈 자리에서는 바로 다음 rollout을 시작합니다. GPU가 쉬지 않습니다.\n\n그림에서 파란 칸이 update이고, v1, v2는 update된 policy의 버전입니다. 동시에 돌고 있는 rollout은 batch 크기보다 훨씬 많고, 먼저 끝난 것부터 batch 크기만큼 모일 때마다 update가 한 번 일어납니다.\n\n대신 대가가 있습니다. 맨 아래의 긴 rollout을 보시면, v0으로 생성을 시작했는데 끝났을 때는 policy가 이미 v5입니다. 긴 rollout 하나가 진행되는 동안 policy는 이미 여러 번 update됩니다. 즉 rollout을 만든 policy와 지금 학습 중인 policy가 달라집니다. 이것이 policy lag이고, off-policy의 원인입니다. 다음 두 장에서 이 문제를 자세히 봅니다.");
  takeaway(s, "Synchronous는 batch의 rollout이 다 모여야 update하고, asynchronous는 먼저 끝난 rollout부터 모아 update함. Asynchronous는 GPU를 쉬지 않게 쓰지만, rollout을 만든 policy와 학습 중인 policy가 달라짐.",
    "이 차이를 policy lag이라 하며, off-policy의 원인이 됨.", 4.25);
  const cwid = 4.45, bh = 0.18, bg = 0.08, top = 1.72;
  [["SYNCHRONOUS", MX], ["ASYNCHRONOUS", MX + 4.65]].forEach(([lab, x], side) => {
    card(s, x, 1.3, cwid, 2.8);
    label(s, lab, x + 0.22, 1.38, 3);
    const lx = x + 0.22, bx = x + 0.95;
    T(s, "Rollout", lx, top, 0.7, 3 * bh + 2 * bg, { fontSize: 10, valign: "middle", noBullet: true });
    T(s, "Update", lx, top + 0.92, 0.7, 0.22, { fontSize: 10, valign: "middle", noBullet: true });
    if (side === 0) {
      const L = [0.9, 1.5, 2.3], mx = 2.3;
      L.forEach((l, i) => {
        const y = top + i * (bh + bg);
        s.addShape(pres.shapes.RECTANGLE, { x: bx, y, w: l, h: bh, fill: { color: C.accent3 }, line: { type: "none" }, objectName: "rollout" });
        if (l < mx) s.addShape(pres.shapes.RECTANGLE, { x: bx + l, y, w: mx - l, h: bh, fill: { color: WHITE }, line: { color: HAIR, width: 0.5, dashType: "dash" }, objectName: "idle" });
      });
      T(s, "대기", bx + 0.9, top, mx - 0.9, bh, { fontSize: 9, align: "center", valign: "middle", noBullet: true });
      s.addShape(pres.shapes.RECTANGLE, { x: bx + mx + 0.08, y: top + 0.92, w: 0.75, h: 0.22, fill: { color: BLUE }, line: { type: "none" }, objectName: "update" });
      T(s, "v1", bx + mx + 0.08, top + 0.92, 0.75, 0.22, { fontSize: 8.5, bold: true, color: WHITE, align: "center", valign: "middle", noBullet: true });
      s.addShape(pres.shapes.LINE, { x: bx + mx + 0.04, y: top - 0.06, w: 0, h: 1.24, line: { color: H.accent2, width: 1, dashType: "dash" } });
      LIST(s, ["모든 rollout을 v0으로 생성하고, 다 모인 뒤 update함", "가장 긴 rollout을 기다리는 동안 GPU가 쉼"], lx, 3.15, cwid - 0.44, 0.8, 11.5);
    } else {
      const rows = [[[0, 0.9], [0.95, 0.8], [1.8, 1.4]], [[0, 1.5], [1.55, 1.0], [2.6, 0.6]], [[0, 3.2]]];
      rows.forEach((segs, i) => segs.forEach(([o, l]) => {
        s.addShape(pres.shapes.RECTANGLE, { x: bx + o, y: top + i * (bh + bg), w: l, h: bh, fill: { color: i === 2 ? "7D8792" : C.accent3 }, line: { type: "none" }, objectName: "rollout" });
      }));
      [0.55, 1.1, 1.65, 2.2, 2.75].forEach((o, k) => {
        s.addShape(pres.shapes.RECTANGLE, { x: bx + o, y: top + 0.92, w: 0.3, h: 0.22, fill: { color: BLUE }, line: { type: "none" }, objectName: "update" });
        T(s, "v" + (k + 1), bx + o, top + 0.92, 0.3, 0.22, { fontSize: 8.5, bold: true, color: WHITE, align: "center", valign: "middle", noBullet: true });
      });
      T(s, "v0으로 생성을 시작한 긴 rollout", bx + 0.08, top + 2 * (bh + bg), 3.0, bh, { fontSize: 8.5, bold: true, color: WHITE, valign: "middle", noBullet: true });
      LIST(s, ["먼저 끝난 rollout이 batch만큼 모일 때마다 update함 (v1, v2, …)", "긴 rollout은 v0으로 시작했지만 v5가 된 뒤에야 학습에 쓰임"], lx, 3.15, cwid - 0.44, 0.8, 11.5);
    }
  });
}
{
  const s = slide("Intro", "PROBLEM", "GRPO는 asynchronous RL과 맞지 않음",
    "[Left] GRPO는 prompt 하나에 rollout 여러 개를 뽑고, group 평균으로 advantage를 구합니다. 그래서 group에서 가장 느린 rollout이 끝나야 학습에 들어갑니다. Agent task는 rollout 길이가 제각각이라 이 대기가 깁니다. 기다리는 동안 policy는 이미 갱신되어 off-policy가 커집니다.\n\n[Right] SAO는 prompt당 rollout을 하나만 뽑습니다. Batch가 차야 update하는 것은 같지만, 어떤 rollout이든 먼저 끝난 것부터 batch에 채웁니다. 느린 rollout은 기다리지 않고 다음 batch에 들어갑니다. GRPO는 같은 prompt의 rollout 8개가 모두 있어야 advantage를 계산할 수 있어서, 먼저 끝난 7개가 가장 느린 1개를 기다려야 합니다.\n\n[Bottom] 실제로 표준 GRPO는 약 160 step에서 붕괴했습니다. 그래서 질문은, group 없이 rollout 하나로 안정적으로 학습할 수 있느냐입니다.");
  const L = [0.95, 1.6, 2.7, 2.0], maxL = 2.7, bh = 0.2, bg = 0.1;
  [["GRPO: GROUP-WISE SAMPLING", MX, false], ["SAO: SINGLE ROLLOUT", MX + 4.65, true]].forEach(([lab, x, sao]) => {
    label(s, lab, x + 0.1, 1.28, 4.2);
    card(s, x, 1.55, 4.45, 2.4);
    L.forEach((l, i) => {
      const y = 1.78 + i * (bh + bg), bx = x + 0.25;
      s.addShape(pres.shapes.RECTANGLE, { x: bx, y, w: l, h: bh, fill: { color: sao ? BLUE : C.accent3 }, line: { type: "none" }, objectName: "rollout" });
      if (sao) s.addShape(pres.shapes.ISOSCELES_TRIANGLE, { x: bx + l + 0.06, y: y + 0.03, w: 0.14, h: 0.14, fill: { color: BLUE }, line: { type: "none" }, rotate: 90, objectName: "feed" });
      else if (l < maxL) s.addShape(pres.shapes.RECTANGLE, { x: bx + l, y, w: maxL - l, h: bh, fill: { color: WHITE }, line: { color: HAIR, width: 0.5, dashType: "dash" }, objectName: "wait" });
    });
    if (!sao) {
      s.addShape(pres.shapes.LINE, { x: x + 0.25 + maxL + 0.07, y: 1.7, w: 0, h: 1.28, line: { color: H.accent2, width: 1, dashType: "dash" } });
      T(s, "학습 시작", x + 0.25 + maxL + 0.15, 1.78, 1.2, 0.22, { fontSize: 10, bold: true, color: WARN, valign: "middle" });
    }
    T(s, sao ? "먼저 끝난 rollout부터 batch에 채움. 특정 rollout을 기다리지 않음." : "같은 prompt의 rollout이 다 끝나야 batch에 넣을 수 있음.", x + 0.25, 3.2, 3.95, 0.6, { fontSize: 12 });
  });
  takeaway(s, "둘 다 batch가 차야 update하지만, GRPO는 같은 prompt의 rollout이 모두 끝나야 batch에 넣을 수 있음. 기다리는 동안 policy가 갱신되어 off-policy가 커지고, 약 160 step에서 붕괴함.", null, 4.15);
  T(s, "Question: group 없이 rollout 1개로 안정적으로 학습할 수 있는가?", MX + 0.1, 4.12, CW - 0.2, 0.3, { fontSize: 13, bold: true, valign: "middle" });
}

// 3 ─ Method overview
{
  const s = slide("Intro", "PROBLEM: POLICY LAG", "Asynchronous에서는 old policy를 알 수 없음",
    "두 번째 문제는 policy lag입니다.\n\n[Top] Rollout과 training을 분리한 PPO에는 policy가 세 개 있습니다. 학습 중인 현재 policy, update 직전의 old policy, 그리고 rollout을 실제로 생성한 rollout policy입니다.\n\n[Middle] 그래서 importance ratio도 두 부분으로 나뉩니다. 앞부분은 old policy 대비 보정이고, 뒷부분은 training과 rollout 사이의 mismatch 보정입니다.\n\n[Bottom] 그런데 asynchronous에서는 trajectory 하나를 만드는 동안 rollout model이 여러 번 update됩니다. 정확한 old policy 확률을 구하려면 checkpoint 이력을 모두 보관해야 하는데, 현실적으로 불가능합니다.\n\nSAO는 old policy를 아예 빼 버립니다.");
  const w = (CW - 0.4) / 3;
  [["pi_theta", "Current policy", "지금 학습 중인 policy"], ["pi_old", "Old policy", "Update 직전의 policy"], ["pi_roll", "Rollout policy", "Rollout을 실제로 생성한 policy"]].forEach(([p, k, d], i) => {
    const x = MX + i * (w + 0.2);
    card(s, x, 1.3, w, 0.8, i === 1 ? TINT : CARD);
    EQ(s, p, x + 0.2, 1.36, 0.9, 0.68, 18, "left");
    T(s, k, x + 1.15, 1.4, w - 1.3, 0.28, { fontSize: 12, bold: true, valign: "middle" });
    T(s, d, x + 1.15, 1.7, w - 1.3, 0.28, { fontSize: 10, valign: "middle", noBullet: true });
  });
  const lw = 5.3, rw = CW - lw - 0.2, cy = 2.3, ch = 1.7;
  card(s, MX, cy, lw, ch);
  label(s, "기존 방식: RATIO 2개를 따로 씀", MX + 0.22, cy + 0.08, lw - 0.44);
  [["r_ppo", "PPO의 clip에 씀", "Old policy에서 얼마나 달라졌는지"], ["r_mis", "보정 weight로 씀", "학습과 rollout 사이의 차이"]].forEach(([e, h, d], k) => {
    const y = cy + 0.42 + k * 0.6;
    T(s, k === 0 ? "①" : "②", MX + 0.22, y, 0.3, 0.5, { fontSize: 13, bold: true, color: BLUE, valign: "middle" });
    EQ(s, e, MX + 0.55, y, 1.5, 0.5, 15, "left");
    T(s, h, MX + 2.2, y, 3.0, 0.25, { fontSize: 11, bold: true, valign: "middle", noBullet: true });
    T(s, d, MX + 2.2, y + 0.25, 3.0, 0.25, { fontSize: 10, valign: "middle", noBullet: true });
  });
  const rx = MX + lw + 0.2;
  card(s, rx, cy, rw, ch, TINT);
  label(s, "SAO: RATIO 1개", rx + 0.22, cy + 0.08, rw - 0.44);
  EQ(s, "r_dis", rx + 0.22, cy + 0.42, rw - 0.44, 0.5, 16, "left");
  T(s, "기록해 둔 log-prob으로 바로 계산함", rx + 0.22, cy + 1.02, rw - 0.44, 0.25, { fontSize: 11, bold: true, valign: "middle", noBullet: true });
  T(s, "Old policy가 필요 없음", rx + 0.22, cy + 1.27, rw - 0.44, 0.25, { fontSize: 10, valign: "middle", noBullet: true });
  LIST(s, ["①과 ②를 곱하면 SAO의 ratio와 같은 값임. 차이는 old policy를 거쳐 둘로 나눠 쓰느냐임", "기존 방식은 ①, ② 모두 old policy의 확률이 필요한데, rollout 도중 model이 여러 번 바뀌어 정확히 구할 수 없음"], MX + 0.1, 4.12, CW - 0.2, 0.5, 10.5);
  takeaway(s, "기존 방식은 ratio를 둘로 나눠 쓰는데, 둘 다 old policy가 필요함. SAO는 old policy를 빼고 ratio 하나로 합침.");
}
pres.addSection({ title: "Method" });
{
  const s = slide("Method", "METHOD", "SAO: 세 가지 설계",
    "SAO는 세 부분으로 되어 있습니다.\n\n[Left] 첫째, DIS입니다. Rollout log-prob을 직접 써서 importance sampling을 하고, trust region 밖의 token은 masking합니다.\n\n[Middle] 둘째, single rollout입니다. Group을 없애면 variance가 커지므로 value model 학습을 강화합니다.\n\n[Right] 셋째, Skip-Observation GAE입니다. 환경이 돌려준 observation token은 건너뛰고 advantage를 구합니다.\n\n하나씩 보겠습니다.");
  const cols = [
    ["1", "DIS",
      ["Rollout 도중 policy가 여러 번 update되어 old policy를 알 수 없음"],
      ["Rollout 때 기록한 log-prob으로 ratio를 계산함", "Trust region 밖의 token은 gradient에서 제외함"]],
    ["2", "Single rollout",
      ["Group을 기다리면 off-policy가 커짐", "Rollout 1개만 쓰면 variance가 커짐"],
      ["Prompt당 rollout 1개만 씀", "Critic 학습을 강화해 variance를 줄임"]],
    ["3", "Skip-Observation GAE",
      ["Observation은 model이 생성하지 않아, 그 경계의 value 차이는 noise임"],
      ["Action의 끝 token과 다음 action의 첫 token을 직접 이음", "Advantage를 token 단위로 계산함"]],
  ];
  const w = (CW - 0.4) / 3;
  cols.forEach(([n, h, prob, how], i) => {
    const x = MX + i * (w + 0.2), tw = w - 0.44;
    card(s, x, 1.3, w, 3.0);
    T(s, n, x + 0.22, 1.4, 0.32, 0.38, { fontSize: 20, bold: true, color: BLUE, valign: "middle" });
    T(s, h, x + 0.55, 1.4, tw - 0.33, 0.38, { fontSize: 14, bold: true, valign: "middle" });
    label(s, "문제", x + 0.22, 1.95, tw);
    LIST(s, prob, x + 0.22, 2.2, tw, 0.75, 11);
    label(s, "해결 방법", x + 0.22, 3.02, tw);
    LIST(s, how, x + 0.22, 3.27, tw, 0.95, 11);
  });
  takeaway(s, "PPO의 value model로 돌아가되, asynchronous와 multi-turn에 맞게 세 군데를 고침. 각각 policy lag, group 대기, observation token에 대응함.");
}

// 4 ─ DIS
{
  const s = slide("Method", "METHOD 1: DIS", "Trust region 밖의 token은 학습에서 뺌",
    "[Top] 먼저 용어입니다. Rollout policy와 현재 policy는 다른 model이 아니라, 같은 model의 서로 다른 시점입니다. Rollout policy는 그 token을 생성했을 때의 weight이고, 현재 policy는 지금 학습 중인 weight입니다. Asynchronous에서는 token을 생성한 뒤에도 다른 rollout으로 update가 계속되기 때문에, 그 rollout이 학습에 쓰일 때는 weight가 이미 달라져 있습니다. Importance ratio는 그 token의 확률이 그 사이 몇 배가 되었는지를 나타냅니다.\n\nAsynchronous 학습에서는 trajectory 하나를 만드는 동안 rollout model이 여러 번 바뀝니다. 그래서 old policy의 확률을 정확히 알 수 없습니다. SAO는 old policy를 아예 빼고, rollout engine이 남긴 log-prob과 현재 policy의 log-prob만으로 ratio를 구합니다.\n\n[Middle] 이 ratio가 구간 안에 있으면 그대로 쓰고, 밖이면 gradient에서 완전히 뺍니다. 표준 PPO clipping은 advantage 부호에 따라 한쪽만 clip하지만, DIS는 양쪽 모두 masking합니다.\n\n[Bottom] 약간의 off-policy bias를 받아들이는 대신, checkpoint 이력을 추적하지 않고도 안정적으로 학습합니다.");
  card(s, MX, 1.35, CW, 0.85);
  label(s, "IMPORTANCE RATIO", MX + 0.25, 1.43, 4);
  EQ(s, "dis", MX + 0.25, 1.66, 5.0, 0.5, 18, "left");
  LIST(s, ["앞: 지금 학습 중인 policy가 그 token에 주는 log-prob", "뒤: 생성 당시 policy가 준 log-prob (기록해 둔 값)"], MX + 5.5, 1.5, 3.45, 0.6, 10);
  const ax0 = MX, ax1 = MX + CW, lo = 2.6, one = 3.5, hi = 7.2, y0 = 2.5, y1 = 3.15;
  card(s, ax0, y0, lo - ax0, y1 - y0, CARD, "mask-low");
  card(s, lo, y0, hi - lo, y1 - y0, TINT, "trust-region");
  card(s, hi, y0, ax1 - hi, y1 - y0, CARD, "mask-high");
  T(s, "Masking", ax0, y0, lo - ax0, y1 - y0, { fontSize: 12, color: MUTED, align: "center", valign: "middle" });
  T(s, "Gradient에 반영", lo, y0, hi - lo, y1 - y0, { fontSize: 13, bold: true, color: BLUE, align: "center", valign: "middle" });
  T(s, "Masking", hi, y0, ax1 - hi, y1 - y0, { fontSize: 12, color: MUTED, align: "center", valign: "middle" });
  s.addShape(pres.shapes.LINE, { x: ax0, y: y1, w: CW, h: 0, line: { color: H.dk1, width: 1 } });
  [[lo, "tick_lo"], [one, "tick_one"], [hi, "tick_hi"]].forEach(([x, t]) => {
    s.addShape(pres.shapes.LINE, { x, y: y1, w: 0, h: 0.08, line: { color: H.dk1, width: 1 } });
    EQ(s, t, x - 0.6, y1 + 0.12, 1.2, 0.28, 13);
  });
  EQ(s, "axis_r", ax1 - 0.8, y1 + 0.12, 0.8, 0.28, 13, "right");
  LIST(s, ["두 policy는 같은 model의 서로 다른 시점임. Token을 생성한 뒤에도 update가 계속되어 weight가 달라짐", "Ratio는 그 token의 확률이 생성 이후 몇 배가 되었는지임. 1이면 변화 없음, 1에서 멀수록 policy가 많이 달라진 것"], MX + 0.1, 3.7, CW - 0.2, 0.5, 11);
  takeaway(s, "Old policy를 빼고, rollout log-prob으로 importance ratio를 직접 계산함. Trust region 밖의 token은 gradient에서 제외함.",
    "표준 PPO clipping은 advantage 부호에 따라 한쪽만 clip함.", 4.32);
}

{
  const s = slide("Method", "METHOD 1: DIS", "PPO clipping과 달리 양쪽 모두 masking함",
    "PPO clipping과 나란히 놓고 보겠습니다.\n\n첫째, ratio의 분모가 다릅니다. PPO는 old policy, DIS는 rollout policy입니다. Rollout engine이 남긴 log-prob을 그대로 쓰므로 old policy를 다시 계산할 필요가 없습니다.\n\n둘째, 대상 token이 다릅니다. PPO는 advantage가 양수인데 ratio가 너무 크거나, 음수인데 너무 작을 때만 clip합니다. DIS는 advantage 부호와 상관없이 구간 밖이면 모두 대상입니다.\n\n셋째, 처리가 다릅니다. PPO는 clip하지만, DIS는 gradient 계산에서 완전히 뺍니다.\n\n더 공격적으로 걸러내는 방식인데, 이것이 asynchronous에서 더 안정적이었습니다.");
  {
    const cw = [1.6, 4.3, 3.2], rh = 0.5, y0 = 1.35, xs = [MX, MX + 1.6, MX + 5.9];
    const rowsG = [["Ratio", { eq: "r_ppo" }, { eq: "r_dis" }], ["대상 token", { eq: "cond_ppo" }, "구간 밖의 모든 token"], ["처리", "Clip", "Gradient에서 제외"], ["필요한 policy", { eq: "pol_ppo" }, { eq: "pol_dis" }]];
    s.addShape(pres.shapes.LINE, { x: MX, y: y0, w: CW, h: 0, line: { color: H.dk1, width: 1 } });
    ["", "PPO clipping", "DIS"].forEach((hd, c) => T(s, hd, xs[c] + 0.08, y0, cw[c] - 0.16, 0.4, { bold: true, align: c ? "center" : "left", valign: "middle" }));
    s.addShape(pres.shapes.LINE, { x: MX, y: y0 + 0.4, w: CW, h: 0, line: { color: H.dk1, width: 1 } });
    rowsG.forEach((r, ri) => {
      const y = y0 + 0.4 + ri * rh;
      r.forEach((c, ci) => {
        if (typeof c === "string") T(s, c, xs[ci] + 0.08, y, cw[ci] - 0.16, rh, { bold: ci === 2, color: ci === 2 ? BLUE : INK, align: ci ? "center" : "left", valign: "middle" });
        else EQ(s, c.eq, xs[ci] + 0.08, y + 0.06, cw[ci] - 0.16, rh - 0.12, 15);
      });
      s.addShape(pres.shapes.LINE, { x: MX, y: y + rh, w: CW, h: 0, line: ri === 3 ? { color: H.dk1, width: 1 } : { color: H.accent5, width: 0.5 } });
    });
  }
  takeaway(s, "PPO는 advantage 부호에 따라 한쪽만 clip하고, DIS는 양쪽 모두 masking함. 약간의 off-policy bias를 받아들이고 안정성을 얻음.",
    "Clip 범위 (ε low, ε high) 설정: math reasoning (0.3, 5.0)  /  coding (0.8, 3.0)", 4.0);
}
// 5 ─ Value model
{
  const s = slide("Method", "METHOD 2: SINGLE ROLLOUT", "Rollout 1개의 variance는 value model로 줄임",
    "Rollout을 하나만 쓰면 REINFORCE처럼 gradient의 variance가 커집니다. 이를 줄이려면 value model이 좋아야 합니다. 논문은 세 가지를 제안합니다.\n\n[Left] Value model을 policy보다 자주 update합니다. Policy 한 번에 value model 두 번입니다.\n\n[Middle] Attention을 freeze합니다. Value model의 gradient norm이 불안정했는데, 원인이 attention layer였습니다. 그래서 MoE layer만 학습합니다.\n\n[Right] Value pretraining 데이터를 늘립니다. 초기 value가 부정확하면 학습 초반부터 무너지기 때문입니다.");
  const cols = [
    ["Faster value update", "K = 2", ["Value가 부정확하면 advantage가 noise가 되어 policy update를 망침", "Critic이 빠르게 변하는 policy를 따라가야 함"], "Policy update 1번마다 critic을 2번 update함"],
    ["Frozen attention", "MoE only", ["Critic의 gradient norm이 policy보다 훨씬 컸음", "원인은 attention layer였고, MoE layer는 안정적이었음"], "Attention은 freeze하고 MoE layer만 학습함"],
    ["Value pretraining", "Scale up", ["학습 초기에 value가 부정확한 cold start가 큰 병목이었음"], "Value pretraining 데이터를 크게 늘림"],
  ];
  const w = (CW - 0.4) / 3;
  cols.forEach(([h, big, why, how], i) => {
    const x = MX + i * (w + 0.2), tw = w - 0.44;
    card(s, x, 1.3, w, 3.05);
    T(s, h, x + 0.22, 1.4, tw, 0.28, { fontSize: 12.5, bold: true, valign: "middle" });
    T(s, big, x + 0.22, 1.7, tw, 0.48, { fontSize: 24, bold: true, color: BLUE, valign: "middle" });
    label(s, "이유", x + 0.22, 2.3, tw);
    LIST(s, why, x + 0.22, 2.54, tw, 0.95, 10.5);
    label(s, "방법", x + 0.22, 3.55, tw);
    T(s, how, x + 0.22, 3.78, tw, 0.45, { fontSize: 10.5, noBullet: true });
  });
  takeaway(s, "Rollout을 1개만 쓰면 gradient의 variance가 커짐. Value model이 정확해야 하므로 세 가지 설계를 더함.", "각 설계의 근거가 되는 측정 결과는 다음 장 (논문 Figure 4).", 4.42);
}

{
  const s = slide("Method", "METHOD 2: TRAINING DYNAMICS", "Value model은 더 정확하고 안정적임",
    "앞의 설계가 실제 학습에서 어떤 효과를 내는지 보여 주는 논문 Figure 4입니다.\n\n[Left] Explained variance는 value model의 예측이 실제 return을 얼마나 설명하는지입니다. Value model을 두 번씩 update하는 SAO가 약 400 step 이후 뚜렷이 높습니다.\n\n[Middle] Critic의 gradient norm입니다. Attention을 freeze한 SAO가 훨씬 낮고 매끄럽습니다.\n\n[Right] Token 단위 clip ratio입니다. DIS가 없는 VAPO는 거의 0입니다. 발산하는 token을 걸러내지 못하고 약 90 step에서 붕괴합니다.");
  const iw = 8.0, ih = iw * 441 / 1695, ix = MX + (CW - iw) / 2;
  s.addImage({ path: P + "fig4.png", x: ix, y: 1.25, w: iw, h: ih, altText: "Explained variance, critic gradient norm, clip ratio의 training step별 추이", objectName: "fig4" });
  [["Faster value update", "Explained variance가 더 높음"], ["Frozen attention", "Critic gradient norm이 낮고 매끄러움"], ["DIS", "VAPO는 clip을 거의 못 해 약 90 step에서 붕괴"]].forEach(([h, d], i) => {
    const x = ix + i * (iw / 3);
    T(s, h, x + 0.3, 3.42, iw / 3 - 0.4, 0.26, { fontSize: 12, bold: true, color: BLUE, valign: "middle" });
    T(s, d, x + 0.3, 3.69, iw / 3 - 0.4, 0.42, { fontSize: 10.5, color: INK });
  });
  takeaway(s, "Value model을 2번씩 update하면 explained variance가 높아짐. Attention을 freeze하면 critic의 gradient norm이 낮고 매끄러움.", "출처: 논문 Figure 4.", 4.3);
}
// 6 ─ Skip-Observation GAE
{
  const s = slide("Method", "METHOD 3: SKIP-OBSERVATION GAE", "Observation은 건너뛰고 action끼리 이음",
    "[Diagram] Agent trajectory는 action과 observation이 번갈아 나옵니다. Action은 model이 생성한 token이고, observation은 환경이 돌려준 token입니다.\n\n표준 GAE는 인접한 token끼리 value 차이를 구합니다. 그런데 observation은 model이 만든 것이 아니어서, 이 경계에서 value 차이를 구하면 noise가 됩니다.\n\nSAO는 observation 구간을 건너뜁니다. Action i의 마지막 token과 action i+1의 첫 token을 직접 이어 TD error를 구합니다.\n\n[Bottom] Step 단위로 value를 구하는 방식도 비교했는데, token 단위가 더 좋았습니다.");
  const tw = 0.6, th = 0.48, sy = 2.35, g = 0.1, ow = 3.7, sx = MX + (CW - (8 * tw + 2 * g + ow)) / 2;
  for (let i = 0; i < 4; i++) card(s, sx + i * tw, sy, tw - 0.04, th, BLUE, "action-token");
  EQ(s, "tok_aN", sx + 3 * tw + 0.04, sy, tw - 0.12, th, 15);
  const ox = sx + 4 * tw + g;
  s.addShape(pres.shapes.RECTANGLE, { x: ox, y: sy, w: ow, h: th, fill: { color: CARD }, line: { color: HAIR, width: 0.75, dashType: "dash" }, objectName: "observation" });
  T(s, "Observation  (환경 출력, 건너뜀)", ox, sy, ow, th, { fontSize: 12, color: MUTED, align: "center", valign: "middle" });
  const bx = ox + ow + g;
  for (let i = 0; i < 4; i++) card(s, bx + i * tw, sy, tw - 0.04, th, BLUE, "action-token");
  EQ(s, "tok_a0", bx + 0.04, sy, tw - 0.12, th, 15);
  const x1 = sx + 3 * tw + (tw - 0.04) / 2, x2 = bx + (tw - 0.04) / 2, by = sy - 0.35;
  s.addShape(pres.shapes.LINE, { x: x1, y: by, w: 0, h: 0.35, line: { color: H.accent1, width: 1.5 } });
  s.addShape(pres.shapes.LINE, { x: x1, y: by, w: x2 - x1, h: 0, line: { color: H.accent1, width: 1.5 } });
  s.addShape(pres.shapes.LINE, { x: x2, y: by, w: 0, h: 0.33, line: { color: H.accent1, width: 1.5, endArrowType: "triangle" } });
  EQ(s, "delta", x1, by - 0.52, x2 - x1, 0.44, 20);
  T(s, "이번 action", sx, sy + th + 0.08, 4 * tw, 0.26, { fontSize: 11, align: "center", valign: "middle" });
  T(s, "다음 action", bx, sy + th + 0.08, 4 * tw, 0.26, { fontSize: 11, align: "center", valign: "middle" });
  takeaway(s, "Observation은 model이 생성하지 않으므로, 그 경계의 value 차이는 noise가 됨. Action의 마지막 token과 다음 action의 첫 token을 직접 이음.",
    "Step-level value보다 token-level이 높음: AIME2025 87.3 → 89.8, BeyondAIME 62.8 → 66.8 (400 step).", 3.85);
}

// 7 ─ Setup
{
  const s = slide("Method", "METHOD 3: SKIP-OBSERVATION GAE", "Step-level보다 token-level이 나음",
    "Turn, 즉 step 단위로 value를 구하면 variance가 줄지 않을까 하는 대안도 실험했습니다. Step 안의 token value를 평균하는 방식과, 마지막 token만 쓰는 방식입니다. 이 경우 step 안의 모든 token이 같은 advantage를 받습니다.\n\n결과는 token 단위가 가장 좋았습니다. 같은 400 step에서 AIME2025 기준 2.5 point 이상 높습니다.\n\n논문의 해석은, token 단위가 더 세밀한 signal을 주기 때문에 긴 reasoning 안에서 논리가 바뀌는 지점을 더 잘 잡는다는 것입니다.");
  table(s, ["Value / advantage 단위", "AIME2025", "BeyondAIME"], [
    ["Step-level (average)", "85.8", "60.5"],
    ["Step-level (last token)", "87.3", "62.8"],
    ["Token-level (SAO)", "89.8", "66.8"],
  ], MX, 1.4, 5.2, [2.6, 1.3, 1.3], { hl: 2, rowH: 0.4, name: "granularity" });
  LIST(s, ["Average: step 안 token value의 평균을 step의 value로 씀", "Last token: step의 마지막 token value만 씀", "두 경우 모두 step 안의 token은 같은 advantage를 받음"], MX + 0.1, 3.2, 5.1, 0.8, 11);
  s.addImage({ path: P + "fig6.png", x: MX + 5.55, y: 1.4, w: 3.55, h: 3.55 * 510 / 840, altText: "Token-level SAO와 step-level 두 방식의 training reward 곡선", objectName: "fig6" });
  T(s, "Training reward (논문 Figure 6)", MX + 5.55, 1.4 + 3.55 * 510 / 840 + 0.05, 3.55, 0.24, { fontSize: 10, align: "center", valign: "middle", noBullet: true });
  takeaway(s, "Step 안의 모든 token에 같은 advantage를 주는 방식과 비교함. 같은 400 step에서 accuracy와 training reward 모두 token-level이 더 높았음.", "Accuracy (%), 동일 400 step. 출처: 논문 Table 5, Figure 6.", 4.2);
}
pres.addSection({ title: "Experiments" });
{
  const s = slide("Experiments", "EXPERIMENTAL SETUP", "실험 설정",
    "[Top left] Base model은 Qwen3-30B-A3B-Thinking-2507입니다. 이하 줄여서 Qwen3-30B-A3B라고 부르겠습니다. 수학 추론에서는 GPT-OSS-120B가 만든 tool-integrated reasoning 데이터로 먼저 SFT를 하고, 그 model로 policy와 value model을 초기화합니다.\n\n[Top right] Batch size는 128로 맞췄습니다. SAO는 prompt 128개에 rollout 하나씩, GRPO는 prompt 16개에 rollout 8개씩입니다.\n\n[Bottom left] Benchmark는 수학 추론 네 개와 SWE-Bench Verified입니다. SWE-Bench는 OpenHands로 최대 300 turn입니다.\n\n[Bottom right] 비교 대상은 표준 GRPO와, 여기에 DIS를 붙인 GRPO입니다.");
  takeaway(s, "Qwen3-30B-A3B를 batch 128로 학습함. Math reasoning 4종과 SWE-Bench Verified로 평가함.");
  const cells = [
    ["Model", "Qwen3-30B-A3B-Thinking-2507", "수학 추론은 TIR 데이터로 SFT한 뒤 시작 (이하 Qwen3-30B-A3B로 표기)"],
    ["Batch", "128 rollouts", "SAO: 128 prompts × 1  /  GRPO: 16 prompts × 8"],
    ["Benchmarks", "Math reasoning 4종 + SWE-Bench Verified", "AIME2025, BeyondAIME, HMMT Nov 2025, IMOAnswerBench"],
    ["Baselines", "GRPO, GRPO (w/ DIS)", "GRPO (w/ DIS): GRPO에 DIS만 적용"],
  ];
  const w = (CW - 0.2) / 2, h = 1.3;
  cells.forEach(([k, v, d], i) => {
    const x = MX + (i % 2) * (w + 0.2), y = 1.35 + Math.floor(i / 2) * (h + 0.2);
    card(s, x, y, w, h);
    label(s, k.toUpperCase(), x + 0.22, y + 0.14, w - 0.44);
    T(s, v, x + 0.22, y + 0.42, w - 0.44, 0.34, { fontSize: 14, bold: true, valign: "middle" });
    T(s, d, x + 0.22, y + 0.8, w - 0.44, 0.4, { fontSize: 11, color: MUTED });
  });
  T(s, "Math reasoning은 Python tool 사용, 최대 50 turn. SWE-Bench Verified는 OpenHands, 최대 300 turn.", MX + 0.1, 4.4, CW - 0.2, 0.3, { fontSize: 10, color: MUTED });
}

// 8 ─ Math results
{
  const s = slide("Experiments", "RESULTS: OVERVIEW", "다섯 benchmark 모두에서 SAO가 가장 높음",
    "결과부터 한눈에 보겠습니다. 논문 Figure 1입니다. 회색이 baseline, 진회색이 GRPO, 파란색이 SAO입니다.\n\n왼쪽 네 개는 math reasoning이고 Python tool을 쓰는 설정입니다. Baseline은 Qwen3-30B-A3B를 SFT한 model입니다. 맨 오른쪽은 coding인 SWE-Bench Verified입니다.\n\n한 가지 주의할 점은 GRPO 막대입니다. Math reasoning 쪽은 표준 GRPO이고 붕괴 직전 값입니다. SWE-Bench 쪽은 DIS를 붙인 GRPO입니다.\n\n다음 장부터 하나씩 자세히 보겠습니다.");
  takeaway(s, "Math reasoning 4종과 SWE-Bench Verified 모두에서 baseline과 GRPO보다 높음. Math reasoning의 GRPO는 표준 GRPO이고, SWE-Bench의 GRPO는 GRPO (w/ DIS)임.", "Accuracy (%). 출처: 논문 Figure 1.", 4.35);
  const cats = ["AIME2025", "BeyondAIME", "HMMT Nov 2025", "IMOAnswerBench", "SWE-Bench Verified"];
  s.addChart(pres.charts.BAR, [
    { name: "Baseline", labels: cats, values: [80.4, 53.3, 75.2, 53.3, 23.0] },
    { name: "GRPO", labels: cats, values: [84.2, 54.8, 76.0, 55.8, 27.0] },
    { name: "SAO", labels: cats, values: [97.3, 74.8, 88.3, 74.0, 29.8] },
  ], { x: MX, y: 1.3 + DY, w: CW, h: 3.0, barDir: "col", barGrouping: "clustered", barGapWidthPct: 60, chartColors: [H.accent5, "7D8792", H.accent1], catAxisLabelColor: H.dk1, valAxisLabelColor: H.dk1, catAxisLabelFontSize: 10, valAxisLabelFontSize: 9, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", valGridLine: { color: "E3E6EA", size: 0.5 }, catGridLine: { style: "none" }, showValue: true, dataLabelFontSize: 9, dataLabelColor: H.dk1, dataLabelFormatCode: "0.0", dataLabelPosition: "outEnd", legendFontSize: 10, legendColor: H.dk1, valAxisLineShow: false, valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 20, showLegend: true, legendPos: "t", objectName: "fig1-chart" });
}
{
  const s = slide("Experiments", "RESULTS: MATH REASONING", "네 benchmark 모두에서 SAO가 GRPO보다 높음",
    "[Table] 논문 Table 1입니다. 맨 위 GPT-5 High는 참고용이고, 나머지는 모두 Qwen3-30B-A3B 기반입니다.\n\nSFT model이 AIME2025에서 80.4입니다. 표준 GRPO는 84.2에 그칩니다. 약 160 step에서 붕괴해서 붕괴 직전 값입니다. GRPO에 DIS를 붙이면 93.5, SAO는 97.3입니다.\n\n[Bottom] SFT 대비 13에서 21 point 올랐습니다. AIME2025와 BeyondAIME는 GPT-5 High보다 높습니다.");
  table(s, ["Model", "AIME2025", "BeyondAIME", "HMMT Nov 2025", "IMOAnswerBench"], [
    ["Claude-Sonnet-4.5", "87.0", "62.0", "81.7", "65.8"],
    ["GPT-5 High", "94.6", "74.0", "89.2", "76.0"],
    ["GLM-4.7", "95.7", "—", "93.5", "82.0"],
    ["Qwen3-30B-A3B (w/ python)", "14.6", "10.5", "17.3", "7.8"],
    ["Qwen3-30B-A3B (w/o python)", "85.0", "63.0", "76.7", "55.3"],
    ["+ SFT (w/ python)", "80.4", "53.3", "75.2", "53.3"],
    ["+ SFT (w/o python)", "14.6", "46.8", "17.3", "42.0"],
    ["+ GRPO (w/ python)", "84.2", "54.8", "76.0", "55.8"],
    ["+ GRPO (+ DIS)", "93.5", "70.8", "84.0", "70.0"],
    ["+ SAO (w/ DIS only)", "94.2", "71.5", "86.7", "71.3"],
    ["+ SAO", "97.3", "74.8", "88.3", "74.0"],
  ], MX, 1.3, CW, [2.9, 1.5, 1.5, 1.6, 1.6], { hl: 10, muted: [0, 1, 2], rowH: 0.255, fontSize: 10.5, name: "table1" });
  takeaway(s, "SFT model 대비 네 benchmark에서 13 ~ 21 pp 오름. AIME2025와 BeyondAIME는 GPT-5 High보다 높음.",
    "Accuracy (%). 표준 GRPO는 약 160 step에서 붕괴해 붕괴 직전 값임. w/ python은 Python tool을 쓰는 설정. 출처: 논문 Table 1.", 4.42);
}

// 9 ─ Curves + SWE
{
  const s = slide("Experiments", "RESULTS: TRAINING CURVE", "약 400 step 이후 SAO가 앞섬",
    "[Figure] 논문 Figure 3입니다. 하늘색이 표준 GRPO인데, 세 benchmark 모두에서 초반에 급락합니다. 진한 파란색이 DIS를 붙인 GRPO, 보라색이 SAO입니다. 둘 다 약 1,000 step까지 안정적으로 학습됩니다. 초반에는 비슷하다가 약 400 step 이후 SAO가 앞섭니다.\n\n[Bottom] Coding에서도 순서가 같습니다. SWE-Bench Verified에서 base model 23.0, GRPO with DIS 27.0, SAO 29.8입니다.");
  const iw = 8.3, ih = iw * 435 / 1710;
  s.addImage({ path: P + "fig3.png", x: MX + (CW - iw) / 2, y: 1.3, w: iw, h: ih, altText: "AIME 2025, BeyondAIME, HMMT-Nov-2025에서 SAO, GRPO (w/ DIS), Vanilla GRPO의 training step별 accuracy", objectName: "fig3" });
  takeaway(s, "Vanilla GRPO는 초반에 붕괴하고, DIS를 붙이면 약 1,000 step까지 안정적임. SAO는 약 400 step 이후 앞섬.", "출처: 논문 Figure 3.", 3.6);
}

// 10 ─ Ablation
{
  const s = slide("Experiments", "RESULTS: CODING", "SWE-Bench Verified에서도 SAO가 가장 높음",
    "Coding 결과입니다. 논문 Table 2입니다.\n\n[Left] Base model인 Qwen3-30B-A3B가 23.0, GRPO에 DIS를 붙인 것이 27.0, SAO가 29.8입니다. Math reasoning만큼 격차가 크지는 않지만 순서는 같습니다.\n\n[Right] 설정입니다. Coding은 SFT 없이 base model에서 바로 RL을 시작했습니다. Scaffold는 OpenHands이고, 최대 300 turn, context는 128k token입니다. Clip 범위만 0.8과 3.0으로 다르고, 나머지 hyperparameter는 math reasoning과 거의 같습니다.\n\n참고로 SWE-Bench는 반복 횟수나 분산이 보고되지 않았습니다.");
  takeaway(s, "Coding agent는 SFT 없이 base model에서 바로 RL을 시작함. GRPO (w/ DIS)보다 2.8 pp, base model보다 6.8 pp 높음.", "Accuracy (%). 출처: 논문 Table 2.", 4.35);
  const cats = ["Qwen3-30B-A3B", "+ GRPO (w/ DIS)", "+ SAO"];
  s.addChart(pres.charts.BAR, [{ name: "Accuracy", labels: cats, values: [23.0, 27.0, 29.8] }],
    { x: MX, y: 1.3 + DY, w: 4.8, h: 2.95, barDir: "col", barGapWidthPct: 70, chartColors: [H.accent5, "7D8792", H.accent1], catAxisLabelColor: H.dk1, valAxisLabelColor: H.dk1, catAxisLabelFontSize: 10, valAxisLabelFontSize: 9, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", valGridLine: { color: "E3E6EA", size: 0.5 }, catGridLine: { style: "none" }, showValue: true, dataLabelFontSize: 9, dataLabelColor: H.dk1, dataLabelFormatCode: "0.0", dataLabelPosition: "outEnd", legendFontSize: 10, legendColor: H.dk1, valAxisLineShow: false, dataLabelFontSize: 11, valAxisMinVal: 0, valAxisMaxVal: 35, valAxisMajorUnit: 5, showLegend: false, objectName: "swe-chart" });
  card(s, MX + 5.1, 1.3, CW - 5.1, 2.95);
  label(s, "SETUP", MX + 5.32, 1.4, 3);
  LIST(s, ["Scaffold: OpenHands", "최대 300 turn", "Context 128k token", "Clip 범위 (ε low, ε high): (0.8, 3.0)", "나머지 hyperparameter는 math reasoning과 거의 같음"], MX + 5.32, 1.75, CW - 5.54, 2.3, 11.5);
}
{
  const s = slide("Experiments", "RESULTS: ABLATION", "어느 설계를 빼도 성능이 떨어짐",
    "[Table] 논문 Table 4입니다. 맨 위가 SAO입니다.\n\nValue update를 한 번으로 줄이면 BeyondAIME가 5 point 떨어집니다. Attention freeze를 풀면 AIME2025가 6.7 point 떨어집니다. DIS가 없는 VAPO는 GRPO처럼 학습 도중 붕괴합니다.\n\n[Bottom] 가장 큰 차이는 마지막 줄입니다. Value model 대신 최근 reward의 running mean을 baseline으로 쓰면 17에서 20 point 떨어집니다. 잘 학습된 value model이 핵심이라는 뜻입니다.");
  table(s, ["Method", "Value 학습", "Critic update", "AIME2025", "BeyondAIME"], [
    ["SAO", "Frozen attention", "2", "97.3", "74.8"],
    ["w/o faster value update", "Frozen attention", "1", "95.0", "69.8"],
    ["w/o frozen attention", "Full parameter", "2", "90.6", "74.5"],
    ["w/o DIS (vanilla VAPO)", "—", "—", "91.3", "69.0"],
    ["w/o value model (running mean)", "없음", "—", "79.8", "55.3"],
  ], MX, 1.35, CW, [3.1, 1.9, 1.3, 1.4, 1.4], { hl: 0, rowH: 0.4, name: "ablation" });
  takeaway(s, "설계를 하나씩 빼면 모두 성능이 떨어짐. Value model을 running mean으로 바꾸면 17 ~ 20 pp 떨어짐.",
    "Accuracy (%). Vanilla VAPO는 학습 도중 붕괴함. Running mean은 prompt별 최근 reward 8개의 평균을 baseline으로 씀. SPO도 single-rollout 방법으로 언급되나 수치는 없음. 출처: 논문 Table 3, 4.", 3.95);
}

// 11 ─ Online learning
{
  const s = slide("Experiments", "RESULTS: ONLINE LEARNING", "Reward가 바뀌어도 빠르게 다시 적응함",
    "마지막은 online learning simulation입니다. 실제 online 환경에서는 prompt당 trajectory 하나에만 feedback이 옵니다. Group이 필요한 GRPO로는 할 수 없는 설정입니다.\n\n[Left] 글쓰기 문체 task입니다. 선호하는 문체가 학습 도중 cute, chuunibyou, classical 순서로 바뀝니다. 회색 구간이 바뀌는 시점입니다. SAO는 그때마다 이전 문체를 버리고 새 문체로 넘어갑니다.\n\n[Right] Value model 대신 running mean을 baseline으로 쓰는 방법과 비교했습니다. 논문은 running mean이 적응이 늦고 수렴 수준도 낮다고 설명합니다. 다만 그림을 그대로 보면 차이가 크지는 않습니다. 첫 구간에서는 오히려 running mean의 reward가 더 높습니다. 선호가 바뀐 뒤인 둘째, 셋째 구간에서는 SAO가 더 높은 수준까지 회복합니다. 셋째 구간 초반에는 SAO가 더 깊이 떨어졌다가 올라옵니다. 한 번 실행한 결과이고 반복 실험이 없어서, 이 차이를 크게 해석하기는 어렵습니다.\n\n이 실험의 핵심은 running mean보다 얼마나 좋으냐보다, prompt당 응답 하나만으로도 학습이 된다는 점입니다.");
  const iw = 7.2, ih = iw * 513 / 1710;
  s.addImage({ path: P + "fig5.png", x: MX + (CW - iw) / 2, y: 1.25, w: iw, h: ih, altText: "(a) 문체별 accuracy, (b) SAO와 running mean의 training reward", objectName: "fig5" });
  const ix = MX + (CW - iw) / 2;
  T(s, "문체별 accuracy", ix, 3.45, iw / 2, 0.24, { fontSize: 10, color: MUTED, align: "center", valign: "middle" });
  T(s, "Training reward", ix + iw / 2, 3.45, iw / 2, 0.24, { fontSize: 10, color: MUTED, align: "center", valign: "middle" });
  takeaway(s, "Online 환경은 prompt당 trajectory를 하나만 주므로 GRPO는 쓸 수 없음. SAO는 reward 기준이 바뀔 때마다 빠르게 다시 적응함.",
    "선호 문체가 cute → chuunibyou → classical로 바뀜. 회색 구간이 바뀌는 시점. 단일 실행 결과임. 출처: 논문 Figure 5.", 4.5);
  LIST(s, ["Reward: GLM-4.7이 quality와 style을 각각 0 또는 1로 판정해 곱함", "비교 대상 running mean: 최근 reward 128개의 평균을 baseline으로 씀", "차이는 크지 않음: 1구간은 running mean이 더 높고, 2·3구간은 SAO가 더 높게 회복함"], MX + 0.1, 3.74, CW - 0.2, 0.7, 10.5);
}

// 12 ─ Summary
{
  const s = slide("Experiments", "LIMITATIONS", "한계",
    "논문이 밝힌 한계입니다.\n\n첫째, 실험이 Qwen3-30B-A3B 하나에서만 이루어졌습니다. 더 작은 model이나 reward가 촘촘한 환경에서도 같은 결론이 나올지는 모릅니다.\n\n둘째, 학습된 value model과 token 단위 rollout log-prob이 필요합니다. Asynchronous 생성 중에 이 확률을 보존하는 infra가 있어야 합니다.\n\n셋째, online learning은 통제된 simulation입니다.\n\n덧붙여, value pretraining 데이터의 규모와 GLM-5.2에 적용했을 때의 설정은 공개되지 않았습니다.");
  const w = (CW - 0.4) / 3;
  [["Model", "Qwen3-30B-A3B 하나", "더 작은 model, non-agentic RLHF, dense reward 환경은 확인되지 않음."],
   ["Infra", "Value model + log-prob", "Asynchronous 생성 중 token 단위 log-prob을 보존해야 함."],
   ["Online", "Simulation", "통제된 선호 변화 실험임. 실제 사용자 대상은 아님."]].forEach(([k, v, d], i) => {
    const x = MX + i * (w + 0.2);
    card(s, x, 1.35, w, 2.2);
    label(s, k.toUpperCase(), x + 0.22, 1.47, w - 0.44);
    T(s, v, x + 0.22, 1.78, w - 0.44, 0.34, { fontSize: 14, bold: true, valign: "middle" });
    T(s, d, x + 0.22, 2.25, w - 0.44, 1.1, { fontSize: 12 });
  });
  takeaway(s, "실험은 Qwen3-30B-A3B 하나와 통제된 simulation에 한정됨. Value pretraining 데이터의 규모는 공개되지 않음.", null, 3.85);
}
{
  const s = slide("Experiments", "RELATED WORK: MiMo-V2.6", "다른 길: GRPO를 유지하고 중간 단계를 채점함",
    "마지막으로 비슷한 문제를 다른 방법으로 푼 사례를 하나 소개합니다. Xiaomi의 MiMo-V2.6 technical report입니다.\n\nSAO는 GRPO를 버리고 PPO의 critic으로 돌아갔습니다. MiMo-V2.6은 반대로 GRPO를 유지합니다. 한 step에 prompt 1,568개, prompt당 rollout 16개를 뽑습니다.\n\n대신 최종 reward만 쓰는 문제를 두 가지 장치로 보완했습니다. 첫째는 token 단위 segment penalty입니다. 중간 turn에서 잘못된 tool call이나 format 오류가 난 token을 masking합니다. 둘째는 grader agent입니다. SFT checkpoint로 띄운 고정 채점 agent가 성공한 trajectory끼리 비교해서, 더 간결하게 푼 쪽에 advantage를 더 줍니다.\n\n최종 reward만 쓰면 test만 통과하려는 code가 늘면서 turn 수가 130 이상으로 늘었는데, 이 장치들로 105에서 112 turn 정도로 유지했다고 합니다.\n\n안정화 방법도 비교해 볼 만합니다. SAO는 critic의 attention을 freeze했고, MiMo는 MoE router를 freeze했습니다.\n\n정리하면 두 논문 모두, multi-turn agent 학습에는 최종 reward 하나로는 부족하고 중간 단계에 대한 signal이 필요하다는 같은 결론에 도달했습니다. 방법이 critic이냐, 채점 규칙과 grader냐의 차이입니다.");
  takeaway(s, "MiMo-V2.6은 GRPO를 유지한 채, 중간 단계를 채점하는 장치를 더함. 두 논문 모두 최종 reward 하나로는 multi-turn agent 학습이 부족하다고 봄.",
    "MiMo-V2.6 내용은 technical report 요약 글 기준임. 출처: Xiaomi, MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement.", 4.35);
  table(s, ["", "SAO (이 논문)", "MiMo-V2.6"], [
    ["기반 algorithm", "PPO 계열 (critic 사용)", "GRPO 계열 (group 사용)"],
    ["Rollout", "Prompt당 1개", "Prompt당 16개 (step당 1,568 prompts)"],
    ["중간 단계 signal", "Critic의 token-level value", "Token 단위 segment penalty + grader agent"],
    ["안정화", "DIS, critic의 attention freeze", "MoE router freeze"],
  ], MX, 1.35, CW, [2.0, 3.3, 3.8], { rowH: 0.44, fontSize: 11.5, name: "sao-vs-mimo" });
  LIST(s, ["Segment penalty: 잘못된 tool call이나 format 오류가 난 token을 masking함", "Grader agent: 성공한 trajectory끼리 비교해 더 간결한 쪽에 advantage를 더 줌", "Final reward만 쓰면 turn 수가 130 이상으로 늘었으나, 105 ~ 112 turn으로 유지함"], MX + 0.1, 3.7, CW - 0.2, 0.62, 10.5);
}
pres.addSection({ title: "Summary" });
{
  const s = slide("Summary", "SUMMARY", "Group 대신 rollout 1개, 그리고 좋은 value model",
    "정리하겠습니다.\n\n[Problem] Asynchronous agentic RL에서는 group 대기와 policy lag 때문에 off-policy가 커지고 학습이 불안정해집니다.\n\n[Method] SAO는 DIS, single rollout과 value model, Skip-Observation GAE 세 가지로 답합니다.\n\n[Findings] 약 1,000 step을 안정적으로 학습했고, 수학 추론과 SWE-Bench Verified에서 GRPO를 앞섰습니다. Online 환경에서도 빠르게 적응했고, GLM-5.2 학습에 쓰였습니다.\n\n한계로는 Qwen3-30B-A3B 하나에서만 검증했다는 점, value pretraining 데이터의 규모가 공개되지 않았다는 점이 있습니다.\n\n감사합니다.");
  const rows = [
    ["PROBLEM", ["Group 대기와 policy lag 때문에 off-policy가 커짐.", "표준 GRPO는 약 160 step에서 붕괴함."]],
    ["METHOD", ["DIS: rollout log-prob과 양방향 token masking", "Single rollout + value model (K = 2, frozen attention)", "Skip-Observation GAE"]],
    ["FINDINGS", ["약 1,000 step 안정 학습. Math reasoning과 SWE-Bench Verified에서 GRPO 상회.", "Online 환경에서 빠른 재적응. GLM-5.2 학습에 적용."]],
  ];
  takeaway(s, "Group 대신 rollout 1개를 쓰고, token 단위 value로 학습함. Multi-turn agent 학습에는 중간 과정에 대한 signal이 필요함.");
  const hs = [0.8, 1.05, 0.8];
  let y = 1.35;
  rows.forEach(([k, lines], i) => {
    card(s, MX, y, CW, hs[i]);
    label(s, k, MX + 0.25, y + 0.14, 1.3);
    const runs = [];
    lines.forEach((ln, j) => runs.push({ text: NP(ln), options: { bullet: { indent: 10 }, breakLine: j < lines.length - 1 } }));
    T(s, runs, MX + 1.7, y + 0.13, CW - 1.95, hs[i] - 0.2, { fontSize: 12, paraSpaceAfter: 3 });
    y += hs[i] + 0.15;
  });
}

(async () => { await pres.writeFile({ fileName: OUT }); await applyTheme(OUT, THEME); console.log("wrote", OUT); })();
