# -*- coding: utf-8 -*-
"""논문 리뷰 덱: Huginn (Scaling up Test-Time Compute with Latent Reasoning), 컨설팅 정밀그리드 템플릿.
실행: python3 build.py  → huginn-recurrent-depth.pptx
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

SECTIONS = ["왜 반복 깊이인가", "구조와 학습", "결과", "활용과 해석"]

D = Deck(THEME)
D.prs.core_properties.title = "Huginn 논문 리뷰"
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
                  ML, 4.15, span(7), 0.8, 14, "reg", MUT, ls=1.35, prompt="부제: 목적, 대상, 범위")
lo_body = D.layouts["02 본문 · 액션 타이틀"]
style_placeholder(_ph(lo_body, PP_PLACEHOLDER.TITLE)[0], ML, 0.62, CW, 0.86, 22, "semi", INK,
                  spc=-0.3, ls=1.08, prompt="결론을 한 문장으로 쓴 액션 타이틀 (최대 2줄)")
lo_div = D.layouts["03 간지"]
style_placeholder(_ph(lo_div, PP_PLACEHOLDER.TITLE)[0], cx(5), 2.55, span(7), 0.75, 36, "semi", INK,
                  spc=-0.8, ls=1.0, prompt="섹션 제목")
style_placeholder(_ph(lo_div, PP_PLACEHOLDER.BODY)[0], cx(5), 3.45, span(6), 0.85, 13, "reg", MUT,
                  ls=1.4, prompt="섹션의 핵심 결론 1~2문장")

sc = D.scratch()
DOC = "PAPER REVIEW  ·  HUGINN  ·  2026.12"
# 본문 레이아웃 장식
D.move_to_layout(line(sc, ML, 1.56, CR, 1.56, INK, 0.75), "02 본문 · 액션 타이틀")
for lname in ("02 본문 · 액션 타이틀", "03 간지", "04 빈 화면"):
    D.move_to_layout(line(sc, ML, 6.84, CR, 6.84, RUL, 0.5), lname)
    D.move_to_layout(text(sc, CR - 4.6, 6.93, 4.0, 0.2, P(DOC, S("mono", 7, FNT, spc=0.4), a="r"),
                          wrap=False, check=False), lname)
    D.move_to_layout(D.field_box(sc.shapes, CR - 0.5, 6.92, 0.5, 0.2, S("mono", 8, INK)), lname)
# 표지 레이아웃 장식
D.move_to_layout(text(sc, ML, 0.55, 5, 0.22, P([("HUGINN", S("monob", 8.5, INK, spc=1.2)),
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
SRC_P1 = "Geiping et al. (2025), Scaling up Test-Time Compute with Latent Reasoning, arXiv 2502.05171"


def kv_table(s, x, y, w, kw, rows, rh=0.44, ks=None, vs=None):
    """키-값 표: 0.5pt 회색 행 구분, 상단 잉크 룰."""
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
s = D.slide("01 표지", notes="표지. 우측 막대는 ARC-Easy 정확도를 반복 횟수(1, 4, 8, 16, 32회)별로 그린 것입니다.")
fill_tf(s.shapes.title.text_frame, P("토큰을 늘리지 않고\n더 오래 생각하는 모델", S("semi", 40, INK, spc=-1.0), ls=1.04))
fill_tf(s.placeholders[1].text_frame, P("논문 리뷰: Scaling up Test-Time Compute with Latent Reasoning,\nA Recurrent Depth Approach (Geiping 외, 2025)", S("reg", 14, MUT), ls=1.35))
text(s, ML, 2.1, 6, 0.2, P("PAPER REVIEW  ·  HUGINN-0125", S("mono", 8.5, ACC, spc=1.0)), wrap=False, check=False)
sticker(s, "STUDY SESSION · 논문 발표")
mk = [("1회", 34.89), ("4회", 49.07), ("8회", 65.11), ("16회", 69.49), ("32회", 69.91)]
mx0, mw, base, mh = cx(8) + 0.1, CR - cx(8) - 0.1, 4.55, 2.55
bw = (mw - 4 * 0.18) / 5
for i, (lab, v) in enumerate(mk):
    h = mh * v / 69.91
    xx = mx0 + i * (bw + 0.18)
    box(s, xx, base - h, bw, h, fill=ACC if i == 4 else NEU)
    text(s, xx - 0.2, base - h - 0.24, bw + 0.4, 0.18, P(f"{v:.1f}", S("mono", 7.5, ACC if i == 4 else INK), a="c"), wrap=False, check=False)
    text(s, xx - 0.2, base + 0.06, bw + 0.4, 0.18, P(lab, S("reg", 7.5, FNT), a="c"), wrap=False, check=False)
line(s, mx0 - 0.05, base, CR, base, INK, 0.75)
text(s, mx0, base + 0.28, mw, 0.18, P("ARC-Easy 정확도(%), 추론 시 반복 횟수별", S("reg", 7.5, FNT)), wrap=False, check=False)
meta = [("PAPER", "arXiv 2502.05171 (v2, 2025.02)"), ("AUTHORS", "J. Geiping 외 8인 · ELLIS, UMD, LLNL"),
        ("PRESENTER", "발표자 이름"), ("DATE", "2026년 12월")]
for i, (k, v) in enumerate(meta):
    text(s, cx(i * 3), 6.1, span(3), 0.18, P(k, T_LBL), wrap=False, check=False)
    text(s, cx(i * 3), 6.32, span(3), 0.25, P(v, S("reg", 10, INK)), check=False)

# ════════════════════════════════════════════════════════════════════
# 02 요약
# ════════════════════════════════════════════════════════════════════
s = body("요약: 같은 블록을 여러 번 돌려 잠재 공간에서 생각하게 하면, 추론 토큰 없이도 반복 횟수만큼 성능이 오른다",
         src="주: GSM8K CoT는 flexible 기준, 시스템 프롬프트 사용. 실효 깊이 = 2 + 4 × 반복 횟수 + 2\n출처: " + SRC_P1,
         kicker="EXECUTIVE SUMMARY", notes="문제(토큰으로 생각하기의 비용), 방법(반복 블록), 결과(반복할수록 오름) 순서로 2~3분.")
text(s, cx(0), 1.8, 0.6, 0.18, P("#", T_LBL), wrap=False, check=False)
text(s, cx(1), 1.8, 3, 0.18, P("핵심 메시지", T_LBL), wrap=False, check=False)
text(s, cx(9), 1.8, span(3), 0.18, P("핵심 수치", T_LBL, a="r"), wrap=False, check=False)
line(s, ML, 2.04, CR, 2.04, RUL, 0.5)
rows = [
    ("요즘 추론 모델은 생각을 토큰으로 길게 써서 연산을 늘린다. 이 논문은 같은 블록을 반복해 토큰 없이 잠재 공간에서 더 오래 생각하게 한다.",
     "추론 전용 학습 데이터가 필요 없고 긴 컨텍스트도 필요 없다. 저자들은 말로 옮기기 어려운 추론도 담을 수 있다고 본다.",
     "3.5B", "파라미터 수, 학습 토큰 800B"),
    ("모델은 앞 2층, 반복 블록 4층, 뒤 2층으로 8층뿐이다. 블록을 32번 돌리면 실효 깊이가 132층이 된다.",
     "학습 때 반복 횟수를 매번 무작위로 뽑고(평균 33회) 마지막 8회만 역전파한다. 그래서 추론 때 반복 횟수를 바꿔도 작동한다.",
     "132층", "8개 층으로 만든 실효 깊이 (32회 반복)"),
    ("반복을 늘릴수록 성능이 오른다. GSM8K CoT는 반복 1회에서 0점, 32회에서 42.1점이고, 연산량으로는 50B 모델 수준까지 쓸 수 있다.",
     "수학과 코드에서는 최신 OLMo-2를 뺀 7B급 공개 모델을 모두 앞섰다. 별도 학습 없이 조기 종료와 KV 캐시 공유도 된다.",
     "0 → 42.1", "GSM8K CoT 정확도, 반복 1회 → 32회"),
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
     P([("파라미터 수, 추론 토큰 수에 이어 반복 깊이가 세 번째 확장 축이 될 수 있다", S("semi", 11, INK)), ("   p.9", S("reg", 9, MUT))]), check=False)

# ════════════════════════════════════════════════════════════════════
# 03 목차
# ════════════════════════════════════════════════════════════════════
s = body("목차", kicker="CONTENTS", notes="동기, 구조와 학습, 결과, 활용과 해석 순서.")
secs = [("01", "왜 반복 깊이인가", "토큰으로 생각하기의 비용, 반복 깊이 연구의 계보", "04"),
        ("02", "구조와 학습", "프렐류드·반복 블록·코다 구조, 무작위 반복 학습, 대규모 학습에서의 실패와 해결", "06"),
        ("03", "결과", "반복 횟수별 성능, 다른 공개 모델과의 비교, 같은 조건의 고정 깊이 모델과의 비교", "09"),
        ("04", "활용과 해석", "별도 학습 없이 되는 기능, 잠재 공간 궤적, 한계와 이후 연구, 토론 질문", "12"),
        ("A", "부록", "용어 정의, 읽을 부분 안내, 참고 문헌", "17")]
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
# 04 CoT vs 반복 깊이
# ════════════════════════════════════════════════════════════════════
s = body("추론 연산을 늘리는 지금의 주류는 생각을 토큰으로 길게 쓰는 방식이다. 이 논문은 토큰 대신 반복으로 연산을 늘린다",
         src="주: 오른쪽 열의 장점은 저자들의 주장이며, 마지막 행(말로 옮기기 어려운 추론)은 이 논문에서 직접 검증하지 않았다\n출처: Geiping et al. (2025) Sec. 1~2",
         active=0, notes="왼쪽은 o1, R1 같은 긴 CoT 방식. 오른쪽이 이 논문. 행마다 한 줄씩만 읽습니다.")
cols = [2.2, (CW - 2.2) / 2, (CW - 2.2) / 2]
rws = [("연산을 늘리는 법", "풀이 과정을 토큰으로 길게 생성한다", "같은 블록을 더 많이 반복한다"),
       ("학습 데이터", "분야별로 긴 풀이 예시를 만들어 학습해야 한다", "일반 사전학습 데이터를 그대로 쓴다"),
       ("메모리", "아주 긴 컨텍스트 창과 특수한 병렬화가 필요하다", "짧은 컨텍스트로도 연산을 늘릴 수 있다"),
       ("학습 효율", "파라미터가 많을수록 장치 간 통신이 늘어난다", "파라미터당 연산이 많아 통신 부담이 작다"),
       ("담을 수 있는 추론", "말로 쓸 수 있는 추론", "공간 감각, 물리 직관처럼 말로 옮기기 어려운 추론도 가능")]
tb = Table(s, ML, 1.9, cols, [0.42] + [0.66] * len(rws))
for c, h in enumerate(["", "긴 CoT (생각을 토큰으로 쓰기)", "반복 깊이 (이 논문)"]):
    tb.cell(0, c, P(h, S("semi", 10.5, ACC if c == 2 else MUT)), anchor="b", mb=0.06)
for r, (k, a, b) in enumerate(rws, 1):
    tb.cell(r, 0, P(k, S("semi", 11, INK)), anchor="m")
    tb.cell(r, 1, P(a, S("reg", 11, MUT), ls=1.3), anchor="m")
    tb.cell(r, 2, P(b, S("reg", 11, INK), ls=1.3), anchor="m")
    tb.fill(r, 2, "F5F8FF")
    tb.hline(r, RUL, 0.5)
tb.fill(0, 2, "F5F8FF")
tb.border(0, 2, "T", ACC, 3)
tb.hline(0, INK, 0.75)
tb.finalize()
box(s, ML, 5.95, CW, 0.62, fill=SUR)
text(s, ML + 0.18, 6.15, 2.0, 0.2, P("THIRD AXIS", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
text(s, cx(2) + 0.2, 6.1, span(9), 0.3,
     P("저자들은 반복 깊이가 CoT와 경쟁하는 방식이 아니라 파라미터 확장, 토큰 확장과 함께 쓰는 세 번째 축이라고 본다", S("semi", 11, INK)), check=False)

# ════════════════════════════════════════════════════════════════════
# 05 계보
# ════════════════════════════════════════════════════════════════════
s = body("반복 깊이는 새 아이디어가 아니다. 이 논문의 기여는 작은 알고리즘 실험에서 쓰던 기법을 3.5B 언어 모델 규모로 처음 키운 것이다",
         src="주: 연도는 각 논문 공개 시점 기준. 이후 연구는 이 논문을 인용하거나 비교한 대표 사례\n출처: Geiping et al. (2025) Sec. 8; Zhu et al. (2025); Huang et al. (2026)",
         active=0, notes="왼쪽 다섯 점이 앞선 연구, 코발트 점이 이 논문, 오른쪽이 이후 연구입니다.")
tl = [("2019", "Universal Transformer", "층 하나를 반복 적용하는 구조를 처음 제안", False),
      ("2019", "ALBERT", "층 가중치 공유를 큰 모델에 적용", False),
      ("2021~22", "Deep Thinking", "무작위 반복 횟수 학습, 매 반복 입력 재주입", False),
      ("2023", "Looped Transformer 이론", "반복 구조의 표현력과 알고리즘 학습 분석", False),
      ("2025", "Huginn (이 논문)", "3.5B, 800B 토큰으로 언어 모델 규모 학습", True),
      ("2025~26", "이후 연구", "Ouro 1.4B·2.6B, Looped Models Done Right, Inkling 2 Mini", False)]
ty = 3.2
line(s, ML, ty, CR, ty, INK, 0.75)
step = CW / len(tl)
for i, (yr, nm, d, key) in enumerate(tl):
    x0 = ML + i * step
    box(s, x0, ty - 0.08, 0.16, 0.16, fill=ACC if key else (WHT if i == 5 else INK), line=INK if i == 5 else None, lw=0.75, shape="oval")
    text(s, x0, ty - 0.55, step - 0.15, 0.22, P(yr, S("mono", 9, ACC if key else MUT)), wrap=False, check=False)
    text(s, x0, ty + 0.25, step - 0.15, 0.5, P(nm, S("semi", 12, ACC if key else INK), ls=1.2), check=False)
    text(s, x0, ty + 0.85, step - 0.2, 1.0, P(d, S("reg", 10, MUT), ls=1.4))
text(s, ML, 1.82, 6, 0.18, P("반복 깊이 연구의 흐름", T_LBL), wrap=False, check=False)
line(s, ML, 2.06, CR, 2.06, RUL, 0.5)
text(s, ML, 2.2, CW, 0.3, P("이 논문이 가져온 두 가지 기법(무작위 반복 횟수, 매 반복 입력 재주입)은 2021~22년 Deep Thinking 연구에서 나왔다. 같은 연구 그룹이다.", S("reg", 10.5, INK)), check=False)
box(s, ML, 5.35, CW, 1.25, fill=SUR, inset=0.2, anchor="t", paras=[
    P("저자들이 꼽는 차별점", S("mono", 7.5, ACC, spc=0.6), sa=6),
    P("고정 횟수 반복(ALBERT)이 아니라 추론 때 반복 횟수를 마음대로 늘리는 구조이고, 이론·소규모 분석이 아니라 수십억 파라미터와 수천억 토큰 규모에서 실제로 학습했다.", S("reg", 11, INK), ls=1.4)], check=False)

# ════════════════════════════════════════════════════════════════════
# 06 구조
# ════════════════════════════════════════════════════════════════════
s = body("모델은 프렐류드 2층, 반복 블록 4층, 코다 2층의 8층이다. 블록을 32번 돌리면 실효 깊이 132층이 된다",
         src="주: 파라미터 구성은 프렐류드와 코다 1.5B, 반복 블록 1.5B, 입력 임베딩 0.5B(출력과 공유). 정규화는 층마다 RMSNorm 4개를 쓰는 샌드위치 방식\n출처: Geiping et al. (2025) Sec. 3.1~3.2, Sec. 4.1, Fig. 2",
         active=1, notes="그림을 왼쪽에서 오른쪽으로. 핵심은 e가 매 반복 다시 들어간다는 점과 시작 상태가 무작위라는 점.")
exhibit(s, ML, 1.82, span(8), 1, "Huginn의 계산 흐름", "(토큰 1개 기준)")
by, bh = 3.05, 0.8
bxs = [("입력 토큰", None, 0.95), ("프렐류드 P", "2층", 1.35), ("반복 블록 R", "4층 · 가중치 공유", 2.15), ("코다 C", "2층", 1.35), ("다음 토큰 확률", None, 1.15)]
gapb = (span(8) - sum(w for _, _, w in bxs)) / 4
xx = ML
pos = []
for i, (lab, sub, w) in enumerate(bxs):
    if sub is None:
        text(s, xx, by + bh / 2 - 0.12, w, 0.24, P(lab, S("reg", 10, MUT), a="c"), wrap=False, check=False)
    else:
        core = i == 2
        box(s, xx, by, w, bh, fill=WHT if core else SUR, line=ACC if core else None, lw=1.5, anchor="m",
            paras=[P(lab, S("semi", 11, INK), a="c"), P(sub, S("reg", 9, ACC if core else MUT), a="c", sb=2)], check=False)
    pos.append((xx, w))
    xx += w + gapb
for i in range(4):
    a, w = pos[i]
    b, _ = pos[i + 1]
    line(s, a + w + 0.05, by + bh / 2, b - 0.05, by + bh / 2, MUT, 0.75, tail="triangle")
rx, rw = pos[2]
loop_arrow(s, rx + rw - 0.35, rx + 0.35, 2.68, by, "× r")
text(s, pos[1][0] + pos[1][1] + 0.02, by + bh / 2 - 0.3, gapb, 0.2, P("e", S("semi", 10, INK), a="c"), wrap=False, check=False)
line(s, rx + 0.3, by + bh + 0.55, rx + 0.3, by + bh + 0.04, MUT, 0.75, tail="triangle")
text(s, rx - 0.4, by + bh + 0.58, 1.6, 0.4, [P("s₀ ~ N(0, σ²)", S("med", 9.5, INK)), P("무작위 시작 상태", S("reg", 8.5, MUT))], check=False)
line(s, rx + rw - 0.3, by + bh + 0.55, rx + rw - 0.3, by + bh + 0.04, MUT, 0.75, tail="triangle")
text(s, rx + rw - 0.95, by + bh + 0.58, 1.6, 0.4, [P("e (매 반복)", S("med", 9.5, INK)), P("입력 재주입", S("reg", 8.5, MUT))], check=False)
box(s, ML, 5.0, span(8), 1.62, fill=SUR)
eqs = [("e = P(x)", "입력을 잠재 공간으로"), ("s₀ ~ N(0, σ²I)", "시작 상태는 무작위"), ("sᵢ = R(e, sᵢ₋₁),  i = 1 … r", "e와 이전 상태를 이어 붙여 넣는다"), ("p = C(s_r)", "마지막 상태만 출력으로")]
for i, (eq, d) in enumerate(eqs):
    col, row = i % 2, i // 2
    x0 = ML + 0.2 + col * (span(8) / 2)
    y0 = 5.18 + row * 0.7
    text(s, x0, y0, span(4) - 0.3, 0.3, P(eq, S("med", 12.5, INK)), wrap=False, check=False)
    text(s, x0, y0 + 0.32, span(4) - 0.3, 0.25, P(d, S("reg", 9, MUT)), check=False)
sowhat(s, cx(8) + 0.25, 1.82, CR - cx(8) - 0.25, [
    ("앞뒤 층은 번역, 가운데는 생각", "기존 분석에 따르면 LLM의 처음과 끝 층은 성격이 뚜렷이 다르고 가운데 층은 순서를 바꿔도 될 만큼 비슷하다. 그래서 가운데만 반복한다."),
    ("입력을 매 반복 다시 넣는 이유", "경사하강법이 매 스텝 데이터를 다시 보듯, 반복 블록도 매번 입력을 봐야 안정적으로 수렴한다. 처음에만 넣으면 결과가 시작점에 묶인다."),
    ("시작 상태를 무작위로 두는 이유", "어디서 시작해도 같은 상태에 도달하도록(경로 독립성) 유도한다. 이 성질이 있어야 반복을 늘려도 망가지지 않는다.")],
    head_size=11, body_size=9.5)

# ════════════════════════════════════════════════════════════════════
# 07 학습법
# ════════════════════════════════════════════════════════════════════
s = body("학습 때 반복 횟수를 매번 무작위로 뽑고 마지막 8회만 역전파한다. 그래서 추론 때 반복 횟수를 바꿔도 모델이 버틴다",
         src="주: 분포는 평균 r̄ = 32, σ = 1/2인 로그정규 포아송 분포에서 20만 번 뽑아 발표자가 다시 계산한 값. 논문 Fig. 3과 평균·중앙값이 일치\n출처: Geiping et al. (2025) Sec. 3.3, Eq. 1~2, Fig. 3",
         active=1, notes="막대 하나하나보다 '대부분 20~40회, 가끔 100회 이상'이라는 모양을 봅니다. 역전파는 8회만 하니 메모리가 반복 횟수와 무관합니다.")
hist = [1.4, 12.7, 22.6, 21.3, 15.8, 10.3, 6.3, 3.8, 2.3, 1.4, 0.8, 0.5, 0.3, 0.2]
labs = [str(8 * (i + 1)) for i in range(len(hist))]
CX, CY, CWd, CH = ML, 2.4, span(8), 3.4
PL = (0.02, 0.08, 0.96, 0.8)
exhibit(s, ML, 1.82, span(8), 2, "학습 스텝별로 뽑힌 반복 횟수의 분포", "(%, 8회 단위 구간)")
cd = CategoryChartData(); cd.categories = labs; cd.add_series("비율", hist, number_format='0.0')
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = 26; ch.value_axis.minimum_scale = 0
axis_style(ch.category_axis, MUT, 8.5, line=INK)
pl = ch.plots[0]; pl.gap_width = 40
ser = pl.series[0]
fill_of(ser.format, NEU)
fill_of(ser.points[2].format, ACC)
dl = ser.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(8.5); dl.font.color.rgb = rgb(INK)
pdl = ser.points[2].data_label
pdl.font.size, pdl.font.bold, pdl.font.color.rgb = Pt(9.5), True, rgb(ACC)
pdl.position = XL_LABEL_POSITION.OUTSIDE_END
chart_fonts(ch)
text(s, ML, CY + CH + 0.04, CWd, 0.2, P("구간 상한 (반복 횟수)", S("mono", 7.5, FNT), a="r"), wrap=False, check=False)
# 잘린 역전파 그림
yb = 6.15
text(s, ML, yb - 0.32, 4, 0.18, P("잘린 역전파: r회 중 마지막 8회만 기울기 계산", T_LBL), wrap=False, check=False)
nbx = 20
bwx = (span(8) - (nbx - 1) * 0.05) / nbx
for i in range(nbx):
    on = i >= nbx - 8
    box(s, ML + i * (bwx + 0.05), yb, bwx, 0.3, fill=INK if on else WHT, line=None if on else FNT, lw=0.5)
text(s, ML, yb + 0.33, 3, 0.18, P("1회", S("mono", 7.5, MUT)), wrap=False, check=False)
text(s, ML + span(8) - 3, yb + 0.33, 3, 0.18, P("r회", S("mono", 7.5, MUT), a="r"), wrap=False, check=False)
RX = cx(8) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("학습 설정", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
kv_table(s, RX, 2.12, RW, 1.15, [
    ("분포 모양", "평균 33회, 중앙값 29회, 최빈값 24회. 가끔 100회 넘게 뽑히는 긴 꼬리가 있다"),
    ("역전파", "마지막 k = 8회만. 메모리와 역전파 연산량이 r과 상관없이 일정하다"),
    ("프렐류드", "e가 매 반복 들어가므로 프렐류드는 매 스텝 기울기를 받는다"),
    ("병렬 학습", "마이크로배치마다 r 하나를 뽑아 모든 GPU가 같이 쓴다"),
], rh=0.78, vs=S("reg", 9.5, MUT))
text(s, RX, 5.45, RW, 1.2, P("반복 1회가 뽑힐 확률은 사실상 0이다(시뮬레이션 기준 0.001%). 이 점은 뒤에서 '1회 반복은 왜 완전히 무너지나' 질문으로 이어진다.", S("reg", 10, INK), ls=1.4))

# ════════════════════════════════════════════════════════════════════
# 08 대규모 학습
# ════════════════════════════════════════════════════════════════════
s = body("작은 모델에서는 문제없던 설정이 대규모에서 두 번 실패했다. 세 번째 실행에서 정규화와 학습률을 바꿔 800B 토큰을 끝까지 학습했다",
         src="주: 토큰 상관 = 같은 시퀀스 안 토큰들의 은닉 상태가 얼마나 비슷한지. 1.0이면 모든 토큰이 같은 상태\n출처: Geiping et al. (2025) Sec. 4.1~4.3, Fig. 4~6",
         active=1, notes="실패 두 번이 이 논문에서 제일 재미있는 이야기입니다. 두 번째 실패는 '반복을 무시하는 모델'이라는 점이 핵심.")
TW = span(8)
cols = [1.45, (TW - 1.45) * 0.5, (TW - 1.45) * 0.5]
runs = [("실패 1", "파라미터 없는 RMSNorm, 임베딩 스케일 없음, 덧셈 어댑터(s + e), 최대 학습률 4×10⁻⁴",
         "토큰 상관이 곧바로 1.0. 모든 토큰이 같은 은닉 상태가 되어 학습이 멈춤", None),
        ("실패 2", "임베딩 스케일 추가, 일반 pre-norm으로 복귀, 학습하는 어댑터",
         "붕괴는 150스텝 뒤 회복. 그러나 반복 1회와 32회의 perplexity가 같음. 모델이 반복 상태를 무시", None),
        ("최종 실행", "샌드위치 정규화로 복귀, 최대 학습률 4×10⁻⁵로 낮춤",
         "처음부터 안정적. 반복을 늘릴수록 좋아지며 이후 750B 토큰을 문제없이 학습", "key")]
tb = Table(s, ML, 1.9, cols, [0.4] + [0.95] * 3)
for c, h in enumerate(["실행", "설정", "결과"]):
    tb.cell(0, c, P(h, S("semi", 9.5, MUT)), anchor="b", mb=0.06)
for r, (nm, cfg, res, key) in enumerate(runs, 1):
    tb.cell(r, 0, P(nm, S("semi", 11.5, ACC if key else INK)), anchor="m")
    tb.cell(r, 1, P(cfg, S("reg", 10, MUT), ls=1.35), anchor="m")
    tb.cell(r, 2, P(res, S("reg", 10, INK), ls=1.35), anchor="m")
    if key:
        for c in range(3):
            tb.fill(r, c, "F5F8FF")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
text(s, ML, 5.2, TW, 0.18, P("학습 환경", T_LBL), wrap=False, check=False)
line(s, ML, 5.44, ML + TW, 5.44, INK, 0.75)
env = [("GPU", "4,096개"), ("배치", "1,600만 토큰"), ("학습 토큰", "800B"), ("시퀀스", "4,096")]
for i, (k, v) in enumerate(env):
    x0 = ML + i * TW / 4
    text(s, x0, 5.55, TW / 4, 0.18, P(k, S("reg", 9, MUT)), wrap=False, check=False)
    text(s, x0, 5.75, TW / 4, 0.5, P(v, S("light", 22, INK, spc=-0.4)), check=False)
text(s, ML, 6.33, TW, 0.25, P("Oak Ridge의 Frontier 슈퍼컴퓨터(AMD MI250X). 저자들은 AMD 클러스터에서 끝까지 학습한 가장 큰 규모의 LLM 학습일 것이라고 쓴다.", S("reg", 9, MUT)), check=False)
RX = cx(8) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("사전학습 데이터 구성", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
mix = [("일반 웹 텍스트", 28.71), ("코드", 25.36), ("과학 문서", 18.73), ("합성 텍스트", 8.14), ("긴 문서", 7.50), ("수학", 6.14), ("일반 지시문", 2.09), ("기타", 3.33)]
CXr, CYr, CWr, CHr = RX, 2.1, RW, 3.3
PLr = (0.38, 0.02, 0.5, 0.96)
cd = CategoryChartData(); cd.categories = [a for a, _ in mix]; cd.add_series("비중", [b for _, b in mix], number_format='0.0')
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, E(CXr), E(CYr), E(CWr), E(CHr), cd).chart
chart_base(ch, 9, MUT, plot_layout=PLr)
ch.category_axis.reverse_order = True
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = 36; ch.value_axis.minimum_scale = 0
axis_style(ch.category_axis, INK, 9, line=INK)
pl = ch.plots[0]; pl.gap_width = 55
ser = pl.series[0]
fill_of(ser.format, NEU)
fill_of(ser.points[1].format, INK)
fill_of(ser.points[5].format, INK)
dl = ser.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(8.5); dl.font.color.rgb = rgb(INK)
chart_fonts(ch)
text(s, RX, 5.55, RW, 1.1, P("코드와 수학(진한 막대) 비중을 일부러 높였다. 벤치마크 점수보다 추론 능력이 생길 가능성을 우선한 선택이고, 데이터 구성은 따로 검증하지 못했다.", S("reg", 9.5, MUT), ls=1.4))

# ════════════════════════════════════════════════════════════════════
# 09 반복 횟수별 성능
# ════════════════════════════════════════════════════════════════════
s = body("반복을 1회만 돌리면 거의 쓸모없는 모델이다. 반복을 늘릴수록 성능이 오르다가 16회 전후에서 대부분 포화한다",
         src="주: 0-shot, lm-eval-harness 기준. 반복 1회 값은 Table 4, 4~32회 값은 Table 1. 무작위 기준선은 ARC 25%, SciQ 25%\n출처: Geiping et al. (2025) Table 1, Table 4, Fig. 1, Fig. 9",
         active=2, notes="네 선이 모두 같은 모양입니다. 1회에서 4회, 8회 사이에 급하게 오르고 그 뒤 평평해집니다.")
xs = ["1회", "4회", "8회", "16회", "32회"]
sers = [("SciQ", [47.10, 80.00, 92.10, 93.90, 93.50], FNT, 1.25), ("ARC-Easy", [34.89, 49.07, 65.11, 69.49, 69.91], INK, 1.25),
        ("HellaSwag", [29.34, 43.46, 58.54, 64.67, 65.21], MUT, 1.25), ("ARC-Challenge", [24.06, 27.99, 35.15, 37.71, 38.23], ACC, 2.25)]
CX, CY, CWd, CH = ML, 2.35, span(8) - 1.5, 4.1
PL = (0.03, 0.04, 0.94, 0.86)
exhibit(s, ML, 1.82, span(8), 3, "추론 시 반복 횟수별 정확도", "(%)")
cd = CategoryChartData(); cd.categories = xs
for nm, vv, _, _ in sers:
    cd.add_series(nm, vv, number_format='0.0')
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = 100; ch.value_axis.minimum_scale = 0
axis_style(ch.category_axis, MUT, 9, line=INK)
from pptx.enum.chart import XL_MARKER_STYLE
for k, sr in enumerate(ch.plots[0].series):
    _, _, col, w = sers[k]
    sr.smooth = False
    sr.format.line.color.rgb = rgb(col); sr.format.line.width = Pt(w)
    sr.marker.style = XL_MARKER_STYLE.CIRCLE; sr.marker.size = 5
    sr.marker.format.fill.solid(); sr.marker.format.fill.fore_color.rgb = rgb(col)
    sr.marker.format.line.color.rgb = rgb(col)
chart_fonts(ch)
X0, Y0, W0, H0 = CX + PL[0] * CWd, CY + PL[1] * CH, PL[2] * CWd, PL[3] * CH
px_ = lambda i: X0 + W0 / 5 * (i + 0.5)
py_ = lambda v: Y0 + H0 * (1 - v / 100)
for nm, vv, col, w in sers:
    st = S("semi", 9.5, ACC if col == ACC else INK)
    text(s, px_(4) + 0.14, py_(vv[4]) - 0.1, 1.6, 0.2, P([(nm + "  ", st), (f"{vv[4]:.1f}", S("mono", 9, ACC if col == ACC else MUT))]), wrap=False, check=False)
RX = cx(8) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("문맥이 많을수록 더 오래 생각한다", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
tb = Table(s, RX, 2.12, [RW - 1.6, 1.6], [0.36] + [0.4] * 3)
tb.cell(0, 0, P("ARC-Challenge 예시 수", S("semi", 9, MUT)), anchor="b", mb=0.05)
tb.cell(0, 1, P("포화 지점", S("semi", 9, MUT), a="r"), anchor="b", mb=0.05)
for r, (a, b) in enumerate([("0-shot", "8~12회"), ("1-shot", "약 20회"), ("25~50-shot", "약 32회")], 1):
    tb.cell(r, 0, P(a, S("reg", 10.5, INK)), anchor="m")
    tb.cell(r, 1, P(b, S("semi" if r == 3 else "reg", 10.5, ACC if r == 3 else INK), a="r"), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
text(s, RX, 3.95, RW, 2.7, [
    P("포화 지점은 과제마다 다르다. HellaSwag는 8회 정도면 거의 최고점이고, GSM8K와 HumanEval은 더 많은 반복을 쓴다(Fig. 7).", S("reg", 10, INK), ls=1.4, sa=8, bullet="-"),
    P("저자들은 반복을 늘리면 고정 깊이 50B 모델에 해당하는 연산량까지 성능이 계속 오른다고 보고한다(Fig. 1).", S("reg", 10, INK), ls=1.4, sa=8, bullet="-"),
    P("반복 1회 모델은 180B에서 800B 토큰 사이에 거의 나아지지 않았다. 학습한 능력이 반복 블록 안에 들어 있다는 뜻이다.", S("reg", 10, INK), ls=1.4, bullet="-")])

# ════════════════════════════════════════════════════════════════════
# 10 공개 모델 비교
# ════════════════════════════════════════════════════════════════════
s = body("3.5B·800B 토큰 모델이 수학과 코드에서는 최신 OLMo-2를 뺀 7B급 공개 모델을 앞섰다. 상식·지식 과제는 OLMo-7B보다 조금 낮다",
         src="주: 반복 32회, GSM8K CoT는 8-shot flexible, 시스템 프롬프트 사용. MATH는 Minerva 규칙. HumanEval은 pass@1. 모두 공개 데이터로만 학습한 모델끼리 비교\n출처: Geiping et al. (2025) Table 1~3",
         active=2, notes="코발트 셀(GSM8K)과 HumanEval 열을 봅니다. 파라미터와 학습 토큰이 훨씬 적은데도 수학·코드는 앞선다는 점이 핵심.")
cols = [2.6, 1.1, 1.2] + [(CW - 4.9) / 5] * 5
mods = [("Pythia-12b", "12B", "0.3T", [34.64, 66.72, 4.62, 2.56, 9.14]),
        ("Amber", "7B", "1.2T", [37.20, 72.54, 5.16, 1.94, 13.41]),
        ("OLMo-7B", "7B", "2.5T", [40.27, 75.52, 7.28, 2.12, 12.80]),
        ("OLMo-7B-0724", "7B", "2.75T", [43.43, 77.76, 28.89, 5.62, 20.12]),
        ("OLMo-2-1124-7B", "7B", "4T", [57.42, 80.50, 66.19, 19.08, 10.36]),
        ("Huginn (32회 반복)", "3.5B", "0.8T", [38.23, 65.21, 42.08, 11.24, 23.17])]
tb = Table(s, ML, 1.9, cols, [0.3, 0.42] + [0.56] * len(mods))
for c in range(len(cols)):
    tb.cell(0, c, P("", T_SMALL))
tb.cell(0, 3, P("상식·지식", S("mono", 7.5, MUT, spc=0.5)), anchor="b")
tb.cell(0, 5, P("수학·코드", S("mono", 7.5, MUT, spc=0.5)), anchor="b")
for c in range(3, 8):
    tb.border(0, c, "B", RUL, 0.5)
heads = [("모델", "l"), ("파라미터", "r"), ("학습 토큰", "r"), ("ARC-C", "r"), ("HellaSwag", "r"), ("GSM8K CoT", "r"), ("MATH", "r"), ("HumanEval", "r")]
for c, (h, al) in enumerate(heads):
    tb.cell(1, c, P(h, S("semi", 9, MUT), a=al), anchor="b", mb=0.06)
for r, (nm, p, t, vv) in enumerate(mods, 2):
    me = "Huginn" in nm
    tb.cell(r, 0, P(nm, S("semi" if me else "reg", 10.5, INK)), anchor="m")
    tb.cell(r, 1, P(p, S("reg", 10.5, INK), a="r"), anchor="m")
    tb.cell(r, 2, P(t, S("reg", 10.5, INK), a="r"), anchor="m")
    for c, v in enumerate(vv, 3):
        key = me and c == 5
        tb.cell(r, c, P(f"{v:.2f}", S("semi", 10.5, WHT) if key else S("semi" if me else "reg", 10.5, INK), a="r"), anchor="m", mr=0.12)
        if key:
            tb.fill(r, c, ACC)
        elif me:
            tb.fill(r, c, SUR)
    if me:
        for c in range(3):
            tb.fill(r, c, SUR)
    tb.hline(r, RUL, 0.5)
tb.hline(1, INK, 0.75)
tb.finalize()
text(s, ML, 5.98, CW, 0.6, [
    P("MATH 11.24와 HumanEval 23.17도 OLMo-2를 뺀 모든 범용 모델보다 높다. 코드 전용 모델(StarCoder2-7B, HumanEval 31.70)에는 못 미친다. 학습률을 끝까지 낮추지 않은 체크포인트라 가중치 평균(EMA)을 쓰면 GSM8K가 47.23까지 오른다(64회 반복).", S("reg", 10, MUT), ls=1.4)])

# ════════════════════════════════════════════════════════════════════
# 11 고정 깊이 쌍둥이와 비교
# ════════════════════════════════════════════════════════════════════
s = body("같은 데이터와 설정으로 학습한 고정 깊이 모델보다 반복 모델이 9개 과제 모두 높았고, GSM8K CoT에서는 약 5배였다",
         src="주: 두 모델 모두 180B 토큰 시점. 고정 깊이 모델은 반복 블록을 1번만 통과하도록 같은 구조로 학습. 반복 모델은 32회 반복이라 추론 연산량은 더 크다. GSM8K CoT는 flexible\n출처: Geiping et al. (2025) Table 4, Table 5, Sec. 5.3",
         active=2, notes="공정한 비교를 위해 저자들이 따로 학습한 쌍둥이 모델입니다. 다만 반복 모델이 연산을 더 쓴다는 점은 꼭 말해야 합니다.")
cats = ["ARC-C", "HellaSwag", "SciQ", "GSM8K CoT"]
base_ = [26.96, 37.34, 73.20, 2.20]
rec_ = [29.18, 48.80, 80.60, 10.24]
CX, CY, CWd, CH = ML, 2.4, span(8), 3.8
PL = (0.02, 0.08, 0.96, 0.82)
exhibit(s, ML, 1.82, span(8), 4, "고정 깊이 모델 vs 반복 모델, 180B 토큰 시점", "(%)")
legend_sq(s, ML + 5.0, 2.0, [("고정 깊이", NEU, None, None), ("반복 32회", INK, None, None)])
cd = CategoryChartData(); cd.categories = cats
cd.add_series("고정 깊이", base_, number_format='0.0'); cd.add_series("반복 32회", rec_, number_format='0.0')
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = 92; ch.value_axis.minimum_scale = 0
axis_style(ch.category_axis, MUT, 9.5, line=INK)
pl = ch.plots[0]; pl.gap_width = 90; pl.overlap = -6
for k, sr in enumerate(pl.series):
    fill_of(sr.format, NEU if k == 0 else INK)
    dl = sr.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(9); dl.font.color.rgb = rgb(MUT if k == 0 else INK)
fill_of(pl.series[1].points[3].format, ACC)
pdl = pl.series[1].points[3].data_label
pdl.font.size, pdl.font.bold, pdl.font.color.rgb = Pt(10), True, rgb(ACC)
pdl.position = XL_LABEL_POSITION.OUTSIDE_END
chart_fonts(ch)
RX = cx(8) + 0.25
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("사실을 주면 격차가 줄어든다", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
tb = Table(s, RX, 2.12, [RW - 2.7, 0.9, 0.9, 0.9], [0.36] + [0.4] * 2)
for c, h in enumerate(["OpenBookQA", "사실 없음", "사실 제공", "차이"]):
    tb.cell(0, c, P(h, S("semi", 9, MUT), a="l" if c == 0 else "r"), anchor="b", mb=0.05)
for r, (nm, a, b) in enumerate([("OLMo-2 7B", 46.2, 53.4), ("Huginn", 38.2, 49.2)], 1):
    me = r == 2
    tb.cell(r, 0, P(nm, S("semi" if me else "reg", 10, INK)), anchor="m")
    tb.cell(r, 1, P(f"{a:.1f}", S("reg", 10, INK), a="r"), anchor="m")
    tb.cell(r, 2, P(f"{b:.1f}", S("reg", 10, INK), a="r"), anchor="m")
    tb.cell(r, 3, P(f"+{b - a:.1f}", S("semi", 10, INK), a="r"), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
text(s, RX, 3.55, RW, 3.0, [
    P("관련 사실을 문제 앞에 주면 OLMo-2와의 격차가 8.0점에서 4.2점으로 줄어든다.", S("reg", 10, INK), ls=1.4, sa=8, bullet="-"),
    P("저자들의 해석: 반복 모델은 파라미터가 적어 외운 사실은 적지만, 주어진 문맥으로 추론하는 능력은 크다.", S("reg", 10, INK), ls=1.4, sa=8, bullet="-"),
    P("같은 체크포인트를 반복 1회로 돌리면 고정 깊이 모델보다도 낮다. 반복으로 학습한 모델은 반복해야만 제 성능이 나온다.", S("reg", 10, INK), ls=1.4, bullet="-")])

# ════════════════════════════════════════════════════════════════════
# 12 공짜로 되는 기능
# ════════════════════════════════════════════════════════════════════
s = body("따로 학습하지 않아도 토큰별 조기 종료, KV 캐시 공유, 연속 CoT, 자기 추측 디코딩이 바로 된다",
         src="주: MTBench 점수는 10점 만점. 조기 종료 기준은 연속한 두 반복의 출력 분포 KL 차이 0.0005 미만\n출처: Geiping et al. (2025) Sec. 6.1~6.4, Fig. 10, Table 6",
         active=3, notes="일반 트랜스포머에서는 각각 따로 학습하거나 구조를 바꿔야 하는 기능입니다. 반복 모델에서는 구조 덕분에 그냥 됩니다.")
cols = [2.25, 4.0, CW - 9.05, 2.8]
feats = [("토큰별 조기 종료", "두 반복 사이 출력 변화가 작아지면 그 토큰은 반복을 멈춘다", "MTBench 5.63 → 5.56. 쉬운 토큰은 일찍 끝난다", "조기 종료용 헤드를 따로 학습"),
         ("KV 캐시 공유", "반복마다 따로 쌓던 KV를 정해진 칸 수만 돌려 쓴다(i mod k)", "캐시 4칸만 써도 MTBench 5.86", "처음부터 공유 구조로 학습"),
         ("연속 CoT", "다음 토큰을 무작위 상태가 아니라 이전 토큰의 마지막 상태에서 시작한다", "수렴까지 평균 1~2회 덜 반복", "마지막 은닉 상태를 입력으로 받도록 미세조정"),
         ("자기 추측 디코딩", "적게 반복해 초안을 쓰고, 많이 반복해 검증한다. 초안 계산도 재사용", "논문은 방법만 제시, 수치 없음", "별도 초안 모델이나 Medusa 헤드")]
tb = Table(s, ML, 1.9, cols, [0.42] + [0.88] * len(feats))
for c, h in enumerate(["기능", "어떻게", "결과", "일반 트랜스포머라면"]):
    tb.cell(0, c, P(h, S("semi", 9.5, MUT)), anchor="b", mb=0.06)
for r, (nm, how, res, std) in enumerate(feats, 1):
    tb.cell(r, 0, P(nm, S("semi", 12, INK)), anchor="m")
    tb.cell(r, 1, P(how, S("reg", 10, INK), ls=1.35), anchor="m")
    tb.cell(r, 2, P(res, S("semi" if r == 2 else "reg", 10, ACC if r == 2 else INK), ls=1.35), anchor="m")
    tb.cell(r, 3, P(std, S("reg", 10, MUT), ls=1.35), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75)
tb.finalize()
text(s, ML, 6.0, CW, 0.6, P("왜 되는가: 모든 반복의 KV가 같은 투영 행렬에서 나오므로, 깊이가 다른 시점의 KV를 섞어 써도 서로 맞는다. 조기 종료로 비는 KV는 가장 최근에 계산된 값을 대신 쓴다.", S("reg", 10, MUT), ls=1.4))

# ════════════════════════════════════════════════════════════════════
# 13 과제별 반복 횟수
# ════════════════════════════════════════════════════════════════════
s = body("모델은 문제에 따라 생각하는 시간을 스스로 다르게 쓴다. 고등학교 수학은 평균 12.7회, 도덕적 시나리오는 16.2회 반복한 뒤 멈췄다",
         src="주: MMLU 분야별 앞 50문항, 자유 응답 채팅 형식. 조기 종료 기준 KL 0.0005. 연속 CoT = 이전 토큰의 마지막 상태로 시작\n출처: Geiping et al. (2025) Sec. 6.1, 6.3, Fig. 10",
         active=3, notes="학습할 때는 시퀀스 전체가 같은 횟수로 반복했는데, 추론 때는 토큰마다 다른 횟수로 멈춘다는 점이 흥미롭습니다.")
cats = ["고등학교 수학", "철학", "논리적 오류", "도덕적 시나리오"]
dflt = [12.7, 14.6, 15.6, 16.2]
ccot = [11.9, 13.5, 14.4, 16.0]
CX, CY, CWd, CH = ML, 2.35, span(8), 3.9
PL = (0.2, 0.02, 0.72, 0.96)
exhibit(s, ML, 1.82, span(8), 5, "조기 종료까지 걸린 평균 반복 횟수", "(회)")
legend_sq(s, ML + 4.8, 2.0, [("기본", INK, None, None), ("연속 CoT", NEU, None, None)])
cd = CategoryChartData(); cd.categories = cats
cd.add_series("기본", dflt, number_format='0.0'); cd.add_series("연속 CoT", ccot, number_format='0.0')
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, E(CX), E(CY), E(CWd), E(CH), cd).chart
chart_base(ch, 9, MUT, plot_layout=PL)
ch.category_axis.reverse_order = True
axis_style(ch.value_axis, visible=False); ch.value_axis.maximum_scale = 19; ch.value_axis.minimum_scale = 0
axis_style(ch.category_axis, INK, 10, line=INK)
pl = ch.plots[0]; pl.gap_width = 70; pl.overlap = -5
for k, sr in enumerate(pl.series):
    fill_of(sr.format, INK if k == 0 else NEU)
    dl = sr.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(9); dl.font.color.rgb = rgb(INK if k == 0 else MUT)
fill_of(pl.series[0].points[0].format, ACC)
pdl = pl.series[0].points[0].data_label
pdl.font.size, pdl.font.bold, pdl.font.color.rgb = Pt(10), True, rgb(ACC)
pdl.position = XL_LABEL_POSITION.OUTSIDE_END
chart_fonts(ch)
sowhat(s, cx(8) + 0.25, 1.82, CR - cx(8) - 0.25, [
    ("수학은 빨리, 가치 판단은 오래", "평균 차이는 3.5회. 모델은 정답이 분명한 문제에서 더 빨리 수렴한다."),
    ("앞 토큰의 생각을 이어받으면 더 빨라진다", "연속 CoT를 쓰면 평균 0.2~1.2회 줄어든다. 철학처럼 일부 토큰에서 일찍 끝나는 경우가 늘어난다."),
    ("학습에는 없던 행동", "학습 때는 한 시퀀스 전체가 같은 횟수로 반복했다. 토큰마다 다르게 수렴하는 성질은 규모를 키우자 저절로 나타났다.")])

# ════════════════════════════════════════════════════════════════════
# 14 잠재 공간 궤적
# ════════════════════════════════════════════════════════════════════
s = body("반복 중 잠재 상태를 따라가 보면 대부분은 한 점으로 수렴하지만, 숫자 계산 같은 어려운 토큰에서는 궤도를 돈다",
         src="주: 그림은 논문 Fig. 12의 세 가지 패턴을 발표자가 단순화한 개념도이며 실제 데이터가 아니다. 논문은 잠재 상태 궤적을 PCA 상위 6개 방향에 투영해 관찰\n출처: Geiping et al. (2025) Sec. 7, Fig. 11~12, Fig. 22",
         active=3, notes="세 그림은 개념도입니다. 실제 PCA 그림은 논문 12쪽 Fig. 12를 띄워서 보여 주면 좋습니다.")
import math
pw3 = (CW - 2 * 0.4) / 3
pats = [("01", "수렴", "대부분의 토큰. 반복할수록 한 점(고정점)에 다가간다", "conv"),
        ("02", "궤도", "GSM8K 문제 속 숫자 '3' 같은 토큰. 여러 방향에서 원을 그리며 돈다. 산수용 주기 패턴과 닮았다", "orbit"),
        ("03", "슬라이더", "'wrong' 같은 핵심 단어. 한 방향으로 계속 밀려 간다. 반복 횟수를 세는 장치일 수 있다", "slide")]
for i, (n, nm, d, kind) in enumerate(pats):
    x0 = ML + i * (pw3 + 0.4)
    text(s, x0, 1.82, pw3, 0.22, P([(n + "   ", S("mono", 8, ACC)), (nm, S("semi", 13, INK))]), wrap=False, check=False)
    line(s, x0, 2.14, x0 + pw3, 2.14, INK, 0.75)
    fx, fy, fw, fh = x0 + 0.3, 2.35, pw3 - 0.6, 2.2
    box(s, x0, 2.28, pw3, 2.35, fill=SUR)
    cxp, cyp = fx + fw / 2, fy + fh / 2
    if kind == "conv":
        pts = []
        for t in range(26):
            rr = 0.95 * math.exp(-t / 7)
            ang = t * 1.05
            pts.append((cxp + rr * math.cos(ang) * 1.3, cyp + rr * math.sin(ang)))
        poly(s, pts, None, MUT, 1.0, closed=False)
        box(s, cxp - 0.06, cyp - 0.06, 0.12, 0.12, fill=ACC, shape="oval")
        box(s, pts[0][0] - 0.05, pts[0][1] - 0.05, 0.1, 0.1, fill=WHT, line=INK, lw=0.75, shape="oval")
    elif kind == "orbit":
        pts = []
        for t in range(73):
            ang = t * 2 * math.pi / 24
            rr = 0.8 + 0.05 * math.sin(t * 0.7)
            pts.append((cxp + rr * 1.35 * math.cos(ang), cyp + rr * math.sin(ang)))
        poly(s, pts, None, ACC, 1.25, closed=False)
        box(s, cxp - 0.04, cyp - 0.04, 0.08, 0.08, fill=INK, shape="oval")
    else:
        pts = []
        for t in range(14):
            pts.append((fx + 0.15 + t * (fw - 0.3) / 13, cyp + 0.55 - t * 0.085 + 0.06 * math.sin(t * 1.7)))
        poly(s, pts, None, MUT, 1.0, closed=False)
        for (px, py) in pts:
            box(s, px - 0.035, py - 0.035, 0.07, 0.07, fill=INK, shape="oval")
        line(s, pts[-2][0], pts[-2][1], pts[-1][0] + 0.25, pts[-1][1] - 0.15, INK, 0.75, tail="triangle")
    text(s, x0, 4.75, pw3, 0.9, P(d, S("reg", 10, MUT), ls=1.4))
box(s, ML, 5.8, CW, 0.82, fill=SUR, inset=0.18, anchor="m", paras=[
    P([("경로 독립성  ", S("mono", 7.5, ACC, spc=0.6)), ("시작 상태를 여러 번 바꿔도 같은 궤도, 같은 고정점, 같은 방향의 이동이 다시 나타난다. 이런 패턴은 학습 목표에 넣지 않았는데 규모를 키우자 생겼다.", S("reg", 10.5, INK))], ls=1.4)], check=False)

# ════════════════════════════════════════════════════════════════════
# 15 한계와 이후 연구
# ════════════════════════════════════════════════════════════════════
s = body("이 논문은 단 한 번의 학습으로 만든 개념 증명이다. 저자들이 남긴 질문 중 MoE 결합과 구조 검증은 이후 연구가 이어받았다",
         src="주: 오른쪽 열은 이 논문 이후 공개된 연구로, 발표자가 연결해 정리한 것\n출처: Geiping et al. (2025) Sec. 5, 9~10; Huang et al. (2026) arXiv 2610.23036; Zhu et al. (2025) arXiv 2510.25741; Thinking Machines (2026)",
         active=3, notes="왼쪽은 논문 스스로 밝힌 한계, 오른쪽은 그 뒤에 나온 연구가 무엇을 확인했는지입니다.")
LW_ = span(6) - 0.1
sowhat(s, ML, 1.82, LW_, [
    ("단 한 번의 학습", "계산 자원이 한 번 분량뿐이라 모델 하나만 학습했다. 데이터 구성도 검증하지 못했고, 학습률을 끝까지 낮추지 않은 47,000스텝 체크포인트다."),
    ("반복할수록 비용도 커진다", "반복 횟수에 비례해 토큰당 연산과 지연이 늘어난다. 반복 1회로는 쓸 수 없는 모델이다."),
    ("남긴 질문", "반복을 압축하는 미세조정, 난이도별 강화학습, CoT를 반복 안으로 옮기기, MoE와 결합하기.")],
    label="LIMITATIONS")
RX = cx(6) + 0.1
RW = CR - RX
text(s, RX, 1.82, RW, 0.18, P("이후 연구가 확인한 것", S("mono", 7.5, ACC, spc=0.8)), wrap=False, check=False)
tb = Table(s, RX, 2.12, [1.75, RW - 1.75], [0.95] * 3)
fol = [("Ouro (2025)", "스택 전체를 4번 반복하는 다른 방식. 1.4B·2.6B 모델을 7.7T 토큰으로 학습해 가중치 공개"),
       ("Looped Models Done Right (2026)", "같은 조건에서 비교하니 Huginn식 샌드위치가 Ouro식보다 MATH500 20.8 → 32.8. 무작위 시작 상태는 효과가 엇갈림. MoE에서도 우위 유지"),
       ("Inkling 2 Mini (2026)", "가운데 12층을 3번 반복하는 샌드위치 구조로 상용 모델 출시. 총 26.4B, 활성 3.4B MoE")]
for r, (k, v) in enumerate(fol):
    key = r == 1
    tb.cell(r, 0, P(k, S("semi", 10.5, ACC if key else INK), ls=1.25), anchor="m")
    tb.cell(r, 1, P(v, S("reg", 10, INK if key else MUT), ls=1.35), anchor="m")
    tb.hline(r, RUL, 0.5)
tb.hline(0, INK, 0.75, side="T")
tb.finalize()
text(s, RX, 5.15, RW, 1.4, P("저자들이 예상한 'MoE와 반복 깊이는 서로 보완한다'는 가설은 Looped Models Done Right의 MoE 실험과 Inkling 2 Mini에서 실제로 맞는 방향으로 확인됐다.", S("reg", 10, MUT), ls=1.4))

# ════════════════════════════════════════════════════════════════════
# 16 토론
# ════════════════════════════════════════════════════════════════════
s = body("토론하고 싶은 질문은 네 가지다. 반복 횟수 결정, 1회 반복의 붕괴, 해석 가능성, CoT와의 관계",
         src="주: 질문 2의 확률은 학습 분포를 발표자가 시뮬레이션한 값\n출처: " + SRC_P1,
         kicker="DISCUSSION", notes="시간이 부족하면 1번과 2번만.")
cols = [0.55, 3.9, CW - 5.45, 1.0]
qs = [("반복을 몇 번 할지 모델이 스스로 정할 수 있을까?", "지금은 KL 기준 조기 종료라는 간단한 규칙뿐이다. 문제 난이도를 보고 반복 횟수를 정하도록 학습시키면 연산을 더 아낄 수 있다.", "p.12~13"),
      ("반복 1회에서는 왜 완전히 무너질까?", "학습 분포에서 1회가 뽑힐 확률은 0.001% 수준이다. 한 번도 연습하지 않은 조건이라서일 뿐인지, 구조적인 이유가 있는지 궁금하다.", "p.7, 9"),
      ("잠재 공간의 생각을 감시할 수 있을까?", "CoT는 읽을 수 있지만 반복 모델의 생각은 벡터다. 궤도·슬라이더 같은 패턴이 해석의 실마리가 될 수 있을까?", "p.14"),
      ("CoT와 함께 쓰면 어떻게 될까?", "저자들은 두 방식이 경쟁이 아니라 보완이라고 본다. 반복 모델에 CoT 학습을 더하면 토큰도 줄고 성능도 오를까?", "p.4, 15")]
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
s = body("부록: 용어 정의, 논문에서 읽을 부분, 참고 문헌", kicker="APPENDIX", src="출처: 각 논문 원문. 쪽 번호는 arXiv v2 PDF 기준",
         notes="질문이 나오면 참고하는 장.")
colw3 = (CW - 2 * 0.4) / 3
blocks3 = [
    ("A1", "용어", [("반복 횟수 r", "반복 블록을 몇 번 돌리는지. 추론 때 바꿀 수 있다."),
                  ("실효 깊이", "2 + 4r + 2. 32회 반복이면 132층."),
                  ("입력 재주입", "매 반복 프렐류드 출력 e를 상태와 이어 붙여 넣는 것."),
                  ("잘린 역전파", "마지막 k회 반복에만 기울기를 흘리는 학습 방법. k = 8."),
                  ("경로 독립성", "시작 상태가 달라도 같은 상태로 수렴하는 성질.")]),
    ("A2", "읽을 부분 (총 37쪽)", [("1~2쪽", "동기와 반복 깊이를 쓰는 이유"),
                  ("2~4쪽", "구조와 학습 목표, Fig. 2·3"),
                  ("4~7쪽", "대규모 학습과 실패 사례, Fig. 5"),
                  ("7~9쪽", "결과, Table 1·4, Fig. 7·9"),
                  ("9~13쪽", "추론 시 활용, 잠재 공간 궤적, Fig. 10·12")]),
    ("A3", "참고 문헌", ["Geiping et al. (2025). Scaling up Test-Time Compute with Latent Reasoning. arXiv 2502.05171",
                       "모델: huggingface.co/tomg-group-umd/huginn-0125",
                       "코드·데이터: github.com/seal-rg/recurrent-pretraining",
                       "Bansal et al. (2022). End-to-end Algorithm Synthesis with Recurrent Networks",
                       "Huang et al. (2026). Towards Looped Models Done Right, Part I. arXiv 2610.23036"])]
for i, (code, title, items) in enumerate(blocks3):
    x = ML + i * (colw3 + 0.4)
    text(s, x, 1.82, colw3, 0.2, P([(code + "   ", S("mono", 8, ACC)), (title, S("semi", 12, INK))]), wrap=False, check=False)
    line(s, x, 2.12, x + colw3, 2.12, INK, 0.75)
    yy = 2.26
    for val in items:
        if isinstance(val, str):
            hgt = _check_fit(P(val, S("reg", 9.5, INK), ls=1.4, bullet="-"), colw3, 9) / 72 + 0.04
            text(s, x, yy, colw3, hgt, P(val, S("reg", 9.5, INK), ls=1.4, bullet="-"))
            yy += hgt + 0.12
        else:
            k, v = val
            kw_ = 1.2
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
text(s, ML, 3.45, span(7), 0.8, P("말로 쓰지 않고 생각하는 모델. 반복 횟수가 곧 생각하는 시간이다.", S("reg", 14, MUT), ls=1.4))
back = [("PAPER", "arXiv 2502.05171"), ("MODEL", "tomg-group-umd/huginn-0125"), ("PRESENTER", "발표자 이름 · 2026년 12월")]
for i, (k, v) in enumerate(back):
    text(s, cx(i * 4), 6.1, span(4), 0.18, P(k, T_LBL), wrap=False, check=False)
    text(s, cx(i * 4), 6.32, span(4), 0.45, P(v, S("reg", 10, INK), ls=1.3), check=False)

out = os.path.join(HERE, "huginn-recurrent-depth.pptx")
D.save(out)
print("saved", out, "slides:", len(D.prs.slides))
print("\n".join(WARN) if WARN else "no overflow warnings")
