# 막차

한밤의 기차역 '하현역'을 돌아다니며 막차를 떠나보내는 방탈출. 혼자서도, 여덟 명까지 함께도 할 수 있습니다. 설치 없이 브라우저에서 열립니다.

- 대합실 48×26×19 m, 승강장 100 m, 기관차고 지름 48 m. 사람끼리 부딪히지 않습니다.
- 퍼즐 12개. 안내판, 짐, 편지, 선로, 눈금, 종소리는 판마다 새로 섞입니다.
- 처음이라면 첫 화면의 튜토리얼(11단계, 3분쯤)에서 조작을 직접 해 보며 익힙니다.
- 의자에서 잠든 손님 여섯 명의 잠꼬대를 듣고 잃어버린 물건을 찾아 주면 손님이 깨어나 함께 막차를 탑니다. 하지 않아도 끝까지 갈 수 있습니다.
- 막히면 수첩(Tab)에서 단계별 힌트를 보거나 문제를 건너뛸 수 있습니다.
- 방을 만든 기기가 계산하고 나머지는 직접 연결합니다(WebRTC, PeerJS). 방장이 나가면 다른 사람이 이어받습니다.

## 고치기

`docs/`가 웹에 올라가는 완성본입니다. 원본은 `src/`(놀이), `static/`(화면), `tools/`(모형과 빛 굽기, 시험)입니다.

```
npm install
node build.mjs            # dist/ 만들기
node tools/serve.mjs      # http://localhost:8123
node tools/sim.mjs        # 규칙 시험 3,000판
node tools/t2.mjs 77      # 브라우저에서 봇이 걸어 다니며 풀기
node tools/tut.mjs         # 튜토리얼 끝까지 해 보기
node tools/pas.mjs         # 잠든 손님 여섯을 깨우고 승강장으로 나오는지
python3 tools/music/waltz.py   # 음악 다섯 곡 다시 굽기 (fluidsynth, ffmpeg, FluidR3 GM)
node tools/mp.mjs         # 세 명 접속 시험(peer 필요)
node tools/back.mjs       # 방장 기기가 잠들었다 돌아왔을 때
node tools/ui3.mjs        # 첫 화면과 창을 여러 크기로 찍기
```

사람은 `tools/people/conv.py`, 스캔한 물건은 `tools/people/obj.py`로 바꿉니다. 움직이는 물건만 고쳤으면 `BAKE=0`으로 `run.py bake.py`를 돌리면 빛을 다시 굽지 않습니다.

역 모형은 블렌더 파이썬(`bpy`)으로 만듭니다: `tools/get.py`(재질 받기), `tools/mats.py`, `tools/run.py bake.py`, `tools/lm.py`.

주소 뒤에 `?q=0`(가볍게)부터 `?q=2`(좋게)까지 붙여 화질을 바꿀 수 있습니다.

## 재료

- 재질 사진: [Poly Haven](https://polyhaven.com) CC0
- 음악에 쓴 악기 소리: FluidR3 GM (Frank Wen 외) MIT
- 사람 모형과 움직임: [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox) MIT (`static/assets/p/LICENSE.txt`). 옷 색을 바꾸고 웹에 맞게 줄였습니다.
- 강아지와 코끼리 인형, 도시락 가방: Google Scanned Objects (Google Research) [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). 다각형 수를 줄였습니다. 회중시계: Poly Haven CC0
- 글꼴: 고운바탕, 송명, Noto Sans KR (SIL OFL 1.1)
- three.js, PeerJS (MIT)
- 역, 기관차, 퍼즐, 이야기, 음악, 소리는 새로 만들었습니다. 나오는 역과 사람은 모두 지어낸 것입니다.
