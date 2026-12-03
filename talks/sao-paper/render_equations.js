const { mathjax } = require("mathjax-full/js/mathjax.js");
const { TeX } = require("mathjax-full/js/input/tex.js");
const { SVG } = require("mathjax-full/js/output/svg.js");
const { liteAdaptor } = require("mathjax-full/js/adaptors/liteAdaptor.js");
const { RegisterHTMLHandler } = require("mathjax-full/js/handlers/html.js");
const { AllPackages } = require("mathjax-full/js/input/tex/AllPackages.js");
const sharp = require("sharp"); const fs = require("fs");
const adaptor = liteAdaptor(); RegisterHTMLHandler(adaptor);
const doc = mathjax.document("", { InputJax: new TeX({ packages: AllPackages }), OutputJax: new SVG({ fontCache: "none" }) });
const K = "1F242B", B = "29639C", W = "FFFFFF";
const old = "\\theta_{\\mathrm{old}}", ro = "\\mathrm{rollout}";
const E = {
  gae: [`\\hat{A}_t=\\sum_{l\\ge 0}(\\gamma\\lambda)^{l}\\,\\delta_{t+l},\\qquad \\delta_t=\\mathrm{reward}_t+\\gamma\\,V(s_{t+1})-V(s_t)`, K],
  ratio: [`r_t(\\theta)=\\frac{\\pi_\\theta(y_t\\mid q,\\,y_{<t})}{\\pi_{${old}}(y_t\\mid q,\\,y_{<t})}`, K],
  clip: [`\\mathbb{E}\\left[\\,\\min\\!\\Big(r_t\\,\\hat{A}_t,\\ \\ \\mathrm{clip}\\big(r_t,\\,1-\\epsilon,\\,1+\\epsilon\\big)\\,\\hat{A}_t\\Big)\\right]`, K],
  decoupled: [`\\frac{\\pi_\\theta}{\\pi_{${ro}}}\\quad =\\quad \\frac{\\pi_\\theta}{\\pi_{${old}}}\\quad \\times\\quad \\frac{\\pi_{${old}}}{\\pi_{${ro}}}`, K],
  pi_theta: [`\\pi_\\theta`, B], pi_old: [`\\pi_{${old}}`, B], pi_roll: [`\\pi_{${ro}}`, B],
  pi_theta_k: [`\\pi_\\theta`, K], pi_old_k: [`\\pi_{${old}}`, K], v_phi: [`V_\\phi`, B],
  dis: [`r_t(\\theta)=\\exp\\!\\Big(\\log\\pi_\\theta(a_t\\mid s_t)-\\log\\pi_{${ro}}(a_t\\mid s_t)\\Big)`, K],
  tick_lo: [`1-\\epsilon_l`, K], tick_one: [`1`, K], tick_hi: [`1+\\epsilon_h`, K], axis_r: [`r_t(\\theta)`, K],
  r_ppo: [`\\pi_\\theta\\,/\\,\\pi_{${old}}`, K], r_dis: [`\\pi_\\theta\\,/\\,\\pi_{${ro}}`, B],
  cond_ppo: [`(\\hat{A}>0,\\ r>1+\\epsilon_h)\\ \\ \\mathrm{or}\\ \\ (\\hat{A}<0,\\ r<1-\\epsilon_l)`, K],
  pol_ppo: [`\\pi_\\theta,\\ \\ \\pi_{${old}},\\ \\ \\pi_{${ro}}`, K], pol_dis: [`\\pi_\\theta,\\ \\ \\pi_{${ro}}`, B],
  delta: [`\\delta=r_t+\\gamma\\,V(a_{i+1,0})-V(a_{i,N})`, B],
  tok_aN: [`a_{i,N}`, W], tok_a0: [`a_{i+1,0}`, W], a_i: [`a_i`, K], a_i1: [`a_{i+1}`, K], o_i: [`o_i`, K],
  a0: [`a_0`, W], a1: [`a_1`, W], a2: [`a_2`, W], o0: [`o_0`, K], o1: [`o_1`, K], o2: [`o_2`, K],
  vloss: [`L_V=\\mathbb{E}\\Big[\\big(V_\\phi(s_t)-R\\big)^2\\Big]`, K],
  v_st: [`V(s_t)`, B],
  adv_ppo: [`\\hat{A}_t=\\sum_{l\\ge 0}(\\gamma\\lambda)^{l}\\,\\delta_{t+l},\\quad \\delta_t=\\mathrm{reward}_t+\\gamma V(s_{t+1})-V(s_t)`, K],
  adv_grpo: [`\\hat{A}_{i,t}=\\frac{R_i-\\mathrm{mean}(R_1,\\dots,R_G)}{\\mathrm{std}(R_1,\\dots,R_G)}`, K],
  r_mis: [`\\pi_{${old}}\\,/\\,\\pi_{${ro}}`, K],
  y1: [`y_1`, W], y2: [`y_2`, W], y3: [`y_3`, W], yT: [`y_T`, W],
};
(async () => {
  const meta = {};
  for (const [name, [tex, color]] of Object.entries(E)) {
    const node = doc.convert(tex, { display: true });
    let svg = adaptor.innerHTML(node);
    const w = parseFloat(svg.match(/width="([\d.]+)ex"/)[1]), h = parseFloat(svg.match(/height="([\d.]+)ex"/)[1]);
    svg = svg.replace(/currentColor/g, "#" + color).replace(/width="[\d.]+ex"/, `width="${w * 40}"`).replace(/height="[\d.]+ex"/, `height="${h * 40}"`);
    await sharp(Buffer.from(svg), { density: 72 }).png().toFile(`eq/${name}.png`);
    meta[name] = { w, h };
  }
  fs.writeFileSync("eq/meta.json", JSON.stringify(meta));
  console.log(Object.keys(meta).length, "equations");
})();
