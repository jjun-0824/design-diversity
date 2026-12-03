# SAO 논문 발표 대본

- 슬라이드 29장, 전체 약 42분 분량이다. 장마다 예상 시간을 적었다.
- 제목에 "(생략 가능)"이 붙은 5장을 건너뛰면 약 34분이다.
- `[왼쪽]`, `[표]` 같은 표시는 화면에서 가리킬 곳이다. 읽지 않는다.
- 이 파일이 발표자 노트의 원본이다. `build.js`가 이 파일을 읽어 각 장의 노트에 넣는다.

## 1. 표지 (0.5분)

오늘 소개할 논문은 Single-Rollout Asynchronous Optimization, 줄여서 SAO입니다. Tsinghua University와 Z.AI에서 나왔고, GLM-5.2의 agentic RL 학습에 실제로 쓰였다고 밝힌 논문입니다.

한 문장으로 말하면, agent를 강화학습으로 학습시킬 때 GRPO 대신 PPO 방식으로 돌아가서, 비동기 환경에서도 무너지지 않게 만든 방법입니다.

순서는 배경, 문제, 방법 세 가지, 실험 결과, 한계입니다. PPO가 익숙하지 않은 분도 따라오실 수 있게 배경을 조금 길게 잡았습니다.

## 2. Agent trajectory (1분)

먼저 agent가 일하는 모습부터 보겠습니다.

[위 그림] Agent의 trajectory는 action과 observation이 번갈아 나옵니다. Action은 model이 생성한 token입니다. Tool을 호출하거나 code를 쓰는 부분입니다. Observation은 환경이 돌려준 token입니다. 검색 결과나 test log 같은 것입니다. 아래 적힌 문구는 coding agent의 예시입니다.

두 가지만 기억해 주시면 됩니다.

첫째, rollout의 길이가 제각각입니다. 어떤 것은 몇 turn에 끝나고, SWE-Bench 같은 과제는 300 turn까지 갑니다.

둘째, observation은 model이 만든 token이 아닙니다.

이 두 가지가 뒤에서 각각 문제가 됩니다.

## 3. PPO 학습 loop (2분)

이제 PPO가 어떻게 학습하는지 그림으로 보겠습니다. 네 단계가 반복됩니다.

[상자 1] Policy가 token을 하나씩 생성해서 rollout을 만들고, 끝나면 환경이 채점해서 reward를 줍니다.

[상자 2] Critic이라는 별도의 model이 각 token 직전에, 이대로 가면 reward를 얼마나 받을지 기대값을 예측합니다. 이것을 value라고 합니다.

[상자 3] 실제 결과에서 그 기대를 뺍니다. 이것이 advantage입니다.

[상자 4] Advantage가 큰 token의 확률을 높이도록 policy를 update합니다. 그리고 다시 rollout을 만듭니다.

[아래 표] Rollout 하나를 token 단위로 펼쳐 보겠습니다. 이 예시는 성공해서 최종 reward가 1입니다. Critic의 기대는 처음에 0.60이었고, 뒤로 갈수록 0.90까지 올라갑니다.

Advantage는 결과에서 기대를 뺀 값입니다. 첫 token은 기대가 0.60이었는데 결과가 1이니 0.40입니다. 마지막 token은 기대가 이미 0.90이었으니 0.10입니다.

같은 성공이라도, 기대가 낮았던 시점의 token이 더 큰 advantage를 받습니다. 예상 밖으로 잘된 선택을 더 강하게 강화한다는 뜻입니다.

숫자는 예시이고 가장 단순한 경우입니다. 실제 식은 조금 뒤에 나옵니다.

## 4. Model 세 가지 (1.5분)

PPO에는 model이 세 개 등장합니다.

[왼쪽] Policy model입니다. 우리가 학습하려는 LLM 자체이고, actor라고도 부릅니다. Token을 생성하고, 매 step update됩니다.

[가운데] Old policy입니다. Rollout을 만들 때의 policy입니다. 학습하지 않고, 지금 policy가 그때와 얼마나 달라졌는지를 재는 기준점으로만 씁니다.

[오른쪽] Critic, 즉 value model입니다. 지금까지의 token을 보고 최종 reward를 예측합니다. Advantage를 계산할 때만 쓰고, 학습이 끝나면 쓰지 않습니다.

