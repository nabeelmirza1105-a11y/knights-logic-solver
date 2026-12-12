# Knights — Propositional Logic Puzzle Solver

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![CS50 AI](https://img.shields.io/badge/CS50AI-Project%201a-A51C30)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-2EA44F)
![Tests](https://img.shields.io/badge/Tests-unittest-blue)

A knowledge-based AI solver for Raymond Smullyan's classic **Knights and Knaves** logic puzzles using propositional logic and recursive model checking, developed as part of **Harvard CS50's Introduction to Artificial Intelligence with Python**.

---

## Table of Contents

- [Overview](#overview)
- [How It Works](#how-it-works)
  - [Propositional Representation](#propositional-representation)
  - [Knowledge Base Design](#knowledge-base-design)
  - [Model Checking Engine](#model-checking-engine)
- [Puzzles & Logical Encodings](#puzzles--logical-encodings)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Running the Solver](#running-the-solver)
  - [Running the Test Suite](#running-the-test-suite)
- [Verification & Testing Strategy](#verification--testing-strategy)
- [References & Attribution](#references--attribution)
- [Author](#author)

---

## Overview

In a **Knights and Knaves** puzzle, every character belongs to exactly one of two types:

- **Knight** — always tells the truth (every statement they make is logically `True`).
- **Knave** — always lies (every statement they make is logically `False`).

Instead of solving each puzzle through manual human deduction, this project encodes the **domain rules** and **character statements** directly into propositional logic knowledge bases (`KB`). A model-checking inference engine then evaluates all possible truth assignments to determine which character identities are logically entailed (`KB ⊨ α`).

---

## How It Works

### Propositional Representation

Each character $X \in \{A, B, C\}$ is represented by two atomic propositional symbols:

- `XKnight` — "$X$ is a Knight"
- `XKnave` — "$X$ is a Knave"

### Knowledge Base Design

Every knowledge base combines two layers of formal logic without pre-computing answers:

1. **Structural Constraints (Domain Rules)**
   Each character must be either a knight or a knave, and never both (exclusive OR):
   $$(X_{\text{Knight}} \lor X_{\text{Knave}}) \land \neg(X_{\text{Knight}} \land X_{\text{Knave}})$$

2. **Statement Constraints (Truth-Value Mapping)**
   If character $X$ states proposition $S$, then $S$ is true **if and only if** $X$ is a knight:
   $$X_{\text{Knight}} \iff S$$
   Using `Biconditional(XKnight, S)` captures both directions cleanly:
   - If $X$ is a knight, $S$ must be true.
   - If $X$ is a knave ($\neg X_{\text{Knight}}$), $S$ must be false.

### Model Checking Engine

`logic.py` implements an object-oriented representation of propositional connectives (`Symbol`, `Not`, `And`, `Or`, `Implication`, `Biconditional`) and `model_check(knowledge, query)`:

- Recursively enumerates all $2^n$ truth assignments over the $n$ symbols present in the knowledge base and query.
- Verifies that in **every** model where `knowledge` evaluates to `True`, `query` also evaluates to `True`.
- Time complexity is $O(2^n)$ in the number of unique symbols (up to $2^6 = 64$ models for 3 characters, running instantaneously).

---

## Puzzles & Logical Encodings

| Puzzle | Characters | Spoken Statements | Deduced Identities |
| ------ | ---------- | ----------------- | ------------------ |
| **Puzzle 0** | A | **A:** *"I am both a knight and a knave."* | `A` is a **Knave** |
| **Puzzle 1** | A, B | **A:** *"We are both knaves."*<br>**B:** *(says nothing)* | `A` is a **Knave**<br>`B` is a **Knight** |
| **Puzzle 2** | A, B | **A:** *"We are the same kind."*<br>**B:** *"We are of different kinds."* | `A` is a **Knave**<br>`B` is a **Knight** |
| **Puzzle 3** | A, B, C | **A:** *"I am a knight."* or *"I am a knave."* (unknown which)<br>**B:** *"A said 'I am a knave.'"* and *"C is a knave."*<br>**C:** *"A is a knight."* | `A` is a **Knight**<br>`B` is a **Knave**<br>`C` is a **Knight** |

### Highlights of Logical Formulations

- **Puzzle 0:** `Biconditional(AKnight, And(AKnight, AKnave))`
- **Puzzle 1:** `Biconditional(AKnight, And(AKnave, BKnave))`
- **Puzzle 2:** Encodes "same kind" as `(AKnight ∧ BKnight) ∨ (AKnave ∧ BKnave)` and "different kinds" as `(AKnight ∧ BKnave) ∨ (AKnave ∧ BKnight)`.
- **Puzzle 3:** Encodes nested speech ("B says A said 'I am a knave'") as `Biconditional(BKnight, Biconditional(AKnight, AKnave))` alongside the disjunction of A's two possible statements.

---

## Project Structure

```text
knights-logic-solver/
├── logic.py          # Propositional logic classes & model_check engine (CS50 distribution)
├── puzzle.py         # Knowledge bases (knowledge0–knowledge3) and CLI runner
├── test_puzzle.py    # Automated unittest suite for entailment & consistency checks
├── .gitignore        # Excludes Python bytecode, virtualenvs, and editor metadata
└── README.md         # Project documentation
```

---

## Getting Started

### Prerequisites

- **Python 3.12** (or any compatible Python 3.x version)
- No third-party packages required — built strictly with the Python standard library.

### Running the Solver

Clone the repository and execute `puzzle.py`:

```bash
git clone https://github.com/nabeelmirza1105-a11y/knights-logic-solver.git
cd knights-logic-solver
python puzzle.py
```

**Expected Output:**

```text
Puzzle 0
    A is a Knave
Puzzle 1
    A is a Knave
    B is a Knight
Puzzle 2
    A is a Knave
    B is a Knight
Puzzle 3
    A is a Knight
    B is a Knave
    C is a Knight
```

### Running the Test Suite

```bash
python -m unittest -v
```

**Expected Output:**

```text
test_puzzle_0 (test_puzzle.TestKnightsAndKnaves.test_puzzle_0) ... ok
test_puzzle_1 (test_puzzle.TestKnightsAndKnaves.test_puzzle_1) ... ok
test_puzzle_2 (test_puzzle.TestKnightsAndKnaves.test_puzzle_2) ... ok
test_puzzle_3 (test_puzzle.TestKnightsAndKnaves.test_puzzle_3) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.002s

OK
```

---

## Verification & Testing Strategy

Because an unsatisfiable (contradictory) propositional knowledge base vacuously entails **every** statement (principle of explosion), simply checking `model_check(KB, expected)` is not sufficient on its own.

`test_puzzle.py` validates every knowledge base against two strict criteria:

1. **Logical Consistency (Satisfiability):** Confirms `model_check(KB, Not(symbol))` is `False` for every expected conclusion, ensuring no hidden contradictions exist in the knowledge base.
2. **Exact Entailment:** Confirms the complete set of entailed symbols across all six propositions matches the exact expected character identities — no missing deductions and no false positives.

---

## References & Attribution

- Course: [CS50's Introduction to Artificial Intelligence with Python — Project 1a: Knights](https://cs50.harvard.edu/ai/projects/1/knights/)
- Original Puzzles: Raymond Smullyan, *What Is the Name of This Book?* (1978)
- `logic.py` and starter template provided by CS50 staff.

---

## Author

**Nabeel Mirza**
- GitHub: [@nabeelmirza1105-a11y](https://github.com/nabeelmirza1105-a11y)