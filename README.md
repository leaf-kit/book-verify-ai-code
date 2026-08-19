<div align="center">

<img src="img/cover-front.png" width="360" alt="AI가 쓴 코드를 검증하는 법">

# AI가 쓴 코드를 검증하는 법

### 코더가 아니라 리뷰어로 살아남기

AI가 만든 파이썬 코드를 배포 전에 잡아내는 61가지 검증 동작


![PDF](https://img.shields.io/badge/PDF-349p-1f6f5c) ![검증 동작](https://img.shields.io/badge/%EA%B2%80%EC%A6%9D%20%EB%8F%99%EC%9E%91-61-2f6f9f) ![Python](https://img.shields.io/badge/Python-3.12-3776ab) ![예제](https://img.shields.io/badge/%EC%98%88%EC%A0%9C-%ED%85%8C%EC%8A%A4%ED%8A%B8%2093%EA%B0%9C%20%ED%86%B5%EA%B3%BC-4c9a2a) ![쓰는 조건](https://img.shields.io/badge/%EC%93%B0%EB%8A%94%20%EC%A1%B0%EA%B1%B4-%EC%B6%9C%EC%B2%98%20%ED%91%9C%EA%B8%B0%EB%A7%8C-888888)

**[한국어판 PDF 받기](https://github.com/leaf-kit/book-verify-ai-code/releases/latest)** &nbsp;&middot;&nbsp; [English](README.en.md) &nbsp;&middot;&nbsp; [장별 요약](#장별-요약) &nbsp;&middot;&nbsp; [예제 코드](code/)

</div>

---

AI에게 200줄을 받았습니다. 읽어 보니 다 맞아 보입니다. 지금 병합할까요.

그 자리에서 30분 안에 답을 내야 하는 사람을 위한 책입니다.
코드를 읽지 말고 갈래를 세라는 문장 하나를 61가지 검증 동작으로 풀었습니다.

PDF는 [릴리즈](https://github.com/leaf-kit/book-verify-ai-code/releases)에 붙어 있고, 이 저장소에는 장별 요약과 예제 코드 전부가 있습니다.
요약은 값을 주고, 책은 이유를 줍니다.

## 이 책이 다루는 것

| 무엇을 | 어디에서 |
|---|---|
| AI가 쓴 코드의 지문을 30초에 알아보기 | 1~3장 |
| 좋은 결과와 나쁜 결과를 가르는 것, 그리고 시키는 법 | 4~6장 |
| 갈래를 세고 예외 경로를 따라가기 | 7~8장 |
| 경계값, None, 숨은 상태 | 9~11장 |
| 부작용, 장황함, 자료구조, 보안, 스펙, 구조, 대규모 읽기 | 12~18장 |
| AI가 쓴 테스트, 도구로 리뷰하기, 신뢰 등급, 검사를 코드로 | 19~22장 |

## 장별 요약


**들어가며**

- [들어가며](content/ch00/README.md)

**1단계 알아보기**

- [1장. AI가 쓴 코드의 지문](content/ch01/README.md) - 자리 5개
- [2장. 사람이 쓰는 코드, AI가 쓰는 코드](content/ch02/README.md) - 자리 5개
- [3장. 지문을 찾는 연습](content/ch03/README.md) - 자리 5개

**2단계 가려내기**

- [4장. 좋은 AI 코드와 나쁜 AI 코드](content/ch04/README.md) - 자리 5개
- [5장. 리뷰하는 법](content/ch05/README.md) - 자리 4개
- [6장. 시키는 법](content/ch06/README.md) - 자리 4개

**3단계 경로**

- [7장. 갈래를 센다](content/ch07/README.md) - 자리 3개
- [8장. 예외와 조기 반환](content/ch08/README.md) - 자리 3개

**4단계 값의 끝**

- [9장. 끝과 하나 차이](content/ch09/README.md) - 자리 3개
- [10장. None과 빈 값과 0](content/ch10/README.md) - 자리 3개
- [11장. 숨은 상태](content/ch11/README.md) - 자리 3개

**5단계 넓게 보기**

- [12장. 부작용과 데이터 흐름](content/ch12/README.md) - 자리 3개
- [13장. 장황함](content/ch13/README.md) - 자리 4개
- [14장. 자료구조와 복잡도](content/ch14/README.md) - 자리 3개
- [15장. 계약과 신뢰 경계](content/ch15/README.md) - 자리 4개
- [16장. 스펙 파일을 리뷰한다](content/ch16/README.md) - 자리 5개
- [17장. 아키텍처 판단](content/ch17/README.md) - 자리 4개
- [18장. 남의 코드를 대규모로 읽는 법](content/ch18/README.md) - 자리 3개

**6단계 자동화와 신뢰**

- [19장. AI가 쓴 테스트](content/ch19/README.md) - 자리 3개
- [20장. AI보다 빠르게, AI로 보완](content/ch20/README.md) - 자리 3개
- [21장. 어디까지 믿을 것인가](content/ch21/README.md) - 자리 5개
- [22장. 검사를 코드로](content/ch22/README.md) - 자리 4개

## 예제 코드

이 책은 예제를 장마다 새로 만들지 않습니다. 결제와 환불을 다루는 서비스 하나를 스물두 장에 걸쳐 조금씩 키웁니다.

- [`code/`](code/) - 한국어판이 인용하는 코드 전부. 주석이 한국어입니다
- [`code_en/`](code_en/) - 영어판이 인용하는 같은 코드. 주석이 영어입니다

두 벌은 파일마다 줄 수가 같습니다. 책이 줄 번호로 인용하기 때문입니다.

```bash
cd code
python3 -m pytest tests -q
```

테스트 93개가 통과하면 책에 실린 코드가 전부 도는 것입니다.

폴더마다 README.md가 있어서 그 폴더에 무엇이 들어 있는지, 어느 자리에서 쓰는지 적혀 있습니다.

`asis/` 아래는 실제로 AI에게 시켜서 받은 산출물입니다. 지어낸 나쁜 코드가 아닙니다.
폴더마다 시킨 문장(`ask.md`), 받은 그대로(`got.py`), 받은 날짜와 몇 번째 시도인지(`note.md`),
문제 자리에 주석만 찍은 것(`marked.py`), 고친 것(`fixed.py`)이 있습니다.

## PDF 받기

**[최신 판 내려받기](https://github.com/leaf-kit/book-verify-ai-code/releases/latest)**

| 판 | 쪽 | 파일 |
|---|---|---|
| 한국어 | 349쪽 | [`verify-ai-code-ko`](https://github.com/leaf-kit/book-verify-ai-code/releases/latest) |
| English | 377쪽 | [`verify-ai-code-en`](https://github.com/leaf-kit/book-verify-ai-code/releases/latest) |

파일 이름 뒤에 붙는 판 번호는 만든 날짜입니다. `verify-ai-code-ko-v2026.08.20.pdf` 처럼요.

지난 판은 [릴리즈 목록](https://github.com/leaf-kit/book-verify-ai-code/releases)에 그대로 남겨 둡니다. 인용하신 쪽 번호가 안 흔들리게요.

PDF는 저장소에 커밋하지 않습니다. 판을 올릴 때마다 쌓이면 받는 쪽이 무거워지니까요.

## 고쳐 주실 것

이 책은 정확해서가 아니라 고치는 습관으로 신뢰를 얻으려고 합니다.

- [사실 오류](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml) - 연도, 수치, 코드 동작이 틀렸을 때
- [반론](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=02-refutation.yml) - 판정에 동의하지 않을 때
- [출처 표시 이의](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml) - 확립과 통설의 구분이 어긋났을 때
- [링크 제안](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=04-link-suggestion.yml) - 더 나은 1차 출처를 아실 때

본문에 쓴 명언과 논문과 회사 사례의 출처는 [SOURCES.md](SOURCES.md)에 전부 있습니다.
본문은 주소를 적지 않습니다. 종이에 적힌 주소는 몇 년이면 죽으니까요. 대신 [LINKS.md](LINKS.md)에 모아 뒀습니다.

## 쓰는 조건

책은 무료로 배포할 수 있습니다. 복사, 재배포, 인쇄, 수업과 사내 교육 자료 활용을 허용합니다.
조건은 하나, 출처 표기입니다. 저자명(리프 메타)과 책 제목을 함께 적어 주세요.

`code/`와 `code_en/`의 파이썬 코드는 더 느슨합니다. 회사 저장소에 그대로 복사해 가셔도 됩니다.

자세한 것은 [LICENSE](LICENSE)에 있습니다.

## 지은이

리프 메타 (leaf meta). 메타인지 엔지니어. 생각을 생각하는 사람.
