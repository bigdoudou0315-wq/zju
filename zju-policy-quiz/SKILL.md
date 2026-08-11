---
name: zju-policy-quiz
description: Answer Zhejiang University policy and compliance quiz questions using only the bundled eight source documents on graduate academic norms, student status management, and disciplinary measures. Use when the user asks 学术规范, 学籍管理, 违纪处分, 浙江大学 policy quiz, fill-in-the-blank, single-choice, multiple-choice, or image-based exam questions that should cite exact source clauses.
---

# ZJU Policy Quiz

Use this skill to answer quiz questions strictly from the bundled Zhejiang University source documents.

## Source Boundary

Use only the eight bundled source texts in `references/sources/`. Do not use memory, web search, general law, or outside policies unless the user explicitly asks to go beyond these materials.

Read `references/materials.md` first for the source list and search hints. Load only the source files needed for the current question.

If no bundled source supports an answer, say `材料未提及` and, if helpful, name the closest related clause.

## Workflow

1. Identify the question category from the prompt prefix:
   - `[学术规范]`: search academic norm sources first, especially discipline-specific files.
   - `[学籍管理]`: search `02-graduate-student-status-management.txt`.
   - `[违纪处分]`: search `03-student-disciplinary-measures.txt`.
2. For image questions, transcribe the question and options before answering. If an option is unreadable, say so.
3. Search exact keywords from the stem and options. Use the bundled script when useful:

```bash
python scripts/search_sources.py "休学" "最长修业年限"
python scripts/search_sources.py --source status "保留入学资格"
python scripts/search_sources.py --source discipline "记过处分"
```

4. Verify the answer against the relevant clause text. Prefer exact wording over inference.
5. Answer in Chinese with:
   - the option letter and answer text, or the fill-in text;
   - `依据：` document title + article/clause number + concise original-text basis.

## Answer Style

For one question:

```text
答案：C、浙江大学
依据：《浙江大学医学、药学类研究生学术规范》第四十八条：研究成果原则上均须以浙江大学为第一署名单位……
```

For multiple questions, use compact numbered lines:

```text
36：D、以上全部
依据：《浙江大学研究生学籍管理实施办法》第十七条：……
```

When the option wording is broader than the source, explain the fit briefly. When the source gives a related answer but not the exact option, say `材料原文为...；若必须从选项中选，最接近的是...`。

## Source Priority

When multiple sources contain similar rules, prefer:

1. The document matching the question tag (`学籍管理`, `违纪处分`, or `学术规范`).
2. The discipline-specific academic norm that contains the exact phrase in the question.
3. The most recent or more general school-wide document when the question is not discipline-specific.

Always cite the exact source actually used.
