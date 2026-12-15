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