정리하면, 학습되는 것은 policy와 critic 두 개이고, old policy는 기준점입니다.

[아래 주석] Reference model이라는 말은 논문에 따라 KL penalty용으로 고정한 초기 model을 가리키기도 합니다. 이 논문의 objective에는 KL 항이 없습니다.

## 5. Critic의 구조 (1.5분) (생략 가능)

Critic이 어떻게 생겼는지 보겠습니다.

[위 줄] Policy는 token을 받아 LLM backbone을 거치고, LM head에서 다음 token의 확률 분포를 냅니다. 이 model은 hidden state가 2,048차원이고 vocabulary가 약 15만 개라서, 위치마다 15만 개의 숫자가 나옵니다.

[아래 줄] Critic은 같은 구조의 LLM을 하나 더 둔 것입니다. 다만 마지막에 확률 분포 대신 숫자 하나를 냅니다. 그 숫자가 value입니다. Token 위치마다 하나씩 나옵니다.

Head의 크기만 보면 차이가 큽니다. LM head는 parameter가 약 3억 개이고, value head는 linear layer 하나라면 약 2천 개입니다. 하지만 30B인 backbone이 같아서 model 전체 크기는 거의 같습니다. 그래서 PPO는 memory가 약 두 배 듭니다. GRPO가 critic을 없앤 이유가 이것입니다.

Value head의 구조는 논문에 나와 있지 않습니다. 그림은 linear layer 하나로 가정한 것입니다.

## 6. Critic의 학습 (1.5분) (생략 가능)

Critic은 무엇으로, 언제 학습할까요.

[위] 무엇으로 학습하느냐. Rollout이 끝나면 reward가 확정됩니다. Critic의 예측이 그 실제 reward에 가까워지도록 차이의 제곱을 줄입니다. 단순한 regression입니다.

여기서 한 가지 궁금할 수 있습니다. 앞쪽 token만 보고도 최종 reward를 맞히라고 하면, critic이 그냥 답을 외우지 않느냐는 것입니다. 비슷한 앞부분에서 어떤 rollout은 성공하고 어떤 것은 실패하기 때문에, 오차를 가장 줄이는 답은 그 평균입니다. 그래서 critic의 출력은 성공 확률로 수렴합니다.

[아래 왼쪽] 학습 전에는 pretraining으로 초기화합니다. 처음부터 value가 엉망이면 advantage도 엉망이 됩니다.

[아래 가운데] 학습 중에는 매 step, policy와 같은 batch로 update합니다. SAO는 policy를 한 번 update할 때 critic을 두 번 update합니다.

[아래 오른쪽] 학습이 끝나면 critic은 쓰지 않습니다. 배포하는 것은 policy뿐입니다.

## 7. Advantage 직관 (1.5분)

Advantage를 한 번 더 직관적으로 보겠습니다.

Critic은 token 위치마다 '이대로 가면 성공할 것 같은 정도'를 예측합니다. 어떤 token을 생성한 뒤 이 값이 올랐다면 좋은 선택이었고, 떨어졌다면 나쁜 선택이었습니다.

[표] 예를 들어 tool call이 제대로 맞아서 전망이 0.60에서 0.75로 올랐다면 그 token의 확률을 높입니다. 반대로 잘 가다가 오타 하나로 0.90에서 0.10으로 떨어졌다면, 바로 그 token의 확률을 낮춥니다.

중요한 점은, 최종 결과가 실패여도 앞에서 잘한 token은 벌을 받지 않는다는 것입니다. 최종 reward 하나로 trajectory 전체를 똑같이 평가하는 방식과의 차이입니다.

숫자는 설명을 위한 예시입니다.

## 8. PPO 수식 (2분)

지금까지의 내용을 수식으로 정리하겠습니다. 세 가지입니다.

[1번] Advantage입니다. 오른쪽의 delta는 방금 본 '전망의 변화'입니다. Reward에 다음 value를 더하고 현재 value를 뺀 값입니다. Advantage는 그 token부터 뒤쪽의 delta를 더한 것인데, 멀수록 감마와 람다를 곱해 비중을 줄입니다. 람다가 0이면 바로 다음 변화만 보고, 1이면 끝까지 다 더합니다.

