# SAO 논문 발표 자료

"Single-Rollout Asynchronous Optimization for Agentic Reinforcement Learning" (arXiv:2607.07508) 발표용 슬라이드.

- `sao-paper-talk.pptx` — 완성본 (29장, 16:9, 발표자 노트 포함, 글꼴: 맑은 고딕)
- `script.md` — 발표 대본. 장마다 예상 시간이 있고, 발표자 노트의 원본임
- `build.js` — 슬라이드 생성 스크립트 (pptxgenjs). `script.md`를 읽어 발표자 노트에 넣음
- `render_equations.js` — 수식을 MathJax로 렌더링해 `eq/*.png`와 `eq/meta.json`을 만듦
- `fix_theme_fonts.py` — 테마의 한글 글꼴을 맑은 고딕으로 지정
- `eq/` — 렌더링된 수식 이미지
- `figures/` — 논문 Figure 3~6을 잘라 낸 이미지 (저작권은 논문 저자에게 있음)

## 다시 빌드하기

```bash
npm install pptxgenjs mathjax-full sharp
```

```bash
node render_equations.js
```

```bash
PPTX_SKILL_DIR=<pptx 스킬 경로> node build.js sao-paper-talk.pptx && python3 fix_theme_fonts.py sao-paper-talk.pptx
```

`build.js`는 pptx 스킬의 `scripts/apply_theme.js`를 사용하므로 `PPTX_SKILL_DIR`이 필요하다.

## 출처에 대해

- 수치와 설명은 논문 원문을 따랐다.
- 3장·7장의 숫자 예시, 5장의 critic 구조 그림, 9장의 GRPO 수식은 논문에 없는 설명용 자료이며 슬라이드에 그렇게 표시했다.
- 27장(MiMo-V2.6)은 2차 요약 글을 근거로 했고 원문과 대조하지 않았다.
