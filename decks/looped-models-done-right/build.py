# -*- coding: utf-8 -*-
"""논문 리뷰 덱 — Towards Looped Models Done Right, Part I (컨설팅 정밀그리드 템플릿).
실행: python3 build.py  → looped-models-done-right.pptx
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts", "pptx_kit"))
from kit import *  # noqa
from kit import _check_fit
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.util import Pt

HERE = os.path.dirname(os.path.abspath(__file__))
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION

# ── 팔레트 (기존 팩 색 그대로) ─────────────────────────────────────────
INK, MUT, FNT, RUL, SUR = "1A1A1A", "6B7280", "9CA3AF", "D1D5DB", "F4F5F7"
ACC, NEU, LGT, WHT = "0B5FFF", "C9CDD3", "E5E7EB", "FFFFFF"
TINT = "EEF3FF"

THEME = {
    "name": "Consulting Precision Grid",
    "colors": {"dk1": INK, "lt1": WHT, "dk2": MUT, "lt2": SUR, "accent1": ACC, "accent2": "9CA3AF",
               "accent3": NEU, "accent4": MUT, "accent5": "8FB0FF", "accent6": "0A3FA8",
               "hlink": ACC, "folHlink": MUT},
    "major": "Pretendard SemiBold", "minor": "Pretendard",
}

# ── 그리드 ────────────────────────────────────────────────────────────
ML, CW = 0.6, 12.133
CR = ML + CW
GUT = 0.15
COLW = (CW - 11 * GUT) / 12


def cx(i):
    return ML + i * (COLW + GUT)


def span(n):
    return n * COLW + (n - 1) * GUT


# ── 타입 스케일 ───────────────────────────────────────────────────────
T_TITLE = S("semi", 22, INK, spc=-0.3)
T_H2 = S("semi", 12, INK)
T_H3 = S("semi", 11, INK)
T_BODY = S("reg", 11, INK)
T_BODYM = S("reg", 10, MUT)
T_SMALL = S("reg", 9, MUT)
T_SRC = S("reg", 7.5, MUT)
T_SRCB = S("semi", 7.5, MUT)
T_EXH = S("mono", 7.5, MUT, spc=0.6)
T_LBL = S("mono", 7.5, FNT, spc=0.5)

SECTIONS = ["왜 루프인가", "실험 설계", "세 가지 축", "MoE·시사점"]

D = Deck(THEME)
D.prs.core_properties.title = "Towards Looped Models Done Right — 논문 리뷰"
D.prs.core_properties.author = "design-diversity"
D.keep_layouts({0: "01 표지", 5: "02 본문 · 액션 타이틀", 2: "03 간지", 6: "04 빈 화면"})

# 기본 텍스트 크기 12pt
for el in D.prs.part._element.iter(qn("a:defRPr")):
    el.set("sz", "1200")


# ── 레이아웃 구성 ─────────────────────────────────────────────────────
def _ph(lo, *types):
    return [p for p in lo.placeholders if p.placeholder_format.type in types]


lo_cover = D.layouts["01 표지"]
style_placeholder(_ph(lo_cover, PP_PLACEHOLDER.CENTER_TITLE, PP_PLACEHOLDER.TITLE)[0],
                  ML, 2.45, span(8), 1.5, 40, "semi", INK, spc=-1.0, ls=1.04, prompt="보고서 제목 (2줄 이내)")
style_placeholder(_ph(lo_cover, PP_PLACEHOLDER.SUBTITLE, PP_PLACEHOLDER.BODY)[0],
                  ML, 4.15, span(7), 0.8, 14, "reg", MUT, ls=1.35, prompt="부제 — 목적·대상·범위")
lo_body = D.layouts["02 본문 · 액션 타이틀"]
style_placeholder(_ph(lo_body, PP_PLACEHOLDER.TITLE)[0], ML, 0.62, CW, 0.86, 22, "semi", INK,
                  spc=-0.3, ls=1.08, prompt="결론을 한 문장으로 쓴 액션 타이틀 (최대 2줄)")
lo_div = D.layouts["03 간지"]
style_placeholder(_ph(lo_div, PP_PLACEHOLDER.TITLE)[0], cx(5), 2.55, span(7), 0.75, 36, "semi", INK,
                  spc=-0.8, ls=1.0, prompt="섹션 제목")
style_placeholder(_ph(lo_div, PP_PLACEHOLDER.BODY)[0], cx(5), 3.45, span(6), 0.85, 13, "reg", MUT,
                  ls=1.4, prompt="섹션의 핵심 결론 1~2문장")

sc = D.scratch()
DOC = "PAPER REVIEW  ·  LOOPED MODELS  ·  2026.12"
# 본문 레이아웃 장식
D.move_to_layout(line(sc, ML, 1.56, CR, 1.56, INK, 0.75), "02 본문 · 액션 타이틀")
for lname in ("02 본문 · 액션 타이틀", "03 간지", "04 빈 화면"):
    D.move_to_layout(line(sc, ML, 6.84, CR, 6.84, RUL, 0.5), lname)
    D.move_to_layout(text(sc, CR - 4.6, 6.93, 4.0, 0.2, P(DOC, S("mono", 7, FNT, spc=0.4), a="r"),
                          wrap=False, check=False), lname)
    D.move_to_layout(D.field_box(sc.shapes, CR - 0.5, 6.92, 0.5, 0.2, S("mono", 8, INK)), lname)
# 표지 레이아웃 장식
D.move_to_layout(text(sc, ML, 0.55, 5, 0.22, P([("LOOPED MODELS", S("monob", 8.5, INK, spc=1.2)),
                                                 ("   /   PAPER REVIEW", S("mono", 8.5, FNT, spc=1.2))]),
                      wrap=False, check=False), "01 표지")
D.move_to_layout(line(sc, ML, 5.95, CR, 5.95, INK, 0.75), "01 표지")


# ── 공용 크롬 ─────────────────────────────────────────────────────────
def tracker(s, active=None, kicker=None):
    y = 0.3
    if kicker:
        text(s, ML, y, 6, 0.2, P(kicker, S("mono", 7.5, MUT, spc=0.8)), wrap=False, check=False)
        return
    x = ML
    for i, name in enumerate(SECTIONS):
        on = i == active
        runs = [(f"0{i+1}  ", S("mono", 7.5, ACC if on else FNT)),
                (name, S("semi", 8.5, INK) if on else S("med", 8.5, FNT))]
        w = text_fit_w([P(runs)])
        text(s, x, y, w + 0.1, 0.2, P(runs), wrap=False, check=False)
        if on:
            line(s, x, y + 0.255, x + w, y + 0.255, ACC, 1.25)
        x += w + 0.34


def sticker(s, label):
    st = S("mono", 7, INK, spc=0.6)
    w = text_fit_w([P(label, st)]) + 0.22
    box(s, CR - w, 0.27, w, 0.24, line=INK, lw=0.75, paras=P(label, st, a="c"), inset=0.05, inset_tb=0.0)


def source(s, src):
    paras = []
    for ln in src.split("\n"):
        if ":" in ln[:4]:
            k, v = ln.split(":", 1)
            paras.append(P([(k + ":", T_SRCB), (v, T_SRC)], ls=1.2))
        else:
            paras.append(P(ln, T_SRC, ls=1.2))
    text(s, ML, 6.93, span(8) + 0.4, 0.42, paras)


def body(title, src=None, active=None, kicker=None, notes=None, stick=None):
    s = D.slide("02 본문 · 액션 타이틀", notes)
    fill_tf(s.shapes.title.text_frame, P(title, T_TITLE, ls=1.08))
    _check_fit(P(title, T_TITLE, ls=1.08), CW, 0.9, label="title")
    tracker(s, active, kicker)
    if src:
        source(s, src)
    if stick:
        sticker(s, stick)
    return s


def exhibit(s, x, y, w, num, title, unit=None):
    text(s, x, y, w, 0.18, P(f"EXHIBIT {num:02d}", T_EXH), wrap=False, check=False)
    runs = [(title, T_H2)] + ([("  " + unit, S("reg", 10, MUT))] if unit else [])
    text(s, x, y + 0.2, w, 0.26, P(runs), wrap=False, check=False)


def sowhat(s, x, y, w, items, label="SO WHAT", gap=0.16, head_size=11.5, body_size=10):
    text(s, x, y, w, 0.18, P(label, S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
    line(s, x, y + 0.27, x + w, y + 0.27, INK, 0.75)
    yy = y + 0.42
    for i, (head, desc) in enumerate(items):
        hs = S("semi", head_size, INK)
        ds = S("reg", body_size, MUT)
        hh = _check_fit(P(head, hs, ls=1.2), w - 0.32, 5) / 72
        dh = _check_fit(P(desc, ds, ls=1.35), w - 0.32, 5) / 72
        text(s, x, yy + 0.01, 0.3, 0.2, P(f"{i+1:02d}", S("mono", 8, ACC)), wrap=False, check=False)
        text(s, x + 0.32, yy, w - 0.32, hh + 0.02, P(head, hs, ls=1.2), check=False)
        text(s, x + 0.32, yy + hh + 0.06, w - 0.32, dh + 0.02, P(desc, ds, ls=1.35), check=False)
        yy += hh + dh + 0.06 + gap
        if i < len(items) - 1:
            line(s, x + 0.32, yy - gap / 2, x + w, yy - gap / 2, RUL, 0.5)
    return yy


def legend_sq(s, x, y, items, size=8.5):
    """[(label, fill, line, dash)] 가로 범례."""
    for label, fill, ln, dash in items:
        box(s, x, y + 0.035, 0.11, 0.11, fill=fill, line=ln, lw=0.75, dash=dash)
        st = S("reg", size, MUT)
        w = text_fit_w([P(label, st)])
        text(s, x + 0.16, y, w + 0.05, 0.18, P(label, st), wrap=False, check=False)
        x += 0.16 + w + 0.28


def tag(s, x, y, w, label, kind, h=0.24, size=8):
    if kind == "solid":
        box(s, x, y, w, h, fill=ACC, paras=P(label, S("semi", size, WHT), a="c"), inset=0.02, inset_tb=0)
    elif kind == "outline":
        box(s, x, y, w, h, fill=WHT, line=ACC, lw=0.75, paras=P(label, S("semi", size, ACC), a="c"), inset=0.02, inset_tb=0)
    elif kind == "muted":
        box(s, x, y, w, h, fill=WHT, line=FNT, lw=0.75, paras=P(label, S("med", size, MUT), a="c"), inset=0.02, inset_tb=0)
    elif kind == "dashed":
        box(s, x, y, w, h, fill=WHT, line=FNT, lw=0.75, dash="dash", paras=P(label, S("med", size, MUT), a="c"), inset=0.02, inset_tb=0)


N = lambda v: f"{v:,.0f}"

# ════════════════════════════════════════════════════════════════════
SRC_P1 = "Huang et al. (2026), Towards Looped Models Done Right, Part I, arXiv 2610.23036"


def kv_table(s, x, y, w, kw, rows, rh=0.44, ks=None, vs=None):
    """키–값 표: 0.5pt 회색 행 구분, 상단 잉크 룰."""
    ks = ks or S("semi", 10, INK)
    vs = vs or S("reg", 10, MUT)
    tb = Table(s, x, y, [kw, w - kw], [rh] * len(rows))
    for r, (k, v) in enumerate(rows):
        tb.cell(r, 0, P(k, ks, ls=1.2), anchor="m")
        if isinstance(v, list):
            tb.cell(r, 1, P(v, vs, ls=1.3), anchor="m")
        else:
            tb.cell(r, 1, P(v, vs, ls=1.3), anchor="m")
        tb.hline(r, RUL, 0.5)
    tb.hline(0, INK, 0.75, side="T")
    tb.finalize()
    return tb


def loop_arrow(s, x1, x2, ytop, yref, label, color=ACC, lw=1.25):
    """블록 위로 돌아가는 반복 화살표(직교). x1=출구, x2=입구."""
    line(s, x1, yref, x1, ytop, color, lw)
    line(s, x1, ytop, x2, ytop, color, lw)
    line(s, x2, ytop, x2, yref, color, lw, tail="triangle")
    st = S("semi", 10, color)
    w = text_fit_w([P(label, st)]) + 0.14
    box(s, (x1 + x2) / 2 - w / 2, ytop - 0.12, w, 0.24, fill=WHT, paras=P(label, st, a="c"), inset=0.02, inset_tb=0, check=False)


# ════════════════════════════════════════════════════════════════════
# 01 표지
# ════════════════════════════════════════════════════════════════════
s = D.slide("01 표지", notes="표지. 우측 막대는 MATH500 정확도(28층 일반 12.8 / Ouro 전체 반복 20.8 / 샌드위치 32.8 / 112층 일반 47.6)를 추상화한 것입니다.")
fill_tf(s.shapes.title.text_frame, P("같은 가중치로 더 깊게 생각하기,\n루프 모델을 ‘제대로’ 만드는 법", S("semi", 40, INK, spc=-1.0), ls=1.04))
fill_tf(s.placeholders[1].text_frame, P("논문 리뷰 — Towards Looped Models Done Right, Part I\nTopology, Input Injection, Recurrent-State Design (Huang 외, 2026)", S("reg", 14, MUT), ls=1.35))
text(s, ML, 2.1, 6, 0.2, P("PAPER REVIEW  —  LOOPED TRANSFORMERS", S("mono", 8.5, ACC, spc=1.0)), wrap=False, check=False)
sticker(s, "STUDY SESSION · 논문 발표")
mk = [("28층", 12.80, "n"), ("Ouro", 20.80, "n"), ("샌드위치", 32.80, "a"), ("112층", 47.60, "o")]
mx0, mw, base, mh = cx(8) + 0.1, CR - cx(8) - 0.1, 4.55, 2.55
bw = (mw - 3 * 0.22) / 4
for i, (lab, v, k) in enumerate(mk):
    h = mh * v / 47.6
    xx = mx0 + i * (bw + 0.22)
    if k == "a":
        box(s, xx, base - h, bw, h, fill=ACC)
    elif k == "n":
        box(s, xx, base - h, bw, h, fill=NEU)
    else:
        box(s, xx, base - h, bw, h, fill=WHT, line=FNT, lw=0.75, dash="dash")
    text(s, xx - 0.2, base - h - 0.24, bw + 0.4, 0.18, P(f"{v:.1f}", S("mono", 7.5, ACC if k == "a" else INK), a="c"), wrap=False, check=False)
    text(s, xx - 0.2, base + 0.06, bw + 0.4, 0.18, P(lab, S("reg", 7.5, FNT), a="c"), wrap=False, check=False)
line(s, mx0 - 0.05, base, CR, base, INK, 0.75)
text(s, mx0, base + 0.28, mw, 0.18, P("MATH500 정확도, %  (저장 730M, 336B 토큰)", S("reg", 7.5, FNT)), wrap=False, check=False)
meta = [("PAPER", "arXiv 2610.23036 (v1)"), ("AUTHORS", "B. Huang 외 6인 · IFM, USC, CMU"),
        ("PRESENTER", "발표자 이름"), ("DATE", "2026년 12월")]
for i, (k, v) in enumerate(meta):
    text(s, cx(i * 3), 6.1, span(3), 0.18, P(k, T_LBL), wrap=False, check=False)
    text(s, cx(i * 3), 6.32, span(3), 0.25, P(v, S("reg", 10, INK)), check=False)

# ════════════════════════════════════════════════════════════════════
# 02 요약
# ════════════════════════════════════════════════════════════════════
s = body("요약 — 루프 모델의 성능은 ‘몇 번’보다 ‘어디를’ 반복하느냐에 달려 있고, 가운데만 반복하는 구조가 수학 추론을 크게 끌어올린다",
         src="주: 정확도 차이는 저장 파라미터 730M, 논리 깊이 112층, 학습 토큰 336B 조건\n출처: " + SRC_P1 + "; Thinking Machines, Inkling 2 Mini 모델 카드(2026.11)",
         kicker="EXECUTIVE SUMMARY",
         notes="상황(루프 모델이란) → 문제(기존 비교의 한계) → 답(샌드위치 구조) 순서로 3분 안에 설명합니다.")
text(s, cx(0), 1.8, 0.6, 0.18, P("#", T_LBL), wrap=False, check=False)
text(s, cx(1), 1.8, 3, 0.18, P("핵심 메시지", T_LBL), wrap=False, check=False)
text(s, cx(9), 1.8, span(3), 0.18, P("핵심 수치", T_LBL, a="r"), wrap=False, check=False)
line(s, ML, 2.04, CR, 2.04, RUL, 0.5)
rows = [
    ("루프 모델은 같은 층을 여러 번 통과시켜 메모리 대신 연산으로 깊이를 확보한다. Inkling 2 Mini는 24개 층의 가중치로 토큰마다 48번 층 연산을 한다.",
     "가운데 12개 층(6–17)만 세 번 반복한다. 총 26.4B·활성 3.4B MoE이며, 반복을 포함한 토큰당 실효 활성 파라미터는 5.4B다.",
     "48 / 24", "토큰당 층 연산 / 저장된 층 (Inkling 2 Mini)"),
    ("기존 두 계보 Ouro와 Huginn은 반복 구간·입력 주입·상태 초기화가 한꺼번에 달라, 무엇이 성능 차이를 냈는지 분리된 적이 없다.",
     "논문은 저장 파라미터 730M, 논리 깊이 112층, 학습 토큰 336B를 맞추고 세 축을 하나씩 바꿔 10개 벤치마크로 비교했다.",
     "3축", "반복 구간 · 입력 주입 · 잠재 상태"),
    ("가장 큰 차이는 반복 구간에서 나왔다. 앞뒤 층은 한 번만 쓰고 가운데만 반복하면 MATH500이 20.8에서 32.8로 오른다.",
     "입력 재주입은 추론·코드를 올리고 수학은 떨어뜨렸다. 상태 초기화는 일관된 이득이 없었다. 구조 우위는 8.0B MoE에서도 유지됐다.",
     "+12.0", "MATH500 차이, %p (샌드위치 − 전체 반복)"),
]
y0 = 2.16
for i, (head, sub, fig, cap) in enumerate(rows):
    y = y0 + i * 1.3
    text(s, cx(0), y + 0.06, 0.6, 0.22, P(f"0{i+1}", S("mono", 10, ACC)), wrap=False, check=False)
    text(s, cx(1), y, span(7) + 0.2, 0.56, P(head, S("semi", 13.5, INK), ls=1.22))
    text(s, cx(1), y + 0.66, span(7) + 0.2, 0.5, P(sub, S("reg", 10, MUT), ls=1.35))
    text(s, cx(9), y - 0.04, span(3), 0.6, P(fig, S("light", 34, ACC if i == 2 else INK, spc=-0.6), a="r"), check=False)
    text(s, cx(9), y + 0.66, span(3), 0.36, P(cap, S("reg", 8.5, MUT), a="r", ls=1.3))
    line(s, ML, y + 1.2, CR, y + 1.2, RUL, 0.5)
box(s, ML, 6.12, CW, 0.5, fill=SUR)
text(s, ML + 0.18, 6.27, 2.2, 0.2, P("TAKEAWAY", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
text(s, cx(2) + 0.2, 6.23, span(9), 0.28,
     P([("루프는 가운데에 둔다 — 앞뒤 층은 한 번, 가운데 블록만 반복하는 구조가 추론형 루프 모델의 기본값", S("semi", 11, INK)), ("   p.8", S("reg", 9, MUT))]), check=False)

# ════════════════════════════════════════════════════════════════════
# 03 목차
# ════════════════════════════════════════════════════════════════════
s = body("목차", kicker="CONTENTS", notes="발표 흐름: 동기(Inkling 2 Mini) → 실험 설계 → 세 축 결과 → MoE·한계·토론.")
secs = [("01", "왜 루프인가", "Inkling 2 Mini의 층 실행 구조, 루프 모델의 두 계보(Ouro·Huginn)", "04"),
        ("02", "실험 설계", "다섯 연산자 일반화와 세 가지 설계 축, 비교 조건(730M·112층·336B 토큰)", "06"),
        ("03", "세 가지 축의 결과", "반복 구간, 입력 주입, 잠재 상태 — 축별·과제군별 효과", "08"),
        ("04", "MoE 확장과 시사점", "MoE 전이 결과, Inkling 2 Mini와의 비교, 한계와 Part II, 토론 질문", "13"),
        ("A", "부록", "용어·표기 정의, 참고 문헌", "17")]
line(s, ML, 1.98, CR, 1.98, RUL, 0.5)
for i, (n, t, d, p) in enumerate(secs):
    y = 1.98 + i * 0.9
    last = n == "A"
    text(s, cx(0), y + 0.31, 0.8, 0.25, P(n, S("mono", 11, FNT if last else ACC)), wrap=False, check=False)
    text(s, cx(1), y + 0.24, span(4), 0.42, P(t, S("semi", 20, MUT if last else INK, spc=-0.3)), check=False)
    text(s, cx(5), y + 0.2, span(5) + 0.4, 0.5, P(d, S("reg", 10.5, FNT if last else MUT), ls=1.35))
    text(s, cx(11), y + 0.33, span(1), 0.22, P(p, S("mono", 10, FNT if last else INK), a="r"), wrap=False, check=False)
    line(s, ML, y + 0.9, CR, y + 0.9, RUL, 0.5)

# ════════════════════════════════════════════════════════════════════
# 04 Inkling 2 Mini 구조
# ════════════════════════════════════════════════════════════════════
s = body("Inkling 2 Mini는 24개 층의 가중치로 토큰마다 48번 층 연산을 한다 — 가운데 12개 층만 세 번 반복하기 때문이다",
         src="주: 실효 활성 파라미터 = 활성 3.4B + 추가 패스당 약 1.0B × 2회. 체크포인트 약 20GB(NVFP4·MXFP8 혼합)\n출처: Thinking Machines, Inkling 2 Mini 모델 카드 및 Hugging Face 블로그(2026.11.20)",
         active=0, notes="발표 동기. '같은 층을 여러 번 쓴다'는 점만 짚고, 수치는 우측 패널로 넘깁니다.")
exhibit(s, ML, 1.82, span(8), 1, "Inkling 2 Mini의 층 실행 구조", "(토큰 1개 기준)")
DX, DW = ML, span(8)
gap_ = 0.35
unit_ = (DW - 2 * gap_) / 24
by, bh = 2.95, 0.72
blocks = [(0, 6, "앞 6층 · L0–5", "1회 실행", SUR, None), (6, 12, "코어 12층 · L6–17", "3회 반복 · 가중치 공유", WHT, ACC),
          (18, 6, "뒤 6층 · L18–23", "1회 실행", SUR, None)]
bx = {}
xx = DX
for st_, n, lab, sub, f, ln in blocks:
    w = n * unit_
    box(s, xx, by, w, bh, fill=f, line=ln, lw=1.5 if ln else 0.75, anchor="m", inset=0.12,
        paras=[P(lab, S("semi", 11, INK), a="c"), P(sub, S("reg", 9, ACC if ln else MUT), a="c", sb=2)], check=False)
    bx[st_] = (xx, w)
    xx += w + gap_
for st_ in (0, 6):
    x0, w = bx[st_]
    line(s, x0 + w + 0.04, by + bh / 2, x0 + w + gap_ - 0.04, by + bh / 2, MUT, 0.75, tail="triangle")
cx0, cw0 = bx[6]
loop_arrow(s, cx0 + cw0 - 0.3, cx0 + 0.3, 2.62, by, "× 3")
# 펼친 실행 순서
text(s, ML, 3.95, 6, 0.18, P("펼친 실행 순서 — 층 방문 48회", T_LBL), wrap=False, check=False)
seq = [("n", 6)] + [("a", 12)] * 3 + [("n", 6)]
pg = 0.1
nb = 48
bw2 = (DW - 4 * pg - (nb - 5) * 0.035) / nb
yy, hh = 4.2, 0.55
xx = DX
starts = []
for k, (kind, n) in enumerate(seq):
    starts.append(xx)
    for j in range(n):
        box(s, xx, yy, bw2, hh, fill=ACC if kind == "a" else NEU)
        xx += bw2 + (0.035 if j < n - 1 else 0)
    starts[-1] = (starts[-1], xx)
    xx += pg
labs = ["앞 6층", "패스 1", "패스 2", "패스 3", "뒤 6층"]
for (a, b), lab in zip(starts, labs):
    line(s, a, yy + hh + 0.08, b, yy + hh + 0.08, FNT, 0.5)
    text(s, a, yy + hh + 0.12, b - a, 0.18, P(lab, S("mono", 7.5, MUT), a="c"), wrap=False, check=False)
text(s, DX, yy + hh + 0.36, DW, 0.22, P([("6  +  12 × 3  +  6  =  ", S("reg", 10, MUT)), ("48", S("semi", 11, INK)),
                                        ("   ·  저장된 층은 24개", S("reg", 10, MUT))]), wrap=False, check=False)
specs = [("총 파라미터", "26.4B"), ("활성 / 실효 활성", "3.4B / 5.4B"), ("MoE 라우팅", "128개 중 8개"), ("컨텍스트", "1M 토큰")]
for i, (k, v) in enumerate(specs):
    x0 = cx(i * 2)
    text(s, x0, 5.82, span(2), 0.18, P(k, T_LBL), wrap=False, check=False)
    text(s, x0, 6.02, span(2), 0.36, P(v, S("light", 18, INK, spc=-0.3)), check=False)
line(s, ML, 5.72, ML + DW, 5.72, RUL, 0.5)
sowhat(s, cx(8) + 0.25, 1.82, CR - cx(8) - 0.25, [
    ("더 많이 계산하되, 토큰은 덜 쓴다", "반복은 보이는 추론 토큰 없이 계산량을 늘린다. 모델 카드는 이를 루프의 효과로 설명한다."),
    ("저장은 24층, 연산은 48층", "약 20GB 체크포인트가 32GB 이상 메모리의 노트북에서 돈다. 깊이를 저장 공간이 아니라 연산으로 확보한다."),
    ("반복 횟수를 바꾸는 연구용 모델도 공개", "TML-d24-varloop-research는 패스를 1~3회로 고를 수 있다. 줄이면 빨라지지만 품질이 조금 낮아진다.")])

# ════════════════════════════════════════════════════════════════════
# 05 두 계보
# ════════════════════════════════════════════════════════════════════
s = body("기존 루프 모델은 Ouro와 Huginn 두 계보로 나뉘지만, 세 가지 설계가 한꺼번에 달라 무엇이 성능을 냈는지 알 수 없었다",
         src="주: 논리 깊이 = 토큰당 블록 실행 횟수. 수치는 논문의 비교 조건(Table 1). x₀ = 토큰 임베딩, e = 프렐류드 출력, ξ = 무작위 초기 상태\n출처: Huang et al. (2026) Sec. 2, Table 1, Fig. 3; Ouro = Zhu et al. (2025), Huginn = Geiping et al. (2025)",
         active=0, notes="세 구조 그림 → 아래 표의 마지막 세 행(반복 횟수·입력 주입·상태 초기화)이 동시에 다르다는 점을 강조합니다.")
LX = cx(2)
CWc = (CR - LX - 2 * 0.25) / 3
cols_x = [LX + i * (CWc + 0.25) for i in range(3)]
heads = [("(a) 일반 트랜스포머", "D112"), ("(b) Ouro 계열 — 전체 반복", "R28 × 4"), ("(c) Huginn 계열 — 샌드위치", "P8 · R12 × 8 · C8")]
text(s, ML, 1.82, span(2), 0.18, P("구조", T_LBL), wrap=False, check=False)
for x0, (h, code) in zip(cols_x, heads):
    text(s, x0, 1.8, CWc, 0.22, P(h, S("semi", 11, INK)), wrap=False, check=False)
    text(s, x0, 2.04, CWc, 0.18, P(code, S("mono", 8, MUT)), wrap=False, check=False)
line(s, ML, 2.3, CR, 2.3, RUL, 0.5)
top, bot = 2.55, 4.45
bwid = 1.7
# (a)
x0 = cols_x[0] + (CWc - bwid) / 2
box(s, x0, top, bwid, bot - top, fill=NEU, anchor="m", paras=[P("112개 독립 블록", S("semi", 10.5, INK), a="c"), P("B1 → B112", S("mono", 8, MUT), a="c", sb=2)], check=False)
# (b)
x0 = cols_x[1] + (CWc - bwid) / 2 - 0.2
box(s, x0, top + 0.35, bwid, bot - top - 0.35, fill=WHT, line=INK, lw=0.75, anchor="m",
    paras=[P("28-블록 스택", S("semi", 10.5, INK), a="c"), P("전체가 가중치 공유", S("reg", 8.5, MUT), a="c", sb=2)], check=False)
line(s, x0 + bwid, bot - 0.15, x0 + bwid + 0.3, bot - 0.15, MUT, 0.75)
line(s, x0 + bwid + 0.3, bot - 0.15, x0 + bwid + 0.3, top + 0.5, MUT, 0.75)
line(s, x0 + bwid + 0.3, top + 0.5, x0 + bwid + 0.02, top + 0.5, MUT, 0.75, tail="triangle")
text(s, x0 + bwid + 0.36, (top + bot) / 2 - 0.1, 0.5, 0.2, P("× 4", S("semi", 10, INK)), wrap=False, check=False)
text(s, x0, top, bwid, 0.22, P("z₀ = x₀", S("reg", 9, MUT), a="c"), wrap=False, check=False)
# (c)
x0 = cols_x[2] + (CWc - bwid) / 2 + 0.15
ph_, rh_ = 0.42, 0.8
box(s, x0, top, bwid, ph_, fill=SUR, anchor="m", paras=P("프렐류드 8층", S("semi", 9.5, INK), a="c"), check=False)
ry = top + ph_ + 0.32
box(s, x0, ry, bwid, rh_, fill=WHT, line=INK, lw=0.75, anchor="m",
    paras=[P("코어 12층", S("semi", 10.5, INK), a="c"), P("가중치 공유", S("reg", 8.5, MUT), a="c", sb=2)], check=False)
box(s, x0, bot - ph_, bwid, ph_, fill=SUR, anchor="m", paras=P("코다 8층", S("semi", 9.5, INK), a="c"), check=False)
line(s, x0 + bwid / 2, top + ph_, x0 + bwid / 2, ry, MUT, 0.75, tail="triangle")
line(s, x0 + bwid / 2, ry + rh_, x0 + bwid / 2, bot - ph_, MUT, 0.75, tail="triangle")
line(s, x0 + bwid, ry + rh_ - 0.12, x0 + bwid + 0.3, ry + rh_ - 0.12, MUT, 0.75)
line(s, x0 + bwid + 0.3, ry + rh_ - 0.12, x0 + bwid + 0.3, ry + 0.12, MUT, 0.75)
line(s, x0 + bwid + 0.3, ry + 0.12, x0 + bwid + 0.02, ry + 0.12, MUT, 0.75, tail="triangle")
text(s, x0 + bwid + 0.36, ry + rh_ / 2 - 0.1, 0.5, 0.2, P("× 8", S("semi", 10, INK)), wrap=False, check=False)
line(s, x0 - 0.42, ry + rh_ / 2, x0 - 0.02, ry + rh_ / 2, MUT, 0.75, tail="triangle")
text(s, x0 - 1.15, ry + rh_ / 2 - 0.2, 0.7, 0.4, [P("e 재주입", S("reg", 8.5, MUT), a="r"), P("매 반복", S("reg", 8.5, MUT), a="r")], check=False)
# 비교 표
tb = Table(s, ML, 4.68, [LX - ML] + [CWc + 0.25] * 2 + [CWc], [0.27] * 5)
rws = [("저장 층", ["112", "28", "28"]), ("논리 깊이", ["112", "28 × 4 = 112", "8 + 12 × 8 + 8 = 112"]),
       ("반복 횟수", ["—", "4회 (스택 전체)", "8회 (코어만)"]), ("입력 주입", ["—", "없음", "매 반복 e를 게이트로 주입"]),
       ("상태 초기화", ["—", "z₀ = x₀ (토큰 임베딩)", "z₀ = ξ (무작위)"])]
for r, (k, vals) in enumerate(rws):
    hot_ = r >= 2
    tb.cell(r, 0, P(k, S("semi", 9.5, INK)), anchor="m")
    for c, v in enumerate(vals, 1):
        tb.cell(r, c, P(v, S("reg", 9.5, INK if hot_ and c > 1 else MUT)), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75, side="T")
tb.finalize()
box(s, ML, 6.18, CW, 0.5, fill=SUR)
text(s, ML + 0.18, 6.33, 1.6, 0.2, P("THE GAP", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
text(s, LX, 6.29, CR - LX - 0.2, 0.28,
     P("반복 구간 · 입력 주입 · 상태 초기화가 동시에 달라, 두 계보의 성능 차이를 어느 설계 덕으로 돌릴지 알 수 없었다", S("semi", 11, INK)), check=False)

# ════════════════════════════════════════════════════════════════════
# 06 일반화 수식 + 세 축
# ════════════════════════════════════════════════════════════════════
s = body("논문은 루프 모델을 다섯 개 연산자로 일반화하고, 이를 세 개 설계 축으로 나눠 한 번에 하나씩만 바꿨다",
         src="주: Ouro는 P·W·C가 항등 함수인 특수 사례, Huginn은 다섯 연산자를 모두 가진 사례. 입력 쓰기 연산자는 Parcae 방식을 따른다\n출처: Huang et al. (2026) Sec. 2.2, Eq. 1–5, Sec. 3.4.2",
         active=1, notes="수식은 읽지 말고 '프렐류드 → 상태 초기화 → 입력 쓰기 → 공유 코어 반복 → 코다' 다섯 단계 흐름으로 설명합니다.")
LW_ = span(5)
exhibit(s, ML, 1.82, LW_, 2, "공유 반복 모델의 일반형", "(Eq. 1–5)")
box(s, ML, 2.38, LW_, 2.55, fill=SUR)
eqs = [("e = P(x₀)", "프렐류드 — 입력을 한 번 가공"), ("z₀ = φ(e, ξ)", "상태 초기화"), ("z̃ₜ = W(zₜ, e)", "입력 쓰기 — 매 반복 조건 주입"),
       ("zₜ₊₁ = R(z̃ₜ),  t = 0 … T−1", "공유 코어 — T번 반복"), ("h = C(z_T)", "코다 — 출력 공간으로 변환")]
for i, (eq, d) in enumerate(eqs):
    y = 2.52 + i * 0.47
    text(s, ML + 0.2, y, 2.55, 0.3, P(eq, S("med", 12.5, INK)), wrap=False, check=False)
    text(s, ML + 2.8, y + 0.03, LW_ - 2.95, 0.3, P(d, S("reg", 9.5, MUT)), check=False)
text(s, ML, 5.12, LW_, 0.18, P("입력 쓰기 연산자 W", T_LBL), wrap=False, check=False)
line(s, ML, 5.36, ML + LW_, 5.36, INK, 0.75)
text(s, ML, 5.48, LW_, 0.3, P("W(z, v) = α · z + δ · W_in v", S("med", 12.5, INK)), wrap=False, check=False)
text(s, ML, 5.86, LW_, 0.7, [P("δ = softplus(b_δ),  α = exp(−δ · exp(a)). 원소별 곱.", S("reg", 9.5, MUT), ls=1.35),
                             P("가운데 반복은 v = e(프렐류드 출력), 전체 반복은 v = x₀(토큰 임베딩).", S("reg", 9.5, MUT), ls=1.35)])
RX = cx(5) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("세 가지 설계 축", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
tb = Table(s, RX, 2.12, [0.5, 1.45, 2.05, RW - 4.75, 0.75], [0.34, 1.02, 1.02, 1.02])
hd = ["", "축", "무엇을 바꾸나", "비교한 선택지", "연산자"]
for c, h in enumerate(hd):
    tb.cell(0, c, P(h, S("semi", 9, MUT), a="r" if c == 4 else "l"), anchor="b", mb=0.05)
axes = [("Q1", "반복 구간", "어느 층을 반복하고, 앞뒤에 고유 층을 둘 것인가", "전체 반복 R28×4  vs  샌드위치 P8·R12×8·C8", "P, R, C"),
        ("Q2", "입력 주입", "매 반복마다 입력 조건을 다시 써 넣을 것인가", "쓰기 없음  vs  쓰기 있음 (가운데: e, 전체: x₀)", "W"),
        ("Q3", "잠재 상태", "상태를 어떻게 시작하고, 몇 갈래로 둘 것인가", "z₀ = e  vs  z₀ ~ N(0, I/d)  vs  H/L 2단 상태", "φ")]
for r, (q, a, w, o, op) in enumerate(axes, 1):
    tb.cell(r, 0, P(q, S("mono", 9, ACC)), anchor="m")
    tb.cell(r, 1, P(a, S("semi", 11.5, INK)), anchor="m")
    tb.cell(r, 2, P(w, S("reg", 10, INK), ls=1.35), anchor="m")
    tb.cell(r, 3, P(o, S("reg", 10, MUT), ls=1.35), anchor="m")
    tb.cell(r, 4, P(op, S("med", 11, INK), a="r"), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
text(s, RX, 5.48, RW, 1.1, [
    P("한 축을 바꿀 때 나머지 두 축과 저장 파라미터·논리 깊이·학습 토큰은 고정한다.", S("reg", 10.5, INK), ls=1.4, sa=6, bullet="–"),
    P("축 순서대로 쌓아 간다: Ouro → 샌드위치(Q1) → 입력 주입(Q2) → 상태 설계(Q3).", S("reg", 10.5, INK), ls=1.4, bullet="–")])

# ════════════════════════════════════════════════════════════════════
# 07 실험 조건
# ════════════════════════════════════════════════════════════════════
s = body("모든 비교는 저장 파라미터 730M, 논리 깊이 112층, 학습 토큰 336B로 맞춰 구조 차이만 남겼다",
         src="주: TPP = 파라미터당 학습 토큰 수. 평가는 greedy 디코딩, 채팅 템플릿 없음. shot 수는 논문 부록 B 기준\n출처: Huang et al. (2026) Sec. 3.1, 4.1, App. A–B",
         active=1, notes="비교 기준선 두 개(D28 = 저장량 동일, D112 = 깊이 동일)가 핵심입니다. 루프 모델은 이 둘 사이 어디에 오는지를 보게 됩니다.")
LW_ = span(7)
text(s, ML, 1.82, LW_, 0.18, P("학습 조건", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
kv_table(s, ML, 2.12, LW_, 1.55, [
    ("모델 규모", "저장 730M, 펼친 실행 기준 2.9B · hidden 1536 · 어텐션 24 query / 6 KV 헤드"),
    ("비교 기준선", "D28: 28층 일반 모델(저장량 동일) · D112: 112층 일반 모델(깊이 동일, 2.9B)"),
    ("데이터", "TxT360 — Common Crawl 스냅샷 99개와 큐레이션 소스 14종을 중복 제거"),
    ("학습", "시퀀스 8,192 · 스텝당 4.19M 토큰 · AdamW, 학습률 3종 중 최고 · 코사인 감쇠"),
    ("토큰 예산", [("42B · 84B · 168B · ", S("reg", 10, MUT)), ("336B", S("semi", 10, ACC)), (" (파라미터당 58–460 토큰). 본 비교는 336B", S("reg", 10, MUT))]),
    ("MoE 확장", "28층, 전문가 25개 top-2 · 저장 8.0B / 패스당 활성 0.79B · 500B 토큰"),
], rh=0.6)
RX = cx(7) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("평가 벤치마크 10종", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
bm = [("지식", [("ARC-Challenge", "0-shot"), ("HellaSwag", "0-shot"), ("MMLU", "5-shot"), ("TriviaQA", "5-shot")]),
      ("추론", [("BBH-CoT", "3-shot"), ("DROP", "3-shot")]),
      ("수학", [("GSM8K", "8-shot"), ("MATH500", "4-shot")]),
      ("코드", [("HumanEval+", "0-shot"), ("MBPP+", "3-shot")])]
nrows = sum(len(v) for _, v in bm)
tb = Table(s, RX, 2.12, [0.8, RW - 1.7, 0.9], [0.36] * nrows)
r = 0
for g, items in bm:
    for j, (nm, shot) in enumerate(items):
        tb.cell(r, 0, P(g if j == 0 else "", S("semi", 10, INK)), anchor="m")
        tb.cell(r, 1, P(nm, S("reg", 10, INK)), anchor="m")
        tb.cell(r, 2, P(shot, S("mono", 8.5, MUT), a="r"), anchor="m")
        r += 1
    tb.hline(r - 1, INK if g != "코드" else RUL, 0.5)
tb.hline(0, INK, 0.75, side="T")
tb.finalize()
text(s, RX, 5.85, RW, 0.6, P("이후 장의 차이(%p)는 모두 이 10개 벤치마크의 정확도·EM·F1·pass@1 점수 차이다.", S("reg", 9.5, MUT), ls=1.4))

# ════════════════════════════════════════════════════════════════════
# 08 Q1 반복 구간 — 차이 막대
# ════════════════════════════════════════════════════════════════════
s = body("가운데만 반복하는 샌드위치 구조는 MATH500을 20.8에서 32.8로 12점 올렸다 — 지식형 과제에서는 차이가 거의 없다",
         src="주: 저장 730M, 논리 깊이 112층, 336B 토큰(460 TPP). 두 모델 모두 입력 주입 없음. 과제군 순서로 재배열\n출처: Huang et al. (2026) Table 2, Fig. 5",
         active=2, notes="이 논문의 핵심 장. MATH500 막대 하나만 짚고, 지식 과제는 거의 0이라는 대비로 마무리합니다.")
cats = ["ARC-C", "HellaSwag", "MMLU", "TriviaQA", "BBH-CoT", "DROP", "MATH500", "GSM8K", "HumanEval+", "MBPP+"]
vals = [-0.94, 0.30, 0.95, 0.09, 2.47, 2.61, 12.00, 7.05, -1.22, 2.12]
CX, CY, CWd, CH = ML, 2.35, span(8), 3.55
VMIN, VMAX = -2.5, 13.5
PL = (0.02, 0.06, 0.96, 0.8)
exhibit(s, ML, 1.82, span(8), 2, "샌드위치 − 전체 반복, 벤치마크별 점수 차이", "(%p)")
legend_sq(s, ML + 5.2, 2.0, [("증가", NEU, None, None), ("감소", WHT, MUT, None), ("최대 효과", ACC, None, None)])
cd = CategoryChartData(); cd.categories = cats; cd.add_series("Δ", vals, number_format='+0.00;−0.00')
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = VMAX; ch.value_axis.minimum_scale = VMIN
axis_style(ch.category_axis, MUT, 9, line=INK)
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
pl = ch.plots[0]; pl.gap_width = 55
ser = pl.series[0]; ser.invert_if_negative = False
fill_of(ser.format, NEU)
for i, v in enumerate(vals):
    if i == 6:
        fill_of(ser.points[i].format, ACC)
    elif v < 0:
        fill_of(ser.points[i].format, WHT, line=MUT, lw=0.75)
dl = ser.data_labels; dl.show_value = True; dl.number_format = '+0.00;−0.00'; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(9); dl.font.color.rgb = rgb(INK)
pdl = ser.points[6].data_label
pdl.font.size, pdl.font.bold, pdl.font.color.rgb = Pt(10), True, rgb(ACC)
pdl.position = XL_LABEL_POSITION.OUTSIDE_END
chart_fonts(ch)
cc, bw_, vy, (PX, PY, PW, PH) = bar_geom(CX, CY, CWd, CH, PL, 10, 55, VMAX, VMIN)
gy = CY + CH + 0.05
for a, b, lab in ((0, 3, "지식"), (4, 5, "추론"), (6, 7, "수학"), (8, 9, "코드")):
    x1, x2 = cc(a) - bw_ / 2, cc(b) + bw_ / 2
    line(s, x1, gy, x2, gy, FNT, 0.75)
    text(s, x1, gy + 0.05, x2 - x1, 0.2, P(lab, S("mono", 8, MUT), a="c"), wrap=False, check=False)
for a in (3.5, 5.5, 7.5):
    xd = cc(0) + (cc(1) - cc(0)) * a
    line(s, xd, PY + 0.1, xd, CY + CH, LGT, 0.5, dash="dash")
sowhat(s, cx(8) + 0.25, 1.82, CR - cx(8) - 0.25, [
    ("수학·추론에서 크게 오른다", "MATH500 +12.00, GSM8K +7.05, DROP +2.61, BBH-CoT +2.47. MATH500과 BBH-CoT 우위는 토큰 예산 네 단계 모두에서 유지됐다."),
    ("지식 과제는 사실상 동률", "지식 4개 과제의 평균 차이는 +0.10이다. 반복 구조는 지식 저장량보다 계산 깊이에 작용한다."),
    ("해석: 앞뒤 고유 층이 핵심", "임베딩·출력 공간을 다루는 층은 한 번만 쓰고, 표현을 다듬는 가운데 층만 반복하는 분업이 효과를 낸다(발표자 해석).")])

# ════════════════════════════════════════════════════════════════════
# 09 Q1 — 112층과의 격차
# ════════════════════════════════════════════════════════════════════
s = body("샌드위치 구조는 GSM8K에서 네 배 큰 112층 일반 모델과의 격차를 9.3점에서 2.2점으로 줄였다",
         src="주: 28층 일반 = D28(730M), 112층 일반 = D112(2.9B). 두 루프 모델은 저장 730M, 336B 토큰\n출처: Huang et al. (2026) Table 2",
         active=2, notes="두 루프 모델이 '저장량이 같은 28층'과 '깊이가 같은 112층' 사이 어디에 있는지 보여 줍니다.")
mods = ["28층 일반", "Ouro 전체 반복", "샌드위치", "112층 일반"]
data = [("MATH500", [12.80, 20.80, 32.80, 47.60], 55, 3), ("GSM8K", [29.11, 54.97, 62.02, 64.22], 75, 4)]
CWd = span(4)
for k, (nm, vv, vmax, num) in enumerate(data):
    CX = cx(k * 4)
    CY, CH = 2.4, 3.6
    PL = (0.04, 0.08, 0.92, 0.78)
    exhibit(s, CX, 1.82, CWd, num, nm, "(정확도, %)")
    cd = CategoryChartData(); cd.categories = mods; cd.add_series(nm, vv, number_format='0.0')
    ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
    chart_base(ch, 9, MUT, plot_layout=PL)
    axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = vmax; ch.value_axis.minimum_scale = 0
    axis_style(ch.category_axis, MUT, 8.5, line=INK)
    pl = ch.plots[0]; pl.gap_width = 55
    ser = pl.series[0]
    fill_of(ser.format, NEU)
    fill_of(ser.points[2].format, ACC if nm == "GSM8K" else INK)
    fill_of(ser.points[3].format, WHT, line=FNT, lw=0.75, dash="dash")
    dl = ser.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(9); dl.font.color.rgb = rgb(INK)
    chart_fonts(ch)
    cc, bw_, vy, (PX, PY, PW, PH) = bar_geom(CX, CY, CWd, CH, PL, 4, 55, vmax)
    ref = vv[3]
    line(s, cc(0) - bw_ / 2, vy(ref), cc(3) + bw_ / 2, vy(ref), FNT, 0.5, dash="dash")
    g1, g2 = ref - vv[1], ref - vv[2]
    key = nm == "GSM8K"
    text(s, CX, CY + CH + 0.08, CWd, 0.2, P([("112층과의 격차   ", S("mono", 7.5, MUT, spc=0.4)), (f"Ouro −{g1:.2f}", S("reg", 9.5, MUT)),
                                            ("  →  ", S("reg", 9.5, MUT)), (f"샌드위치 −{g2:.2f}", S("semi", 9.5, ACC if key else INK))]), wrap=False, check=False)
sowhat(s, cx(8) + 0.25, 1.82, CR - cx(8) - 0.25, [
    ("GSM8K 격차의 76%를 메웠다", "Ouro와 112층 모델의 격차 9.25점 가운데 7.05점을 구조만 바꿔 줄였다. 남은 격차는 2.20점이다."),
    ("MATH500은 아직 멀다", "샌드위치 32.8 대 112층 47.6, 14.8점 차이다. 반복은 깊이를 흉내 내지만 독립 가중치 112층을 대체하지는 못한다."),
    ("저장 파라미터는 그대로", "두 루프 모델 모두 28개 블록만 저장한다. 늘어난 것은 토큰당 연산뿐이다.")])

# ════════════════════════════════════════════════════════════════════
# 10 Q2 입력 주입
# ════════════════════════════════════════════════════════════════════
s = body("매 반복마다 입력을 다시 써 넣으면 BBH-CoT가 6.6점 오르지만, MATH500은 3.6점 떨어진다 — 효과는 과제마다 갈린다",
         src="주: 가운데 반복 = 프렐류드 출력 e를 매 반복 주입, 전체 반복(Ouro) = 토큰 임베딩 x₀를 매 반복 주입. 336B 토큰\n출처: Huang et al. (2026) Table 3, Sec. 3.4.2",
         active=2, notes="입력 주입은 '공짜 이득'이 아니라는 점이 포인트. 수학 두 과제가 음수입니다.")
order = [("BBH-CoT", 6.63), ("HumanEval+", 5.49), ("MBPP+", 4.23), ("MMLU", 2.53), ("DROP", 1.39), ("TriviaQA", 0.82),
         ("HellaSwag", 0.36), ("ARC-C", -0.86), ("GSM8K", -2.51), ("MATH500", -3.60)]
CX, CY, CWd, CH = ML, 2.38, span(8), 4.2
PL = (0.16, 0.02, 0.76, 0.96)
VMIN, VMAX = -5, 8
exhibit(s, ML, 1.82, span(8), 5, "샌드위치 구조에서 입력 쓰기 있음 − 없음", "(%p)")
cd = CategoryChartData(); cd.categories = [a for a, _ in order]; cd.add_series("Δ", [b for _, b in order], number_format='+0.00;−0.00')
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
ch.category_axis.reverse_order = True
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = VMAX; ch.value_axis.minimum_scale = VMIN
axis_style(ch.category_axis, INK, 9.5, line=INK)
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
pl = ch.plots[0]; pl.gap_width = 60
ser = pl.series[0]; ser.invert_if_negative = False
fill_of(ser.format, NEU)
for i, (_, v) in enumerate(order):
    if i == 0:
        fill_of(ser.points[i].format, ACC)
    elif v < 0:
        fill_of(ser.points[i].format, WHT, line=MUT, lw=0.75)
dl = ser.data_labels; dl.show_value = True; dl.number_format = '+0.00;−0.00'; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(9); dl.font.color.rgb = rgb(INK)
pdl = ser.points[0].data_label
pdl.font.size, pdl.font.bold, pdl.font.color.rgb = Pt(10), True, rgb(ACC)
pdl.position = XL_LABEL_POSITION.OUTSIDE_END
chart_fonts(ch)
RX = cx(8) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("같은 실험을 전체 반복(Ouro)에 적용하면", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
tb = Table(s, RX, 2.12, [RW - 2.0, 1.0, 1.0], [0.34] + [0.34] * 5)
tb.cell(0, 0, P("벤치마크", S("semi", 9, MUT)), anchor="b", mb=0.05)
tb.cell(0, 1, P("샌드위치", S("semi", 9, MUT), a="r"), anchor="b", mb=0.05)
tb.cell(0, 2, P("Ouro", S("semi", 9, MUT), a="r"), anchor="b", mb=0.05)
for r, (nm, a, b) in enumerate([("BBH-CoT", "+6.63", "+1.80"), ("HumanEval+", "+5.49", "+2.44"), ("MBPP+", "+4.23", "+4.50"),
                                 ("MMLU", "+2.53", "+1.79"), ("MATH500", "−3.60", "−1.60")], 1):
    tb.cell(r, 0, P(nm, S("reg", 10, INK)), anchor="m")
    tb.cell(r, 1, P(a, S("reg", 10, INK), a="r"), anchor="m")
    tb.cell(r, 2, P(b, S("reg", 10, MUT), a="r"), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
text(s, RX, 4.35, RW, 2.3, [
    P("입력 주입은 지식 접근·문맥 참조형 과제에 주로 작용하고, 정량 추론에는 기여가 작다(논문 결론).", S("reg", 10.5, INK), ls=1.4, sa=8, bullet="–"),
    P("둘 다 주입해도 샌드위치가 Ouro보다 10개 중 8개 과제에서 높다. 뒤지는 것은 ARC-C와 HellaSwag뿐이다.", S("reg", 10.5, INK), ls=1.4, sa=8, bullet="–"),
    P("구조(Q1)가 수학을, 주입(Q2)이 추론·코드를 맡는 보완 관계다.", S("reg", 10.5, INK), ls=1.4, bullet="–")])

# ════════════════════════════════════════════════════════════════════
# 11 Q3 잠재 상태
# ════════════════════════════════════════════════════════════════════
s = body("잠재 상태를 무작위로 시작하거나 두 갈래(H/L)로 나눠도 일관된 이득은 없었다 — H/L은 MATH500을 7.2점 깎았다",
         src="주: 모든 변형은 샌드위치 구조 + 입력 주입 상태에서 비교. Δ는 z₀ = e 대비 차이(%p). 336B 토큰\n출처: Huang et al. (2026) Table 4, Fig. 7–8",
         active=2, notes="표의 코발트 셀(H/L의 MATH500 −7.20) 하나만 짚습니다. 무작위 초기화는 ARC-C에서만 눈에 띄게 좋습니다.")
TW = span(8)
cols = [1.75, 1.3, 1.3, 1.15, 1.3, TW - 6.8]
rowsd = [("ARC-C", 37.60, 40.94, 39.83), ("HellaSwag", 45.37, 45.47, 45.90), ("MMLU", 49.79, 48.50, 49.49),
         ("BBH-CoT", 54.94, 54.43, 55.12), ("TriviaQA", 29.42, 28.97, 30.17), ("DROP", 40.38, 40.63, 42.18),
         ("MATH500", 29.20, 27.40, 22.00), ("GSM8K", 59.51, 60.73, 57.32), ("HumanEval+", 34.15, 32.32, 35.37),
         ("MBPP+", 47.35, 45.24, 44.71)]
tb = Table(s, ML, 1.86, cols, [0.5] + [0.4] * 10)
hd = [("벤치마크", "l"), ("z₀ = e\n기준", "r"), ("z₀ ~ N(0, I/d)\n무작위", "r"), ("Δ", "r"), ("H/L\n공유 2단", "r"), ("Δ", "r")]
for c, (h, al) in enumerate(hd):
    tb.cell(0, c, P(h, S("semi", 9, MUT), a=al, ls=1.15), anchor="b", mb=0.05)
fmt = lambda d: ("+" if d >= 0 else "−") + f"{abs(d):.2f}"
for r, (nm, a, b, c_) in enumerate(rowsd, 1):
    d1, d2 = round(b - a, 2), round(c_ - a, 2)
    tb.cell(r, 0, P(nm, S("reg", 10, INK)), anchor="m")
    tb.cell(r, 1, P(f"{a:.2f}", S("reg", 10, INK), a="r"), anchor="m")
    tb.cell(r, 2, P(f"{b:.2f}", S("reg", 10, INK), a="r"), anchor="m")
    tb.cell(r, 3, P(fmt(d1), S("semi" if abs(d1) >= 1 else "reg", 10, INK if abs(d1) >= 1 else MUT), a="r"), anchor="m")
    tb.cell(r, 4, P(f"{c_:.2f}", S("reg", 10, INK), a="r"), anchor="m")
    key = nm == "MATH500"
    tb.cell(r, 5, P(fmt(d2), S("semi", 10, WHT) if key else S("semi" if abs(d2) >= 1 else "reg", 10, INK if abs(d2) >= 1 else MUT), a="r"), anchor="m")
    if key:
        tb.fill(r, 5, ACC)
    tb.fill(r, 1, SUR)
    tb.hline(r, RUL, 0.5)
tb.fill(0, 1, SUR)
tb.hline(0, INK, 0.75)
tb.finalize()
sowhat(s, cx(8) + 0.25, 1.82, CR - cx(8) - 0.25, [
    ("입력으로 시작 (z₀ = e)", "10개 중 6개 과제에서 무작위 시작보다 높다. 기본값으로 무난하다."),
    ("무작위 시작 (z₀ ~ N)", "ARC-C +3.34, GSM8K +1.22. 대신 MMLU·MATH500·코드 2종은 1점 넘게 떨어진다. 논문은 과제에 따라 갈리는 귀납 편향으로 본다."),
    ("H/L 2단 상태", "같은 코어로 저수준 3회·고수준 1회를 2주기, 총 8회 돌린다. 1점 넘게 오른 과제 3개, 떨어진 과제 3개로 일관된 이득이 없다.")],
    head_size=11, body_size=9.5)

# ════════════════════════════════════════════════════════════════════
# 12 축별 효과 매트릭스
# ════════════════════════════════════════════════════════════════════
s = body("세 축의 효과는 과제군마다 다르다 — 반복 구간은 수학, 입력 주입은 추론·코드에 작용하고, 상태 설계는 뚜렷한 이득이 없다",
         src="주: 과제군 평균 = 벤치마크별 차이(%p)의 단순 평균(발표자 계산). 지식 4종, 추론 = BBH-CoT·DROP, 수학 = MATH500·GSM8K, 코드 = HumanEval+·MBPP+\n출처: Huang et al. (2026) Table 2–4에서 계산",
         active=2, notes="세 축 결과를 한 장으로 요약. 코발트가 진할수록 효과가 큽니다. 음수는 흰 칸에 − 부호.")
cols = [3.4, 1.55, 1.55, 1.55, 1.55, CW - 9.6]
tb = Table(s, ML, 1.9, cols, [0.5] + [0.72] * 4)
hd = [("설계 선택 (비교 대상)", "l"), ("지식", "r"), ("추론", "r"), ("수학", "r"), ("코드", "r"), ("판정", "l")]
for c, (h, al) in enumerate(hd):
    tb.cell(0, c, P(h, S("semi", 9.5, MUT), a=al), anchor="b", mb=0.06, ml=0.14 if c == 5 else 0.06)
mat = [("Q1", "샌드위치 구조", "vs 전체 반복", [0.10, 2.54, 9.53, 0.45], "채택", "solid"),
       ("Q2", "입력 쓰기 있음", "vs 쓰기 없음 (샌드위치)", [0.71, 4.01, -3.06, 4.86], "조건부 채택", "outline"),
       ("Q3", "무작위 상태 시작", "vs z₀ = e", [0.43, -0.13, -0.29, -1.97], "과제별 선택", "muted"),
       ("Q3", "H/L 2단 상태", "vs z₀ = e", [0.80, 0.99, -4.70, -0.71], "비채택", "dashed")]


def shade(v):
    if v >= 8: return ACC
    if v >= 4: return "A9C2FF"
    if v >= 2: return "D3E0FF"
    if v >= 0.5: return "E3EAFB"
    if v >= 0: return "F7F8FA"
    return None


for r, (q, a, b, vv, verdict, kind) in enumerate(mat, 1):
    tb.cell(r, 0, [P([(q + "   ", S("mono", 8.5, ACC)), (a, S("semi", 12, INK))]), P(b, S("reg", 9.5, MUT), indent=0.38, sb=2)], anchor="m")
    for c, v in enumerate(vv, 1):
        f = shade(v)
        top_ = f == ACC
        tb.cell(r, c, P(fmt(v), S("semi" if top_ else "reg", 14 if top_ else 13, WHT if top_ else INK), a="r"), anchor="m", mr=0.16)
        if f:
            tb.fill(r, c, f)
    tb.cell(r, 5, P("", T_SMALL))
    tb.hline(r, WHT if r < 4 else RUL, 1 if r < 4 else 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
for r, (_, _, _, _, verdict, kind) in enumerate(mat, 1):
    x, y, w, h = tb.cell_xy(r, 5)
    tag(s, x + 0.14, y + (h - 0.26) / 2, 1.25, verdict, kind, h=0.26)
ly = 5.55
text(s, ML, ly, 3, 0.18, P("척도 — 과제군 평균 차이, %p", T_LBL), wrap=False, check=False)
scale = [("< 0", WHT), ("0–0.5", "F7F8FA"), ("0.5–2", "E3EAFB"), ("2–4", "D3E0FF"), ("4–8", "A9C2FF"), ("≥ 8", ACC)]
for i, (lab, f) in enumerate(scale):
    x0 = ML + i * 0.95
    box(s, x0, ly + 0.26, 0.9, 0.2, fill=f, line=RUL if f == WHT else None, lw=0.5)
    text(s, x0, ly + 0.5, 0.9, 0.18, P(lab, S("mono", 7.5, MUT), a="c"), wrap=False, check=False)
box(s, cx(6), ly, CR - cx(6), 1.1, fill=SUR, anchor="t", inset=0.18, paras=[
    P("논문이 MoE 실험에 쓴 조합", S("mono", 7.5, ACC, spc=0.6), sa=6),
    P("샌드위치 구조 + 프렐류드 입력 주입 + 무작위 상태 초기화", S("semi", 12, INK), sa=4),
    P("세 축을 함께 바꾼 조합이라 축별 기여는 dense 실험(Q1–Q3)으로만 읽어야 한다.", S("reg", 9.5, MUT), ls=1.35)], check=False)

# ════════════════════════════════════════════════════════════════════
# 13 MoE 전이
# ════════════════════════════════════════════════════════════════════
s = body("MoE에서도 샌드위치 구조가 Ouro를 10개 중 8개 과제에서 앞섰고, GSM8K에서는 112층 일반 MoE까지 넘어섰다",
         src="주: 루프 MoE 2종은 저장 8.0B·패스당 활성 0.79B(펼치면 활성 3.2B), 112층 일반 MoE는 저장 32.0B·활성 3.2B. 500B 토큰. 부하 지표 1.0 = 완전 균등\n출처: Huang et al. (2026) Table 5, Sec. 4.3, Fig. 10, 13",
         active=3, notes="MoE에서는 112층 일반 모델과의 격차가 크게 줄었다는 점(4.96 → 1.71)을 함께 말합니다.")
cats = ["MATH500", "GSM8K", "DROP", "MMLU", "HumanEval+"]
ser_d = [("112층 일반 MoE", [53.40, 80.82, 56.81, 67.13, 56.10]), ("Ouro MoE", [49.80, 78.92, 57.70, 64.03, 48.17]),
         ("샌드위치 MoE", [53.40, 83.62, 59.65, 66.81, 49.39])]
CX, CY, CWd, CH = ML, 2.4, span(8), 3.95
PL = (0.02, 0.08, 0.96, 0.82)
exhibit(s, ML, 1.82, span(8), 6, "MoE 모델별 점수, 주요 5개 과제", "(%)")
legend_sq(s, ML + 4.4, 2.0, [("112층 일반 MoE", WHT, FNT, "dash"), ("Ouro MoE", NEU, None, None), ("샌드위치 MoE", INK, None, None)])
cd = CategoryChartData(); cd.categories = cats
for nm, vv in ser_d:
    cd.add_series(nm, vv, number_format='0.0')
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = 92; ch.value_axis.minimum_scale = 0
axis_style(ch.category_axis, MUT, 9, line=INK)
pl = ch.plots[0]; pl.gap_width = 70; pl.overlap = -8
cols_s = [(WHT, FNT, "dash"), (NEU, None, None), (INK, None, None)]
for k, ser in enumerate(pl.series):
    f, ln, dsh = cols_s[k]
    fill_of(ser.format, f, line=ln, lw=0.75, dash=dsh)
    dl = ser.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(8); dl.font.color.rgb = rgb(MUT if k < 2 else INK)
gs = pl.series[2]
fill_of(gs.points[1].format, ACC)
pdl = gs.points[1].data_label
pdl.font.size, pdl.font.bold, pdl.font.color.rgb = Pt(9), True, rgb(ACC)
pdl.position = XL_LABEL_POSITION.OUTSIDE_END
chart_fonts(ch)
RX = cx(8) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("112층 일반 모델과의 평균 격차", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
line(s, RX, 2.09, CR, 2.09, INK, 0.75)
for i, (lab, v) in enumerate([("Dense (730M)", "4.96"), ("MoE (8.0B)", "1.71")]):
    x0 = RX + i * RW / 2
    text(s, x0, 2.2, RW / 2, 0.18, P(lab, S("reg", 9, MUT)), wrap=False, check=False)
    text(s, x0, 2.4, RW / 2 - 0.1, 0.6, P(v + "점", S("light", 30, INK, spc=-0.6)), check=False)
text(s, RX + RW / 2 - 0.3, 2.55, 0.3, 0.3, P("→", S("reg", 14, MUT)), wrap=False, check=False)
text(s, RX, 3.25, RW, 0.18, P("전문가 부하 불균형 (1.0 = 균등, 낮을수록 균형)", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
line(s, RX, 3.52, CR, 3.52, INK, 0.75)
lb = [("샌드위치 MoE", 1.571, INK), ("112층 일반 MoE", 1.652, NEU), ("Ouro MoE", 1.899, NEU)]
for i, (lab, v, col) in enumerate(lb):
    y = 3.68 + i * 0.38
    text(s, RX, y, 1.45, 0.22, P(lab, S("reg", 9.5, INK)), wrap=False, check=False)
    w = (RW - 2.15) * (v - 1.0) / 1.0
    box(s, RX + 1.5, y + 0.05, w, 0.14, fill=col)
    text(s, RX + 1.55 + w, y, 0.6, 0.22, P(f"{v:.3f}", S("mono", 8.5, INK)), wrap=False, check=False)
text(s, RX, 4.95, RW, 1.7, [
    P("샌드위치 MoE는 반복마다 다른 전문가를 고른다. 2–8회차 전문가를 1회차 선택으로 고정하면 6개 점검 과제 모두에서 정확도가 떨어진다.", S("reg", 10, INK), ls=1.4, sa=6, bullet="–"),
    P("112층 일반 MoE는 10개 중 7개 과제에서 여전히 앞서고, 저장 파라미터는 네 배다.", S("reg", 10, INK), ls=1.4, bullet="–")])

# ════════════════════════════════════════════════════════════════════
# 14 Inkling 2 Mini와 비교
# ════════════════════════════════════════════════════════════════════
s = body("Inkling 2 Mini도 ‘앞뒤는 한 번, 가운데 12층만 반복’하는 샌드위치 구조다 — 다른 점은 반복 횟수와 패스 간 정보 전달 방식이다",
         src="주: 논문과 Inkling 2 Mini의 공식 연관은 확인되지 않았다. 공개 자료를 바탕으로 발표자가 정리한 비교\n출처: Huang et al. (2026) Table 1, Sec. 4.1; Thinking Machines, Inkling 2 Mini 모델 카드·Hugging Face 블로그(2026.11.20)",
         active=3, notes="발표 동기로 돌아오는 장. '같은 샌드위치' 행을 먼저 짚고, 반복 횟수 8회 vs 3회의 차이를 토론 질문으로 넘깁니다.")
cols = [2.0, 3.9, 3.9, CW - 9.8]
rws = [("반복 구간", "프렐류드 8층 → 코어 12층 → 코다 8층", "앞 6층(L0–5) → 코어 12층(L6–17) → 뒤 6층(L18–23)", ("같은 샌드위치", "solid")),
       ("반복 횟수", "8회", "3회 (연구용 모델은 1–3회 가변)", ("Inkling이 적음", "muted")),
       ("저장 층 / 논리 깊이", "28층 / 112", "24층 / 48", ("—", None)),
       ("패스 간 정보 전달", "매 반복 프렐류드 출력 e를 게이트로 주입", "이전 패스 출력에서 메시지를 읽음(rank-64 게이트 4개), 방문마다 KV·conv 상태 별도", ("방식 다름", "muted")),
       ("FFN", "Dense SwiGLU (MoE 실험: 전문가 25개 중 2개)", "MoE — 전문가 128개 중 8개", ("둘 다 MoE 가능", "muted")),
       ("규모", "저장 0.73B (MoE 실험 8.0B)", "총 26.4B · 활성 3.4B · 실효 활성 5.4B", ("—", None))]
tb = Table(s, ML, 1.86, cols, [0.42] + [0.66] * len(rws))
for c, h in enumerate(["항목", "논문 — Huginn 계열 (P8 · R12×8 · C8)", "Inkling 2 Mini", "비교"]):
    tb.cell(0, c, P(h, S("semi", 9.5, MUT)), anchor="b", mb=0.06)
for r, (k, a, b, _) in enumerate(rws, 1):
    tb.cell(r, 0, P(k, S("semi", 10.5, INK)), anchor="m")
    tb.cell(r, 1, P(a, S("reg", 10, INK), ls=1.3), anchor="m")
    tb.cell(r, 2, P(b, S("reg", 10, INK), ls=1.3), anchor="m")
    tb.cell(r, 3, P("", T_SMALL))
    tb.hline(r, RUL, 0.5)
    if r == 1:
        for c in range(4):
            tb.fill(r, c, "F5F8FF")
tb.hline(0, INK, 0.75)
tb.finalize()
for r, (_, _, _, (lab, kind)) in enumerate(rws, 1):
    x, y, w, h = tb.cell_xy(r, 3)
    if kind:
        tag(s, x + 0.08, y + (h - 0.26) / 2, 1.4, lab, kind, h=0.26)
    else:
        text(s, x + 0.08, y + h / 2 - 0.1, 1, 0.2, P(lab, S("reg", 10, FNT)), wrap=False, check=False)
text(s, ML, 6.42, CW, 0.3, P([("읽는 법  ", S("mono", 7.5, ACC, spc=0.6)),
                              ("논문이 지지한 ‘가운데 반복’ 원칙은 실제 출시 모델에도 들어가 있다. 반복 횟수를 줄인 대신 패스마다 상태를 따로 두고 메시지를 주고받는 쪽을 택했다.", S("reg", 10, INK))]), check=False)

# ════════════════════════════════════════════════════════════════════
# 15 한계 + Part II
# ════════════════════════════════════════════════════════════════════
s = body("결론은 730M 한 규모·단일 시드에서 나왔다 — 후속 Part II는 고정점 관점에서 학습·추론 비용을 줄이는 쪽으로 나아간다",
         src="주: Part II 수치는 초록 기준. 고정점 = 반복을 더 해도 상태가 거의 변하지 않는 지점\n출처: Huang et al. (2026) Sec. 5–6; Huang et al. (2026), Part II: Rethinking at Fixed Points, arXiv 2610.06833",
         active=3, notes="한계 3개를 빠르게 말하고, Part II는 '수렴하면 경로는 상관없다'는 한 문장으로 소개합니다.")
LW_ = span(6) - 0.1
sowhat(s, ML, 1.82, LW_, [
    ("규모 하나, 시드 하나", "730M dense와 8.0B MoE만 실험했다. 스케일링 법칙은 세우지 않았고, 반복 실험과 오차 막대가 없다."),
    ("MoE 비교는 세 축을 동시에 바꿨다", "구조·주입·초기화를 한꺼번에 바꿔, MoE에서의 축별 기여는 분리되지 않는다."),
    ("더 깊은 반복으로의 외삽은 미검증", "학습 때보다 더 많이 반복할 때의 성능, 시작점이 달라도 같은 상태로 수렴하는지는 측정하지 않았다.")],
    label="LIMITATIONS")
RX = cx(6) + 0.1
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("NEXT — PART II: RETHINKING AT FIXED POINTS", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
line(s, RX, 2.09, CR, 2.09, INK, 0.75)
text(s, RX, 2.2, RW, 0.6, P("상태가 고정점에 가까워질수록, 그곳에 ‘어떻게’ 도달했는지는 덜 중요해진다.", S("semi", 13, INK), ls=1.25))
tb = Table(s, RX, 2.95, [1.0, RW - 2.2, 1.2], [0.5] * 6)
pt2 = [("학습", "잘린 역전파 — 반복 경로 전체를 역전파하지 않아도 된다", "—"),
       ("추론", "마지막 반복의 KV를 공유해 KV 캐시를 줄인다", "손실 거의 없음"),
       ("증류", "고정점을 흉내 내는 학생 모델", "prefill 1.79배"),
       ("RL", "저장한 롤아웃 상태로 기울기 계산", "2배 빠름"),
       ("설계", "학습된 깊이 사전분포 · 직교 입력 주입", "100M–1.6B 개선"),
       ("1.6B", "학습된 사전분포 + 3배 작은 KV 캐시", "전체 캐시와 동급")]
for r, (k, d, v) in enumerate(pt2):
    key = r == 2
    tb.cell(r, 0, P(k, S("semi", 10, INK)), anchor="m")
    tb.cell(r, 1, P(d, S("reg", 9.5, MUT), ls=1.3), anchor="m")
    tb.cell(r, 2, P(v, S("semi", 10, ACC) if key else S("reg", 10, INK), a="r"), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.finalize()

# ════════════════════════════════════════════════════════════════════
# 16 토론
# ════════════════════════════════════════════════════════════════════
s = body("토론 — 반복 횟수, 보이지 않는 계산, 수학 편중, 하드웨어 적합성 네 가지를 함께 짚어 보고 싶다",
         src="주: 질문 2의 인용은 Mira Murati의 Inkling 2 Mini 공개 게시물(2026.11)\n출처: " + SRC_P1 + "; Thinking Machines, Inkling 2 Mini 모델 카드",
         kicker="DISCUSSION", notes="청중과 함께 고를 질문. 시간이 부족하면 1번과 2번만 다룹니다.")
cols = [0.55, 3.9, CW - 5.45, 1.0]
qs = [("반복 횟수 T는 얼마가 적당한가?", "논문은 8회, Inkling 2 Mini는 3회다. 반복이 늘면 토큰당 연산과 지연이 비례해 는다. Part II의 고정점 관점은 ‘수렴하면 멈추는’ 가변 깊이를 시사한다.", "p.14–15"),
      ("보이지 않는 계산은 감시할 수 있는가?", "루프는 추론 토큰 없이 계산을 늘린다. Thinking Machines는 이 규모에서는 사고 과정을 감시할 수 있지만 앞으로도 그렇다는 보장은 없다고 밝혔다.", "p.4"),
      ("왜 수학에서만 크게 오르는가?", "반복 구조의 효과는 MATH500·GSM8K에 몰리고 지식 과제에서는 0에 가깝다. 반복이 ‘기억’이 아니라 ‘반복 계산’을 늘린다는 가설로 설명되는가?", "p.8, 12"),
      ("메모리가 병목인 기기에 더 유리한가?", "28개 블록 저장으로 112층 연산을 한다. 노트북·엣지 추론에는 유리하지만, 토큰당 지연은 반복 횟수만큼 늘어난다.", "p.4, 7")]
tb = Table(s, ML, 1.86, cols, [0.38] + [0.98] * 4)
for c, (h, al) in enumerate([("#", "l"), ("질문", "l"), ("왜 중요한가", "l"), ("근거 쪽", "r")]):
    tb.cell(0, c, P(h, S("semi", 9.5, MUT), a=al), anchor="b", mb=0.06)
for r, (q, why, pg_) in enumerate(qs, 1):
    tb.cell(r, 0, P(f"0{r}", S("mono", 10, ACC)), anchor="m")
    tb.cell(r, 1, P(q, S("semi", 13, INK), ls=1.25), anchor="m")
    tb.cell(r, 2, P(why, S("reg", 10, MUT), ls=1.4), anchor="m")
    tb.cell(r, 3, P(pg_, S("mono", 9, INK), a="r"), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()

# ════════════════════════════════════════════════════════════════════
# 17 부록
# ════════════════════════════════════════════════════════════════════
s = body("부록 — 용어·표기 정의와 참고 문헌", kicker="APPENDIX", src="출처: 각 논문 원문, Thinking Machines 공개 자료",
         notes="질문이 나오면 참고하는 장. 발표 중에는 넘깁니다.")
colw3 = (CW - 2 * 0.4) / 3
blocks3 = [
    ("A1", "용어", [("논리 깊이", "토큰 하나가 거치는 블록 실행 횟수. 반복을 펼쳐 센다."),
                  ("저장 파라미터", "메모리에 실제로 올라가는 가중치 수. 반복해도 늘지 않는다."),
                  ("TPP", "파라미터당 학습 토큰 수. 336B 토큰 ÷ 730M ≈ 460."),
                  ("입력 주입", "매 반복마다 입력 조건(e 또는 x₀)을 상태에 다시 써 넣는 연산 W."),
                  ("H/L 상태", "같은 코어로 저수준 갱신을 여러 번, 고수준 갱신을 한 번씩 번갈아 수행.")]),
    ("A2", "표기", [("D28 / D112", "28층·112층 일반 트랜스포머 기준선."),
                  ("R28 × 4", "28층 스택 전체를 4회 반복(Ouro 계열)."),
                  ("P8 · R12 × 8 · C8", "프렐류드 8층, 코어 12층 8회, 코다 8층(Huginn 계열)."),
                  ("x₀ / e", "토큰 임베딩 / 프렐류드 출력."),
                  ("z₀ / ξ", "초기 잠재 상태 / 무작위 잡음.")]),
    ("A3", "참고 문헌", ["Huang et al. (2026). Towards Looped Models Done Right, Part I. arXiv 2610.23036",
                       "Huang et al. (2026). Part II: Rethinking at Fixed Points. arXiv 2610.06833",
                       "Zhu et al. (2025). Ouro. arXiv 2510.25741",
                       "Geiping et al. (2025). Huginn. arXiv 2502.05171",
                       "Thinking Machines (2026). Inkling 2 Mini 모델 카드",
                       "코드: github.com/ifm-ai/xllm-loop"])]
for i, (code, title, items) in enumerate(blocks3):
    x = ML + i * (colw3 + 0.4)
    text(s, x, 1.82, colw3, 0.2, P([(code + "   ", S("mono", 8, ACC)), (title, S("semi", 12, INK))]), wrap=False, check=False)
    line(s, x, 2.12, x + colw3, 2.12, INK, 0.75)
    yy = 2.26
    for val in items:
        if isinstance(val, str):
            hgt = _check_fit(P(val, S("reg", 9.5, INK), ls=1.4, bullet="–"), colw3, 9) / 72 + 0.04
            text(s, x, yy, colw3, hgt, P(val, S("reg", 9.5, INK), ls=1.4, bullet="–"))
            yy += hgt + 0.12
        else:
            k, v = val
            kw_ = 1.35
            text(s, x, yy, kw_, 0.22, P(k, S("semi", 9.5, INK)), check=False)
            hgt = _check_fit(P(v, S("reg", 9.5, MUT), ls=1.4), colw3 - kw_ - 0.05, 9) / 72 + 0.04
            text(s, x + kw_ + 0.05, yy, colw3 - kw_ - 0.05, hgt, P(v, S("reg", 9.5, MUT), ls=1.4))
            yy += max(hgt, 0.24) + 0.14
            line(s, x, yy - 0.07, x + colw3, yy - 0.07, LGT, 0.5)

# ════════════════════════════════════════════════════════════════════
# 18 뒤표지
# ════════════════════════════════════════════════════════════════════
s = D.slide("01 표지", notes="질의응답.")
for ph in list(s.placeholders):
    ph._element.getparent().remove(ph._element)
text(s, ML, 2.45, span(8), 1.3, P("질문과 토론", S("semi", 40, INK, spc=-1.0), ls=1.1), check=False)
text(s, ML, 3.45, span(7), 0.8, P("가운데만 반복하라 — 같은 가중치로 더 깊게 생각하는 모델을 만드는 첫 번째 설계 원칙", S("reg", 14, MUT), ls=1.4))
back = [("PAPER", "arXiv 2610.23036 · 2610.06833"), ("CODE", "github.com/ifm-ai/xllm-loop"), ("PRESENTER", "발표자 이름 · 2026년 12월")]
for i, (k, v) in enumerate(back):
    text(s, cx(i * 4), 6.1, span(4), 0.18, P(k, T_LBL), wrap=False, check=False)
    text(s, cx(i * 4), 6.32, span(4), 0.45, P(v, S("reg", 10, INK), ls=1.3), check=False)

out = os.path.join(HERE, "looped-models-done-right.pptx")
D.save(out)
print("saved", out, "slides:", len(D.prs.slides))
print("\n".join(WARN) if WARN else "no overflow warnings")