[2번] Importance ratio입니다. Rollout은 조금 전의 policy가 만들었는데, 학습은 지금 policy로 합니다. 그 차이를 보정하는 값입니다. 지금 policy가 그 token에 주는 확률을, rollout을 만든 policy가 준 확률로 나눕니다. 1이면 두 policy가 같다는 뜻입니다.

[3번] PPO는 이 둘을 곱한 값을 크게 만듭니다. 다만 ratio가 1에서 너무 멀어지면 clip해서, 한 번에 너무 크게 바뀌지 않게 합니다.

역할로 보면, advantage는 신호의 흔들림을 줄이고, ratio와 clip은 학습을 안정적으로 만듭니다.

## 9. PPO와 GRPO (1.5분)

GRPO와 비교하겠습니다.

[위] 두 방법은 같은 clipped objective를 씁니다. 다른 것은 advantage를 구하는 식뿐입니다.

[왼쪽] PPO는 방금 본 대로 critic으로 구합니다. Token마다 값이 다르고, rollout 하나만 있어도 계산할 수 있습니다.

[오른쪽] GRPO는 critic이 없습니다. 대신 같은 prompt로 rollout을 여러 개 만들고, 내 reward에서 group 평균을 뺀 뒤 표준편차로 나눕니다. 그 trajectory의 모든 token이 같은 값을 받습니다.

[아래 예시] 예를 들어 8개 중 2개만 성공했다면, 성공한 trajectory의 모든 token은 약 1.73, 실패한 쪽은 약 마이너스 0.58을 받습니다.

GRPO는 critic을 없앤 대신 group이 꼭 필요합니다. 이 group이 다음에 볼 비동기 학습에서 문제가 됩니다.

## 10. Asynchronous RL (2분)

문제로 들어가기 전에, asynchronous, 즉 비동기가 무엇인지 보겠습니다.

[왼쪽] 기존 방식은 synchronous입니다. Batch의 rollout을 모두 같은 policy로 만들고, 전부 끝나면 update합니다. Agent 과제는 rollout 길이가 제각각이라, 짧은 것이 끝나도 가장 긴 것을 기다려야 합니다. 그동안 GPU가 쉽니다.

[오른쪽] Asynchronous는 rollout 생성과 update를 동시에 돌립니다. Rollout은 쉬지 않고 계속 만들고, 먼저 끝난 것이 batch 크기만큼 모일 때마다 update합니다. 파란 칸이 update이고, v1, v2는 policy의 버전입니다.

GPU가 쉬지 않는 대신 대가가 있습니다. 맨 아래의 긴 rollout을 보시면, v0으로 만들기 시작했는데 끝났을 때는 policy가 이미 v5입니다.

즉 rollout을 만든 policy와 지금 학습 중인 policy가 다릅니다. 이것을 policy lag이라고 하고, off-policy의 원인입니다. 비동기 학습은 약간의 off-policy 학습이라고 보시면 됩니다.

## 11. 문제 1: GRPO와 비동기 (1.5분)

이제 문제입니다. GRPO는 비동기와 잘 맞지 않습니다.

두 방법 모두 batch가 차야 update합니다. 차이는 무엇을 기다리느냐입니다.

[왼쪽] GRPO는 같은 prompt의 rollout 8개가 모두 있어야 advantage를 계산할 수 있습니다. 먼저 끝난 7개는 가장 느린 1개가 끝날 때까지 batch에 들어가지 못합니다. 기다리는 동안 policy는 계속 바뀌고, 정작 학습에 쓰일 때는 훨씬 오래된 data가 됩니다.

[오른쪽] SAO는 prompt당 rollout을 하나만 만듭니다. 어떤 rollout이든 먼저 끝난 것부터 batch에 채웁니다. 특정 rollout을 기다리지 않습니다.

실제로 논문의 실험에서 표준 GRPO는 약 160 step에서 성능이 붕괴했습니다.

[아래] 그래서 질문은 이것입니다. Group 없이 rollout 하나로 안정적으로 학습할 수 있는가.

## 12. 문제 2: Policy lag (2분)

