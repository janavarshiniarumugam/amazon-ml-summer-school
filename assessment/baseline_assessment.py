"""
Challenge #62 - ML Summer School 2026 (Amazon)
Domain 1 - AI & Data Intelligence | Week 1 Baseline Assessment

Interactive 15-question beginner quiz covering:
  1. Python Programming Basics (3 questions)
  2. Variables and Data Types (3 questions)
  3. Conditions and Loops (3 questions)
  4. Logical Thinking (3 questions)
  5. Basic Data Literacy & Datasets (3 questions)

Saves the student's GENUINE answers and score to results/baseline_result.json
and writes a summary to baseline_results.md.
"""

from datetime import datetime
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"
RESULTS_JSON = RESULTS_DIR / "baseline_result.json"
RESULTS_MD = BASE_DIR / "baseline_results.md"

QUESTIONS = [
    # Section 1: Python Programming Basics
    {
        "id": "Q1",
        "section": "Python Programming Basics",
        "prompt": "Which function displays output on the screen in Python?",
        "options": {"A": "show()", "B": "print()", "C": "output()", "D": "display()"},
        "answer": "B",
        "note": "print() is Python's built-in function to display text or values on screen.",
    },
    {
        "id": "Q2",
        "section": "Python Programming Basics",
        "prompt": "Which symbol starts a single-line comment in Python?",
        "options": {"A": "//", "B": "#", "C": "--", "D": "/*"},
        "answer": "B",
        "note": "Python uses # for single-line comments.",
    },
    {
        "id": "Q3",
        "section": "Python Programming Basics",
        "prompt": "What does input('Enter age: ') ALWAYS return?",
        "options": {"A": "int", "B": "float", "C": "str (text)", "D": "bool"},
        "answer": "C",
        "note": "input() always returns a string (str), so wrap it in int() or float() for math.",
    },
    # Section 2: Variables and Data Types
    {
        "id": "Q4",
        "section": "Variables and Data Types",
        "prompt": "What is the data type of 8.5 in Python?",
        "options": {"A": "int", "B": "float", "C": "str", "D": "bool"},
        "answer": "B",
        "note": "Numbers with a decimal point are stored as float.",
    },
    {
        "id": "Q5",
        "section": "Variables and Data Types",
        "prompt": "What will print(type(True)) show?",
        "options": {"A": "<class 'str'>", "B": "<class 'int'>", "C": "<class 'bool'>", "D": "<class 'logic'>"},
        "answer": "C",
        "note": "True and False are Boolean values (bool).",
    },
    {
        "id": "Q6",
        "section": "Variables and Data Types",
        "prompt": "Which expression converts the text '42' into the whole number 42?",
        "options": {"A": "str('42')", "B": "float(42)", "C": "int('42')", "D": "num('42')"},
        "answer": "C",
        "note": "int('42') converts the numeric string '42' into integer 42.",
    },
    # Section 3: Conditions and Loops
    {
        "id": "Q7",
        "section": "Conditions and Loops",
        "prompt": "How many times does the loop `for i in range(1, 5):` run?",
        "options": {"A": "3 times", "B": "4 times", "C": "5 times", "D": "6 times"},
        "answer": "B",
        "note": "range(1, 5) yields 1, 2, 3, 4 (stop value 5 is excluded), so it runs 4 times.",
    },
    {
        "id": "Q8",
        "section": "Conditions and Loops",
        "prompt": "Which keyword checks another condition after `if` in Python?",
        "options": {"A": "elif", "B": "elseif", "C": "else if", "D": "when"},
        "answer": "A",
        "note": "Python uses `elif` (short for else if).",
    },
    {
        "id": "Q9",
        "section": "Conditions and Loops",
        "prompt": "Which condition is True when a number `n` is EVEN?",
        "options": {"A": "n / 2 == 0", "B": "n % 2 == 0", "C": "n % 2 == 1", "D": "n * 2 == 0"},
        "answer": "B",
        "note": "The modulo operator % gives the remainder; even numbers leave remainder 0 when divided by 2.",
    },
    # Section 4: Logical Thinking
    {
        "id": "Q10",
        "section": "Logical Thinking",
        "prompt": "What does `5 + 2 * 3` evaluate to in Python?",
        "options": {"A": "21", "B": "11", "C": "10", "D": "13"},
        "answer": "B",
        "note": "Multiplication runs before addition: 2 * 3 = 6, then 5 + 6 = 11.",
    },
    {
        "id": "Q11",
        "section": "Logical Thinking",
        "prompt": "What comes next in the sequence: 2, 5, 11, 23, ___ ?",
        "options": {"A": "46", "B": "47", "C": "35", "D": "45"},
        "answer": "B",
        "note": "Each term follows (previous * 2) + 1: 23 * 2 + 1 = 47.",
    },
    {
        "id": "Q12",
        "section": "Logical Thinking",
        "prompt": "If `is_weekend = True` and `has_exam = False`, what is `is_weekend and has_exam`?",
        "options": {"A": "True", "B": "False", "C": "None", "D": "Error"},
        "answer": "B",
        "note": "`and` is True only when BOTH sides are True.",
    },
    # Section 5: Basic Data Literacy & Datasets
    {
        "id": "Q13",
        "section": "Basic Data Literacy & Datasets",
        "prompt": "Five students scored 10, 20, 30, 40, 50. What is the mean (average)?",
        "options": {"A": "25", "B": "30", "C": "35", "D": "40"},
        "answer": "B",
        "note": "(10 + 20 + 30 + 40 + 50) / 5 = 150 / 5 = 30.",
    },
    {
        "id": "Q14",
        "section": "Basic Data Literacy & Datasets",
        "prompt": "In a CSV dataset table, what does each ROW usually represent?",
        "options": {
            "A": "One feature / column name",
            "B": "One single record (e.g., one student or sale)",
            "C": "A chart title",
            "D": "A Python library",
        },
        "answer": "B",
        "note": "Each row represents one observation/record, and each column represents one attribute/feature.",
    },
    {
        "id": "Q15",
        "section": "Basic Data Literacy & Datasets",
        "prompt": "If 10 out of 100 student rows have a blank age cell, what issue is this?",
        "options": {"A": "Duplicate records", "B": "Missing values", "C": "Chart error", "D": "Syntax error"},
        "answer": "B",
        "note": "Blank or empty entries in a dataset are called missing values.",
    },
]


