# 22장 - 검사를 코드로

`6단계 자동화와 신뢰` | **한국어** | [English](../../content_en/ch22/README.md) | [전체 목차](../../README.md) | [SOURCES](../../SOURCES.md)

> 마지막 장이에요.

## 이 장의 자리

| 자리 | 제목 |
|---|---|
| 22.1 | 저장소에 규칙을 심는다 |
| 22.2 | CI 에 붙이는 순서 |
| 22.3 | 무엇을 재고 무엇을 안 잴 것인가 |
| 22.4 | 나만의 점검표 |

## 한 장 요약

- 같은 지적을 세 번 했으면 저장소에 심는다
- 지침 파일은 쓰기 전에 주고, 훅은 올리기 전에 알려 준다
- 싼 검사가 앞, 사람이 마지막
- 숫자는 사람이 아니라 흐름에 붙인다
- 점검표는 되돌릴 수 없는 것에 자리를 쓴다
- 61줄을 자기 팀 일곱 줄로 접는다

## 이 장에서 푸는 말

| 말 | 뜻 |
|---|---|
| 지침 파일 | AI가 코드를 쓰기 전에 읽는 규칙 문서 |
| 훅 | 커밋이나 푸시 같은 자리에 걸어 두고 자동으로 도는 검사 |
| CI | 올린 코드를 서버가 자동으로 받아 검사하는 자리 |
| 빨리 실패 | 걸리면 뒤 검사를 안 돌리고 바로 멈추는 것 |
| 지표 | 팀 상태를 숫자로 재는 것 |
| 게이밍 | 일을 잘하는 대신 숫자만 좋게 만드는 것 |
| 점검표 | 리뷰할 때 순서대로 확인하는 목록 |
| 접는다 | 자기 팀에서 안 쓰는 줄을 지워 짧게 만드는 것 |

## 먼저 말한 사람

> "할 수 있는 것을 자동화하고, 남는 것에 사람을 쓴다" [통설]  
> 지속적 통합을 정리한 마틴 파울러의 글에 나오는 취지예요  
> 원문은 빌드 이야기라 리뷰와 맥락이 다릅니다.  
> 그래도 순서는 같아요. 기계가 먼저고 사람이 마지막입니다.

## 되돌려보내는 문장

**22.1 저장소에 규칙을 심는다**

> 이건 지침 파일에 넣고 다시 받겠습니다.

**22.2 CI 에 붙이는 순서**

> 이 검사는 사람 앞에 놓읍시다.

**22.3 무엇을 재고 무엇을 안 잴 것인가**

> 이 숫자를 팀 단위로 바꿉시다.

**22.4 나만의 점검표**

> 이건 저희 점검표 세 번째 줄에 걸립니다.

## 예제 돌려 보기

```bash
cd code
python3 -m pytest tests -q
```

- [`code/AGENTS.md`](../../code/AGENTS.md)
- [`code/asis/path78/out-order.txt`](../../code/asis/path78/out-order.txt)
- [`code/asis/path79/out-metrics.txt`](../../code/asis/path79/out-metrics.txt)
- [`code/ci/gate_order.py`](../../code/ci/gate_order.py)
- [`code/hooks/pre_commit.py`](../../code/hooks/pre_commit.py)
- [`code/metrics/roundtrips.py`](../../code/metrics/roundtrips.py)
- [`code/reviewshop/refund.py`](../../code/reviewshop/refund.py)

## 이 검문이 헐거운 지점

- 하나, 지표 이야기는 제 입장이 셉니다. 저는 사람별 숫자를 반대하는데, 그걸로 팀을 잘 굴리는 곳도 봤어요. 제 경험이 좁을 수 있습니다.
- 둘, 자동 검사를 어디까지 늘릴지는 팀 크기에 따라 달라요. 세 명짜리 팀에서 검사를 열 개 붙이면 검사 고치느라 일을 못 합니다.
- 셋, 일곱 줄은 제 팀 것이에요. 규제가 있는 곳이면 훨씬 길어야 하고, 그때는 짧게 만드는 것보다 **누가 어느 줄을 보는지** 나누는 게 낫습니다.

---

이전 [21장 어디까지 믿을 것인가](../ch21/README.md) | [전체 목차](../../README.md)

이 장에서 틀린 곳을 찾으셨다면 [사실 오류로](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), 출처 표시가 어긋났다면 [표시 이의로](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml) 적어 주세요.