두 번째 문제입니다.

[위] 비동기 PPO에는 policy가 세 개 있습니다. 지금 학습 중인 policy, update 직전의 old policy, 그리고 rollout을 실제로 만든 rollout policy입니다.

[왼쪽 아래] 기존 방식은 importance ratio를 두 개로 나눠서 따로 씁니다. 1번은 지금 policy와 old policy의 비입니다. PPO의 clip에 씁니다. Old policy에서 너무 멀어지지 않게 하는 용도입니다. 2번은 old policy와 rollout policy의 비입니다. 학습과 rollout 사이의 차이를 보정하는 weight로 씁니다.

둘 다 old policy의 확률이 필요합니다. 그런데 비동기에서는 trajectory 하나를 만드는 동안 model이 여러 번 update됩니다. 정확한 old policy 확률을 구하려면 과거 checkpoint를 전부 보관해야 하는데, 현실적으로 불가능합니다.

[오른쪽 아래] SAO는 old policy를 빼고 ratio 하나로 합칩니다. 지금 policy와 rollout policy의 비입니다. Rollout 때 기록해 둔 log-prob으로 바로 계산할 수 있습니다.

1번과 2번을 곱하면 SAO의 ratio와 같은 값입니다. 그래서 값 자체가 새로운 것은 아닙니다. 차이는 old policy를 거쳐서 둘로 나눠 쓰느냐, 하나로 쓰느냐입니다. 기준점이 old policy에서 rollout policy로 바뀌는 것이고, 이 ratio를 어떻게 걸러 쓰는지는 다음다음 장에서 봅니다.

## 13. SAO: 세 가지 설계 (1분)

SAO는 세 부분으로 되어 있습니다. 각각 방금 본 문제에 대응합니다.

[왼쪽] 첫째, DIS입니다. Old policy를 알 수 없다는 문제에 대해, rollout 때 기록해 둔 log-prob으로 ratio를 구하고, 너무 벗어난 token은 뺍니다.

[가운데] 둘째, single rollout입니다. Group 대기를 없애려고 prompt당 rollout을 하나만 씁니다. 그러면 variance가 커지므로 critic 학습을 강화합니다.

[오른쪽] 셋째, Skip-Observation GAE입니다. Observation은 model이 만든 것이 아니라서, 그 구간을 건너뛰고 advantage를 구합니다.

하나씩 보겠습니다.

## 14. DIS (2분)

첫째, DIS입니다.

[수식] 먼저 용어를 정리하겠습니다. Rollout policy와 지금 policy는 다른 model이 아니라, 같은 model의 서로 다른 시점입니다. Token을 생성하는 순간 그 token의 log-prob을 숫자로 적어 둡니다. 나중에 그 rollout으로 학습할 때, 지금 model에 같은 trajectory를 넣어 log-prob을 다시 구합니다. 둘의 차이가 ratio입니다.

저장하는 것은 model이 아니라 숫자입니다. 그래서 과거 checkpoint가 필요 없습니다.

Ratio는 그 token의 확률이 생성 이후 몇 배가 되었는지입니다. 1이면 변화가 없는 것이고, 1에서 멀수록 policy가 많이 달라진 것, 다시 말해 그 token이 낡은 data라는 뜻입니다.

[가운데 그림] 이 ratio가 정해진 구간 안에 있으면 학습에 쓰고, 밖이면 gradient에서 완전히 뺍니다.

SAO에도 policy lag는 남아 있습니다. 없애는 것이 아니라, 정확히 재고, 너무 큰 것은 버리는 방식입니다.

## 15. PPO clipping과 DIS (1.5분) (생략 가능)

표준 PPO의 clipping과 나란히 보겠습니다.

[첫 줄] Ratio의 분모가 다릅니다. PPO는 old policy, DIS는 rollout policy입니다.

[둘째 줄] 대상 token이 다릅니다. 표준 PPO는 두 경우만 멈춥니다. 좋은 token인데 확률을 이미 충분히 올렸을 때, 그리고 나쁜 token인데 이미 충분히 내렸을 때입니다. 반대 방향으로 벗어난 token은 되돌리는 것이라 안전하다고 보고 계속 학습합니다.

