# 1장 - AI가 쓴 코드의 버릇

`1단계 알아보기` | **한국어** | [English](../../content_en/ch01/README.md) | [전체 목차](../../README.md) | [SOURCES](../../SOURCES.md)

> 들어가며에서 분기를 세는 이야기를 했어요.

## 이 장의 자리

| 자리 | 제목 |
|---|---|
| 1.1 | 그럴듯함의 정체 |
| 1.2 | 버릇 열 가지 |
| 1.3 | 시킨 것과 받은 것을 나란히 |
| 1.4 | 실패 지도 일곱 자리 |
| 1.5 | 30초 첫 판정 |

## 한 장 요약

- 단정한 문체는 정확성의 증거가 아니라 의심을 끄는 장치다
- 버릇 열 가지는 결함이 아니라 어디를 볼지 정해 주는 신호다
- 시킨 세 줄과 받은 75줄 사이에 코드가 스스로 정한 것이 일곱 개 있었다
- 찾은 것은 나열하지 말고 일곱 자리에 찍는다. 빈 자리가 다음에 볼 곳이다
- 세 질문으로 30초 안에 읽을지 되돌릴지 정한다

**다음 장에서 뒤집히는 것: 읽기로 정한 코드도 위에서 아래로 읽으면 안 돼요.**

## 이 장에서 푸는 말

| 말 | 뜻 |
|---|---|
| 그럴듯함 | 맞아 보이게 만드는 성질. 맞는 것과는 다른 성질이다 |
| 경계값 | 조건이 뒤집히는 바로 그 값. 5만원 이상이면 5만원이 경계값 |
| 버림 | 소수점 아래를 잘라 버리는 것. `int()` 는 반올림이 아니다 |
| 버릇 | 쓴 쪽이 남기는 버릇. 결함이 아니라 볼 자리를 알려주는 표시 |
| 자리표시자 | 나중에 채우겠다고 적어 둔 자리. 대개 안 채워진다 |
| 삼킨다 | 예외를 잡고 아무에게도 안 알리는 것 |
| 암묵 요구 | 말한 적 없는데 있어야 한다고 여겨진 것 |
| 기본값 | 아무 말 없을 때 쓰이는 값. 리뷰에서 가장 안 보인다 |
| 범위 확장 | 시킨 적 없는 기능이 슬금슬금 붙는 것 |
| 실패 지도 | 무너질 수 있는 자리를 일곱 칸으로 나눠 놓은 그림 |
| 자리를 찍는다 | 이 결함이 일곱 칸 중 어디에 속하는지 정하는 것 |
| 회귀 | 되던 것이 안 되게 되는 일 |
| 디프 | 무엇이 달라졌는지만 뽑아 보여주는 화면 |
| 판정 | 읽을지 되돌릴지 정하는 것. 좋다 나쁘다가 아니다 |
| 드라이브바이 리뷰 | 지나가며 한마디 던지는 리뷰. 대개 도움이 안 된다 |

## 먼저 말한 사람

> "프로그램 테스트는 버그의 존재를 보일 수는 있어도, 버그가 없음을 보이지는 못한다" [확립]  
> 에츠허르 데이크스트라, Notes on Structured Programming (EWD249), 1970  
> 1969년 나토 회의 기록에 조금 다른 판본이 먼저 나와요.  
> 초록불이 증거가 아니라면, 무엇을 증거로 삼을지부터 정해야 해요.

## 되돌려보내는 문장

**1.1 그럴듯함의 정체**

> 5만원 이상은 포함이에요. 49,999원과 50,000원 두 값으로 테스트를 같이 주세요.

**1.2 버릇 열 가지**

> 예외를 삼키지 말고 올려 주세요. 거절과 오류가 같은 값으로 나오면 안 돼요.

**1.3 시킨 것과 받은 것을 나란히**

> 기본값을 넣지 말고 인자로 받으세요. 값을 정해야 하는 자리는 저에게 물어보세요.

**1.4 실패 지도 일곱 자리**

> 만료일 당일은 쓸 수 있나요, 없나요. 정해 주시면 그 값으로 테스트를 넣을게요.

**1.5 30초 첫 판정**

> 인자는 세 개 이하로, 함수는 한 화면에 들어오게 나눠 주세요. 그다음에 읽을게요.

## 예제 돌려 보기

```bash
cd code
python3 -m pytest tests -q
```

- [`code/asis/path0/got.py`](../../code/asis/path0/got.py)
- [`code/asis/path1/got.py`](../../code/asis/path1/got.py)
- [`code/asis/path1/got2.py`](../../code/asis/path1/got2.py)
- [`code/asis/path1/human.py`](../../code/asis/path1/human.py)
- [`code/asis/path1/marked.py`](../../code/asis/path1/marked.py)
- [`code/asis/path1/marked2.py`](../../code/asis/path1/marked2.py)
- [`code/asis/path1/out-probe.txt`](../../code/asis/path1/out-probe.txt)
- [`code/asis/path2/got.py`](../../code/asis/path2/got.py)
- [`code/asis/path2/marked.py`](../../code/asis/path2/marked.py)
- [`code/asis/path2/out-probe.txt`](../../code/asis/path2/out-probe.txt)
- [`code/asis/path5/got.py`](../../code/asis/path5/got.py)
- [`code/reviewshop/coupon.py`](../../code/reviewshop/coupon.py)
- [`code/reviewshop/points.py`](../../code/reviewshop/points.py)
- [`code/reviewshop/refund.py`](../../code/reviewshop/refund.py)
- [`code/reviewshop/shipping.py`](../../code/reviewshop/shipping.py)

## 이 검문이 헐거운 지점

- 하나, 30초라는 숫자는 제 손 기준이에요. 저는 이 세 질문을 500번쯤 했어요. 처음 하시면 3분 걸려요. 그게 정상이에요.
- 둘, 자리를 못 찍는 지적은 하지 말라고 썼는데, 팀 규칙을 세우는 자리에서는 취향 이야기도 해야 해요. 그 경계를 저도 아직 잘 못 그어요.
- 셋, 버릇 목록은 파이썬 서비스 코드에서 뽑았어요. 다른 언어에서는 다를 거예요.

---

이전 [들어가며](../ch00/README.md) | [전체 목차](../../README.md) | 다음 [2장 사람이 쓰는 코드, AI가 쓰는 코드](../ch02/README.md)

이 장에서 틀린 곳을 찾으셨다면 [사실 오류로](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), 출처 표시가 어긋났다면 [표시 이의로](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml) 적어 주세요.