def readiness_label(score: int, total: int) -> str:
    pct = (score / total) * 100
    if pct >= 80:
        return "Strong baseline readiness"
    if pct >= 60:
        return "Moderate baseline readiness"
    return "Developing baseline (great starting point for Week 1!)"


def main() -> None:
    print("=== Challenge #62 - ML Summer School 2026 (Amazon) ===")
    print("Week 1 Baseline Assessment (15 Questions)\n")

    student_name = input("Student Name: ").strip() or "Unknown"
    register_no = input("Register Number: ").strip() or "Unknown"

    answers = []
    section_totals = {}
    section_correct = {}
    missed = []

    for q in QUESTIONS:
        print(f"\n[{q['id']} - {q['section']}]")
        print(q["prompt"])
        for key, text in q["options"].items():
            print(f"  {key}) {text}")

        while True:
            choice = input("Your answer (A/B/C/D): ").strip().upper()
            if choice in q["options"]:
                break
            print("Please enter A, B, C, or D.")

        is_ok = choice == q["answer"]
        sec = q["section"]
        section_totals[sec] = section_totals.get(sec, 0) + 1
        section_correct[sec] = section_correct.get(sec, 0) + (1 if is_ok else 0)

        answers.append(
            {
                "id": q["id"],
                "section": sec,
                "chosen": choice,
                "correct": q["answer"],
                "is_correct": is_ok,
            }
        )
        if not is_ok:
            missed.append(
                {
                    "id": q["id"],
                    "chosen": choice,
                    "correct": q["answer"],
                    "note": q["note"],
                }
            )

    score = sum(1 for a in answers if a["is_correct"])
    total = len(QUESTIONS)
    pct = round((score / total) * 100, 1)
    timestamp = datetime.now().isoformat(timespec="seconds")
    label = readiness_label(score, total)

    result = {
        "challenge": "#62 – ML Summer School 2026 (Amazon)",
        "domain": "Domain 1 – AI & Data Intelligence",
        "student_name": student_name,
        "register_number": register_no,
        "timestamp": timestamp,
        "score": score,
        "total": total,
        "percentage": pct,
        "readiness": label,
        "section_breakdown": {
            sec: {"correct": section_correct[sec], "total": section_totals[sec]}
            for sec in section_totals
        },
        "answers": answers,
        "review_notes": missed,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

    # Write Markdown summary
    lines = [
        "# Week 1 Baseline Results — Amazon ML Summer School 2026",
        "",
        f"- **Challenge:** #62 – ML Summer School 2026 (Amazon)",
        f"- **Student:** {student_name} ({register_no})",
        f"- **Completed:** {timestamp}",
        f"- **Score:** {score}/{total} ({pct}%) — {label}",
        "",
        "## Section Breakdown",
        "| Section | Score |",
        "|---------|-------|",
    ]
    for sec, stats in result["section_breakdown"].items():
        lines.append(f"| {sec} | {stats['correct']}/{stats['total']} |")

    lines.extend(["", "## Answers"])
    for a in answers:
        status = "OK" if a["is_correct"] else "MISS"
        lines.append(f"- **{a['id']}**: {a['chosen']} ({status}) — Correct: {a['correct']}")

    if missed:
        lines.extend(["", "## Review Notes"])
        for m in missed:
            lines.append(f"- **{m['id']}**: chose `{m['chosen']}`, correct `{m['correct']}` — {m['note']}")
    else:
        lines.extend(["", "## Review Notes", "- All 15 questions answered correctly!"])

    RESULTS_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n" + "=" * 52)
    print(f"SCORE: {score}/{total} ({pct}%) - {label}")
    print(f"Saved JSON : {RESULTS_JSON}")
    print(f"Saved Notes: {RESULTS_MD}")
    print("=" * 52)


if __name__ == "__main__":
    main()
