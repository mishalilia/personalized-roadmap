# Two repeated planning errors fixed, 6 December 2026

The runs of [20 November](2026-11-20-current-curriculum.md) and of 27 November (`reasoning_effort: low`, the setting
in use: 289/300 = 96% match, 56/60 = 93% stable) left two repeated errors:

- **P3 skipped LLM Fundamentals and Agent Workflows** in 5 of 5 runs, as "not central to speech", though
  transformers underlie speech recognition and translation.
- **P1 proved Data Foundations** in 5 of 5 runs at low reasoning, because of P1's SQL work, though P1 has never
  done data analysis or machine learning and so has never used NumPy or Pandas.

## What changed

Two rules in `src/roadmap/prompts/path.md`:

- A learner with no machine-learning or data-analysis experience studies a module built on data libraries such as
  NumPy and Pandas, even if they use another part of it every day; that part goes in `skip_topics`. Someone who
  trains models or analyses data at work is taken to use those libraries.
- A core module is skipped for the goal only when nothing in the goal builds on it, and the goal includes the
  capstone of the learner's specialization: a core module whose skills that capstone needs is studied unless the
  learner already has them.

## Results

OpenAI `gpt-6-luna`, `reasoning_effort: low`, 5 paths per profile, counted as before against the
[expected decisions](expected-decisions.md#current-curriculum-commit-9fc5573-20-modules).

| | 27 November | 6 December |
|---|---|---|
| Match | 289 / 300 = 96% | 300 / 300 = 100% |
| Stable decisions | 56 / 60 = 93% | 55 / 60 = 92% |
| Suggested level | the same in every run | the same in every run |
| P3 skips LLM Fundamentals | 5 of 5 | 0 of 5 |
| P1 proves Data Foundations | 5 of 5 | 0 of 5; studies it with SQL left out |

The decisions that vary between runs are all between accepted options: electives, and whether P1 proves or skips
modules P1 already knows.

Intermediate versions of the prompt were run the same way (297/300 and 299/300): the first made P2 skip APIs,
Containers & Deployment in 2 of 5 runs, which the computer vision capstone needs; the capstone rule fixed it.

## Other learners

To check that the rules do not change paths they should not, five more invented learners were planned once or
twice each: a data analyst aiming at data science, an ML engineer aiming at LLM applications, a complete beginner
aiming at a chatbot, a frontend developer aiming at AI web apps and a student with the goal "get a job in AI".
In the final version the analyst skips Data Foundations or studies it for exploratory analysis, naming the
NumPy, Pandas and SQL parts as known; the ML engineer studies it for data cleaning and exploratory analysis, and
proves or skips the modules of their daily work; the beginner studies the whole core. The earlier prompt had the ML
engineer prove Data Foundations on the strength of SQL, the same reasoning as P1's error. These profiles have no expected decisions, so they are not counted
above.

Cost of all runs: about $0.15.
