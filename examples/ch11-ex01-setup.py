# ch11-ex01.md 의 모든 파이썬 블록 앞에 붙는 공통 코드(mapping 의 prelude).
# 이 파일을 고치면 모든 블록이 저절로 다시 돈다.
import json
import math
import os
import random
from statistics import fmean, pvariance

random.seed(2013)              # 시드를 고정하면 언제 돌려도 같은 표본이 나온다

balls = range(1, 1000)         # 상자 안의 공 1..999 (모집단)
n = 30                         # 한 번에 뽑는 공의 수
reps = 200                     # 되풀이하는 횟수

mean = fmean(balls)
se = math.sqrt(pvariance(balls) / n)     # 표본평균의 (이론) 표준편차
xbars = [fmean(random.sample(balls, n)) for _ in range(reps)]


def ndvars(**values):
    """본문에서 {{=이름}} 으로 부를 값을 내놓는다."""
    with open(os.environ["NDHMD_VARS"], "w", encoding="utf-8") as f:
        json.dump(values, f, ensure_ascii=False)


def histogram(xs, lo=350, hi=650, width=25):
    """도수분포를 세어 pgfplots 막대그래프 코드를 찍는다."""
    counts = [sum(a <= x < a + width for x in xs) for a in range(lo, hi, width)]
    points = " ".join(f"({a + width / 2},{c})" for a, c in zip(range(lo, hi, width), counts))
    print(r"\begin{center}\begin{tikzpicture}")
    print(r"\begin{axis}[width=0.9\linewidth, height=5cm, ybar, bar width=9pt,")
    print(r"  ymin=0, xlabel={표본평균}, ylabel={도수}]")
    print(r"\addplot coordinates {" + points + "};")
    print(r"\end{axis}\end{tikzpicture}\end{center}")
