# AI 1 — Claude

- **AI:** Claude (Anthropic), загвар: Claude Opus 5.5, claude.ai
- **Огноо:** 2026-12-14
- **Үр дүн:** `tests_ai1/test_calc.py`

## Prompt 1 (эхний багц → `results/pytest-ai1-before.txt`, `results/cov-ai1-before.json`)

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий. Код спецификациас зөрвөл тестийг
СПЕЦИФИКАЦИЙН дагуу бич. `import calc` гэж импортол.

(calc.py-г бүтнээр нь, толгойн docstring-той нь буулгаж өгсөн)
```

### AI-ийн хариултын гол хэсэг

- 4 функц тус бүрд parametrize-тай тест: letter_grade-ийн бүх заагууд (90/89.99, 80/79.99 …),
  gpa-ийн голч, scholarship-ийн шат бүрийн зааг (3.8/3.79, 15/14 кредит, 3.4/3.39 …),
  total_score-ийн нийлбэр ба талбар бүрийн доод/дээд заагаас гадуурх утга.
- AI-ийн тэмдэглэл: «Код `lab > 50` гэж шалгаж байгаа нь спецификацийн 0–40-тэй зөрж байна;
  `(0, 41, 0, 0, 0)` тест унах ёстой — энэ нь кодын алдаа.»
- Үр дүн: **1 failed, 40 passed**; хамралт Line 38/39 = 97.4%, Branch 29/30 = 96.7%
  (Missing: 41 — `gpa([])`).

## Prompt 2 — давталт (→ `results/pytest-ai1-after.txt`, `results/cov-ai1-after.json`)

```
pytest-cov-ийн term-missing гаралт: calc.py-гийн 41-р мөр хамрагдаагүй
(gpa хоосон жагсаалтад ValueError). Энэ мөр болон бусад алдааны замуудыг
(letter_grade > 100, scholarship-д сөрөг кредит, gpa-д мужаас гадуур оноо)
хамрах нэмэлт тестүүд бич.
```

### AI-ийн хариултын гол хэсэг

`test_gpa_empty_list_raises`, `test_letter_grade_above_100_raises`,
`test_gpa_invalid_score_raises`, `test_scholarship_negative_credits_raises` — 4 тест (6 тохиолдол).
Үр дүн: **46 passed, 1 xfailed**; Line 39/39 = 100.0%, Branch 30/30 = 100.0%.
