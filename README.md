# ndhmdSuite 첫걸음 — 쓰면서 배우는 ndhmd

[ndhmdSuite](https://xltxlvr.github.io/ndhmdsuite/)를 처음 대하는 분을 위한 입문서입니다.
설치 방법과 레퍼런스는 다루지 않고, 문서를 쓰는 일을 처음부터 안내합니다.

## 내려받기

- [책 (PDF)](https://github.com/xltxlvr/ndhmdsuite-primer/releases/latest/download/ndhmdsuite-primer.pdf)
- [예제 모음 (zip)](https://github.com/xltxlvr/ndhmdsuite-primer/releases/latest/download/ndhmdsuite-primer-examples.zip)

## 예제 쓰는 법

ndhmdSuite와 TeX Live(또는 MiKTeX)가 설치되어 있어야 합니다.

1. zip을 풀고 `examples/` 폴더를 ndhmdWriter의 작업공간으로 엽니다.
2. 원고를 골라 **[컴파일 ▶ 이 파일만 컴파일]**을 누릅니다. 여러 파일로 된 예제는 최상위 문서를 골라 **[컴파일 ▶ 책 컴파일]**을 누릅니다.

명령줄에서는 `examples/` 폴더에서 이렇게 합니다.

```bash
ndhmd4tex ch02-ex01.md --pdfxe
```

6장 예제는 `--pdfxe` 대신 `--pdf`를, 예제 10-2는 `--pandoc --pdfxe`를 줍니다.
11장 예제는 `--external`을 함께 줍니다(파이썬, 11-2는 gnuplot도 필요).
`ch02-ex03-broken.md`와 `ch03-ex03-trap.md`는 **컴파일이 실패하도록 만든 예제**입니다.
예제별 설명은 책의 부록 A에 있습니다.

## 기준으로 삼은 판

ndhmdSuite 5.10 (2027년 1월). hwpx2ndhmd는 4.103(ndhmdWriter 0.20.4)부터 suite에 들어 있습니다.

## 질문과 의견

[GitHub Discussions](https://github.com/xltxlvr/ndhmdsuite/discussions)

## 라이선스

책은 CC BY-NC-ND 4.0, 예제는 CC0 1.0입니다. 자세한 것은 [LICENSE](LICENSE)를 보세요.
