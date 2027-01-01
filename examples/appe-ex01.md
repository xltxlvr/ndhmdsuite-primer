---
title: 글쓰기 교실 결과
author: Nova de Hi
maketitle: true
setup: articlelike.nmd
define:
  course: 글쓰기 교실
  edition: student
---

# 성적표

| 번호 | 이름 | 반 | 점수 |
|---|---|---|---|
:::{for r in appe-ex01.csv}
| {{=r.#}} | {{=r.이름}} | {{=r.반}} | {{=r.점수}} |
:::
{env=long, caption="전체 성적", label=tab:scores}

:::{if edition=teacher}
**교사용:** 70점이 안 되는 사람은 따로 만난다.

:::{for r in appe-ex01.csv where 점수<70}
- {{=r.이름}}({{=r.반}}반)
:::
:::

# 가반에게 보내는 말

:::{for r in appe-ex01.csv where 반=가}

**{{=r.이름}}** 님, {{=course}}의 점수는 {{=r.점수}}점입니다.

:::{if r.점수>=90}
아주 잘했습니다.
:::

:::{if 70<=r.점수<90}
잘했습니다.
:::

:::{ifnot r.점수>=70}
한 번 더 해 봅시다.
:::

:::

# 과제 일정

:::{for i in 1..3}
- {{=i}}주: 글 한 편
:::