이 논리는 ratio가 벗어난 이유가 이번 update 때문이라는 전제에 서 있습니다. 비동기에서는 ratio가 처음부터 1이 아닙니다. 구간 밖이라는 것은 그 token이 너무 오래된 policy가 만들었다는 뜻이고, 방향이 어느 쪽이든 믿기 어렵습니다.

[셋째 줄] 그래서 DIS는 advantage 부호를 보지 않고, 구간 밖이면 전부 gradient에서 뺍니다.

더 공격적으로 걸러내는 방식인데, 논문은 이것이 비동기에서 더 안정적이었다고 보고합니다.

## 16. Single rollout과 value model (2분)

둘째입니다. Rollout을 하나만 쓰면 group 대기는 사라지지만 variance가 커집니다. 이를 줄이려면 critic이 정확해야 합니다. 논문은 세 가지를 더합니다.

[왼쪽] Critic을 더 자주 update합니다. Value가 부정확하면 advantage가 noise가 되어 policy update를 망칩니다. Policy가 바뀌면 기대값도 바뀌므로 critic이 빨리 따라가야 합니다. 그래서 policy를 한 번 update할 때 critic은 같은 batch로 두 번 update합니다.

[가운데] Attention을 freeze합니다. Critic의 gradient norm이 policy보다 훨씬 컸는데, 원인이 attention layer였고 MoE layer는 안정적이었습니다. 그래서 attention은 고정하고 MoE layer만 학습합니다.

[오른쪽] Value pretraining 데이터를 늘립니다. 학습 초기에 value가 부정확한 cold start가 큰 병목이었기 때문입니다. 다만 얼마나 늘렸는지는 논문에 없습니다.

## 17. Training dynamics (1.5분) (생략 가능)

방금 본 설계가 실제 학습에서 효과가 있는지 보여 주는 그림입니다.

[왼쪽] Explained variance입니다. Critic의 예측이 실제 reward의 변동을 얼마나 설명하는지를 나타내는 점수이고, 1에 가까울수록 정확합니다. Critic을 두 번씩 update한 SAO가 약 400 step 이후 뚜렷이 높습니다.

[가운데] Critic의 gradient norm입니다. Attention을 freeze한 SAO가 훨씬 낮고 매끄럽습니다.

[오른쪽] 걸러지는 token의 비율입니다. DIS가 없는 VAPO는 거의 0입니다. 낡은 token을 걸러내지 못하고 약 90 step에서 붕괴합니다. VAPO는 LLM용 표준 PPO에 해당하는 기존 방법입니다.

## 18. Skip-Observation GAE (1.5분)

셋째입니다.

[그림] 처음에 본 것처럼 agent의 trajectory는 action과 observation이 번갈아 나옵니다.

표준 GAE는 인접한 token끼리 value 차이를 구합니다. 그런데 observation은 model이 만든 것이 아닙니다. Action의 끝에서 observation으로 넘어가는 지점의 value 차이는 model의 선택과 무관한 noise입니다.

그래서 SAO는 observation 구간을 건너뜁니다. Action의 마지막 token과 다음 action의 첫 token을 직접 이어서 차이를 구합니다.

Model이 생성하지 않은 token은 advantage 계산에서 뺀다, 이렇게 기억하시면 됩니다.

## 19. Token-level과 step-level (1분)

자연스러운 의문이 하나 있습니다. Agent는 turn 단위로 움직이니, turn 안의 token에 같은 advantage를 주는 것이 낫지 않을까.

[표] 논문이 이 방식을 실험했습니다. Turn 안의 value를 평균하는 방식과, 마지막 token의 value만 쓰는 방식입니다. 같은 400 step에서 둘 다 token 단위보다 낮았습니다.

[그림] Training reward도 token 단위가 더 높습니다.

논문의 해석은, 한 turn 안에서도 reasoning이 길게 이어지고 그 안에서 논리가 바뀌는 지점이 있어서, token 단위의 세밀한 signal이 필요하다는 것입니다.

다만 이 비교는 math reasoning에서만 했습니다. 300 turn까지 가는 coding에서는 확인되지 않았습니다.

## 20. 실험 설정 (1분)

실험 설정입니다.

