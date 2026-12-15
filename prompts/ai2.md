# AI 2 Prompt, Metadata & Summary

- **AI / Model:** Gemini 2.5 Pro (AI 2)
- **Date:** 2026-12-15
- **Prompt:**
  Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
  parametrize ашигла. Спецификаци нь docstring-д бий. `import calc` гэж импортол.
  Зөвхөн нэг файлын кодыг буцаа.
- **Initial Run & Repair Notes:**
  - Эхний ажиллуулалтаар (`pytest-ai2-before.txt`) 44 тестээс **36 passed, 8 failed** гарсан; хамралт **Line 39/39 (100.0%), Branch 30/30 (100.0%)** байсан.
  - Унасан 8 тестийн **7 нь AI-ийн таамаглалын/төрлийн алдаа (hallucination)**: `calc.gpa(scores)` дотроо `letter_grade(s)` дууддаг тул үсэг (`["A"]`, `["X"]`) өгөхөд `TypeError: '<' not supported between instances of 'str' and 'int'` гарсан. Эдгээрийг тоон оноонд (`[95]`, `[-1]` гэх мэт) шилжүүлж зассан.
  - **1 нь кодын зориуд суулгасан алдаа**: `test_total_score_out_of_range_raises[5-41-5-5-15]` дээр `lab=41` үед спецификациар `ValueError` гарах ёстой ч `calc.py` дээр `lab > 50` гэж бичигдсэн тул `xfail(strict=True)`-ээр тэмдэглэсэн.
  - Засварын дараа (`pytest-ai2-after.txt`) **45 passed, 1 xfailed** (нийт 46 тест), хамралт **100.0%** хэвээр хадгалагдсан.