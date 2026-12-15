# Лаб 13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM

- **Овог нэр:** С. Азжаргад
- **Оюутны код:** B232270052
- **Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
- **Орчин:** Windows, cmd.exe, Python venv

`python --version` ба `pip freeze | findstr /I "pynguin hypothesis pytest mutmut"` (Windows дээрх `grep -iE`-ийн оронд):

```
Python 3.12.10
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

`calc.py` лабын турш өөрчлөгдөөгүй: `git diff Starter HEAD -- calc.py` хоосон.
## Хэсэг A — Pynguin
- Тест: 24 passed in 2.85s
- Хамралт: Line 37/39 = 94.9%%, Branch 28/30 = 93.3%%
- Дутуу мөр: 51, 53
- Ажиглалт: Санамсаргүй хайлт болон төрлийн хувиргалтаар олон зам хаасан ч зориуд тавьсан алдааг шууд илрүүлээгүй.

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py` — **14** шинж чанар (`@given`), **5** өөр төрөл:

| Төрөл | Шинж чанар |
|---|---|
| Гаралтын олонлог | `letter_grade` ∈ {A,B,C,D,F}; `scholarship` ∈ {0,50,70,100} |
| Муж / инвариант | `gpa` ∈ [0,4]; `total_score` ∈ [0,100]; зөрчилтэй бол тэтгэлэг үргэлж 0 |
| Алдааны гэрээ | `letter_grade` мужаас гадуур; `scholarship` gpa/кредит буруу; `total_score` **талбар бүрд** доод ба дээд талаас гадуур (5 талбар × 2 = 10 тохиолдол) |
| Монотон | оноо өсөхөд үсгэн дүн муудахгүй; gpa өсөхөд тэтгэлэг буурахгүй |
| Метаморф | `gpa` дарааллаас хамаарахгүй; жагсаалтыг давхарлахад голч өөрчлөгдөхгүй |

**Өргөн мужийн стратеги.** `total_score`-ийн алдааны гэрээнд НЭГ талбарыг спекийн мужаас
гадуур (`lo - below` эсвэл `hi + above`, `below/above` ∈ 1..1000), бусад дөрвийг нь мужид нь
үүсгэсэн. Ингэснээр "бусад нь хүчинтэй" тохиолдол үргэлж бүрдэнэ. Багшийн хэмжилтэд таван
талбарыг нэгэн зэрэг өргөн мужаас үүсгэхэд энэ нь ховор (30-аас 12) байсан бол энэ
стратегиар 30 өөр seed-ээр ажиллуулахад 30-д нь олсон. Hypothesis жижиг утгыг түрүүлж
туршдаг тул `above=1..10` (lab=41..50) хэсэг хурдан хамрагддаг.

**Улаан гаралт** (`results/hypothesis-bug.txt`, B1 commit) — хумисан сөрөг жишээ (товчилсон):

```
FAILED tests_hypothesis/test_properties.py::test_total_score_field_above_range_raises[lab]
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_field_above_range_raises(
E           field='lab',
E           f={'att': 0, 'lab': 0, 'quiz1': 0, 'quiz2': 0, 'exam': 0},  # or any other generated value
E           above=1,
E       )
```

`f['lab']` нь тестийн дотор `40 + above` болж солигддог тул бодит оролт:
**`total_score(att=0, lab=41, quiz1=0, quiz2=0, exam=0)` → 41**, ValueError гараагүй.
Спецификаци: "лаб 0-40 … гадуур бол ValueError". Код `if lab < 0 or lab > 50` гэж шалгадаг тул
41..50 хооронд лабын оноо хүлээн авагдана. Үүний үр дүнд `total_score(10, 50, 10, 10, 30) = 110`
болж "буцаах утга ҮРГЭЛЖ 0-100" гэсэн инвариант ч зөрчигдөнө. Харин
`test_total_score_between_0_and_100` шинж ногоон хэвээр, учир нь тэр зөвхөн хүчинтэй оролт
үүсгэдэг. Шинж ногоон байгаа нь алдаагүйн баталгаа биш.

**Тогтоосон** (B2 commit): `@example(f={...0...}, above=1)` нэмж, `lab` параметрт
`@pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд зааг 50 (спец: 40) …")` тавив.
`calc.py`-г засаагүй. Багшийн clone дээр `.hypothesis/` байхгүй ч `@example` үргэлж ажиллаж
xfailed гарна; алдаа засагдвал XPASS болж strict тул улаан болно.

`results/pytest-hypothesis.txt` → **22 passed, 1 xfailed**;
`covpct.py results/cov-hypothesis.json` → **Line 39/39 = 100.0%, Branch 30/30 = 100.0%**.