[왼쪽 위] Base model은 Qwen3-30B-A3B-Thinking-2507입니다. 이하 줄여서 Qwen3-30B-A3B라고 하겠습니다. Math reasoning에서는 GPT-OSS-120B가 만든 tool-integrated reasoning 데이터로 먼저 SFT를 하고, 그 model로 policy와 critic을 초기화합니다.

[오른쪽 위] Batch는 128입니다. SAO는 prompt 128개에 rollout 하나씩, GRPO는 prompt 16개에 rollout 8개씩입니다.

[왼쪽 아래] 평가는 math reasoning 네 개와 SWE-Bench Verified입니다.

[오른쪽 아래] 비교 대상은 표준 GRPO와, 여기에 DIS만 붙인 GRPO입니다.

참고로 RL 단계에서 어떤 문제로 학습했는지는 논문에 나와 있지 않습니다.

## 21. 결과 요약 (1분)

결과를 먼저 한눈에 보겠습니다. 회색이 baseline, 진회색이 GRPO, 파란색이 SAO입니다.

다섯 benchmark 모두에서 SAO가 가장 높습니다. 왼쪽 네 개가 math reasoning, 맨 오른쪽이 coding입니다.

한 가지 주의할 점이 있습니다. Math reasoning의 GRPO 막대는 표준 GRPO이고 붕괴 직전 값입니다. Coding 쪽은 DIS를 붙인 GRPO입니다. 두 막대가 같은 방법이 아닙니다.

## 22. Math reasoning (1.5분)

Math reasoning의 전체 표입니다.

[위 세 줄] 기울인 글씨는 참고용 대형 model입니다.

[가운데] Qwen3-30B-A3B 기반입니다. SFT model이 AIME2025에서 80.4입니다. 표준 GRPO는 84.2입니다. 약 160 step에서 붕괴해서 그 직전 값입니다. GRPO에 DIS를 붙이면 93.5로 크게 오릅니다.

[맨 아래] SAO는 97.3입니다.

SFT 대비 네 benchmark에서 13에서 21 point 올랐습니다. AIME2025와 BeyondAIME는 GPT-5 High보다 높고, 나머지 둘은 조금 낮습니다.

공정한 비교 대상은 붕괴하지 않은 GRPO with DIS입니다. 그 기준으로는 AIME2025에서 3.8 point 차이입니다.

## 23. Training curve (1분)

학습 곡선입니다.

하늘색이 표준 GRPO인데, 세 benchmark 모두 초반에 급락합니다. 진한 파란색이 DIS를 붙인 GRPO, 보라색이 SAO입니다. 둘 다 약 1,000 step까지 안정적으로 학습됩니다.

DIS만 붙여도 붕괴는 막을 수 있다는 것이 첫 번째로 읽을 점입니다.

두 번째는, 초반에는 둘이 비슷하다가 약 400 step 이후 SAO가 앞서기 시작한다는 점입니다.

## 24. Coding (1분)

Coding 결과입니다.

[왼쪽] Base model이 23.0, GRPO with DIS가 27.0, SAO가 29.8입니다. Math reasoning만큼 격차가 크지는 않지만 순서는 같습니다.

[오른쪽] 설정입니다. Coding은 SFT 없이 base model에서 바로 RL을 시작했습니다. OpenHands로 최대 300 turn입니다.

SWE-Bench는 반복 횟수나 분산이 보고되지 않았습니다. 2.8 point 차이를 해석할 때 감안해야 합니다.

## 25. Ablation (1.5분)

설계를 하나씩 뺀 실험입니다. 맨 위가 SAO입니다.

[둘째 줄] Critic update를 한 번으로 줄이면 BeyondAIME가 5 point 떨어집니다.

[셋째 줄] Attention freeze를 풀고 전체를 학습하면 AIME2025가 6.7 point 떨어집니다.

[넷째 줄] DIS가 없는 VAPO는 학습 도중 붕괴합니다.

[다섯째 줄] 가장 큰 차이는 마지막 줄입니다. Critic 대신 최근 reward의 평균을 기대값으로 쓰면 17에서 20 point 떨어집니다.

잘 학습된 critic이 이 방법의 핵심이라는 뜻입니다.

## 26. Online learning (2분)

