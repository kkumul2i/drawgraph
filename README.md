# 그림그래프

손으로 그린 선을 수식으로 바꾸고, 수식을 그래프와 소리로 만드는 그래프 그림판이에요.

**바로 열기: https://kkumul2i.github.io/drawgraph/**

- 2D 그래프, 작도, 고급 수식 입력, 함수·변수
- 3D 입체와 곡면, 자르기, 무한 렌더 거리, STL 저장
- 그래프 연주와 MP4 저장
- 이미지, 음악, 영상을 기기 안에서 그래프로 변환 (파일을 서버로 보내지 않아요)
- 따라 하는 튜토리얼
- 작품 파일(`.draw`)로 저장하고 다시 열기

## 계산 엔진

무거운 계산은 [Blood](https://github.com/anomalyco/blood)로 써서 WebAssembly로 만들었어요. 소스는 `blood/`에 있어요.

- `trace.blood`: 이미지와 영상의 윤곽을 닫힌 곡선으로 잇기
- `fit.blood`: 곡선을 직선, 원호, 포물선, 사인, 절댓값 식으로 나누기
- `tone.blood`: 노래에서 음 찾기

고친 뒤에는 `python3 blood/build.py`로 검사하고 `index.html`에 다시 넣어요. WebAssembly를 못 쓰는 브라우저에서는 같은 계산을 자바스크립트가 대신해요.

## 사용한 라이브러리

`lib/`의 [Mediabunny](https://mediabunny.dev)와 AAC 인코더는 Mozilla Public License 2.0을 따라요. 글꼴은 Google Fonts에서 불러와요.