마지막 실험입니다. 사용자의 취향이 도중에 바뀌어도 model이 따라갈 수 있는지를 봤습니다.

실제 서비스에서는 한 요청에 응답이 하나뿐이고, 그 하나에만 피드백이 옵니다. Group이 필요한 GRPO로는 할 수 없는 설정입니다.

과제는 글쓰기입니다. 선호하는 문체가 학습 도중 cute, chuunibyou, classical 순서로 바뀝니다. 회색 띠가 바뀌는 시점입니다.

[왼쪽] 문체별로 얼마나 자주 쓰는지입니다. 선호가 바뀔 때마다 이전 문체는 회색 띠 안에서 거의 0으로 떨어지고, 새 문체가 올라옵니다.

[오른쪽] 학습 중 reward입니다. 비교 대상은 critic 대신 최근 reward 128개의 평균을 쓰는 방법입니다. 논문은 SAO가 더 빨리, 더 높이 회복한다고 설명합니다. 다만 그림을 그대로 보면 차이가 크지는 않습니다. 첫 구간에서는 오히려 비교 대상이 더 높고, 선호가 바뀐 뒤 두 구간에서 SAO가 더 높게 회복합니다. 한 번 실행한 결과라 크게 해석하기는 어렵습니다.

이 실험의 핵심은, 응답 하나만으로도 학습이 된다는 점입니다.

## 27. 한계 (1.5분)

한계입니다.

[왼쪽] 실험이 Qwen3-30B-A3B 하나에서만 이루어졌습니다. 더 작은 model이나 다른 환경에서도 같은 결론이 나올지는 모릅니다.

[가운데] 학습된 critic과 token 단위 log-prob이 필요합니다. Critic 때문에 memory가 약 두 배 들고, 생성 중의 log-prob을 보존하는 infra가 있어야 합니다.

[오른쪽] Online learning은 통제된 simulation입니다.

논문에 없는 정보도 짚어 두겠습니다. RL 학습에 쓴 문제와 reward 기준, value pretraining 데이터가 공개되지 않아서 재현하기 어렵습니다. 비동기의 장점인 학습 시간에 대한 비교 수치도 없습니다.

그리고 개별 요소는 대부분 기존에 있던 것입니다. 뼈대는 PPO이고, 논문의 기여는 비동기 multi-turn 환경에서 PPO가 무너지지 않게 하는 수정들의 조합입니다.

## 28. MiMo-V2.6 (1.5분) (생략 가능)

비슷한 문제를 다른 방법으로 푼 사례를 하나 소개합니다. Xiaomi의 MiMo-V2.6입니다.

[표] SAO는 GRPO를 버리고 critic으로 돌아갔습니다. MiMo-V2.6은 반대로 GRPO를 유지합니다. Prompt당 rollout 16개를 씁니다.

대신 최종 reward만 쓰는 문제를 두 가지 장치로 보완했습니다. 첫째는 segment penalty입니다. 잘못된 tool call이나 format 오류가 난 token을 masking합니다. 둘째는 grader agent입니다. 성공한 trajectory끼리 비교해서 더 간결하게 푼 쪽에 advantage를 더 줍니다.

두 논문은 방법은 다르지만 같은 결론에 도달했습니다. Multi-turn agent 학습에는 최종 reward 하나로는 부족하고, 중간 단계에 대한 signal이 필요하다는 것입니다.

이 장의 내용은 technical report의 요약 글을 근거로 한 것입니다.

## 29. 정리 (1분)

정리하겠습니다.

[문제] 비동기 agent 강화학습에서는 group 대기와 policy lag 때문에 off-policy가 커지고 학습이 불안정해집니다.

[방법] SAO는 세 가지로 답합니다. 기록해 둔 log-prob으로 ratio를 구하고 벗어난 token을 빼는 DIS, prompt당 rollout 하나와 강화된 critic, 그리고 observation을 건너뛰는 token 단위 advantage입니다.

[결과] 약 1,000 step을 안정적으로 학습했고, math reasoning과 SWE-Bench Verified에서 GRPO를 앞섰습니다.

한 줄로 줄이면, group 대신 rollout 하나, 그리고 좋은 critic입니다.

감사합니다. 질문 받겠습니다.
