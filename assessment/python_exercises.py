"""
Challenge #62 - ML Summer School 2026 (Amazon)
Domain 1 - AI & Data Intelligence | Week 1 Python Practice

Includes:
  1. Variables & Data Types demo
  2. Five beginner conditional & loop exercises with self-checks
"""


# Exercise 1: Check whether a number is Even or Odd (if/else)
def check_even_odd(number: int) -> str:
    if number % 2 == 0:
        return "Even"
    return "Odd"


# Exercise 2: Assign a grade based on marks (if/elif/else)
def assign_grade(marks: int) -> str:
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    return "F"


# Exercise 3: Sum of even numbers from 1 to n (for loop)
def sum_of_evens(n: int) -> int:
    total = 0
    for num in range(1, n + 1):
        if num % 2 == 0:
            total += num
    return total


# Exercise 4: Count vowels in a string (for loop + membership check)
def count_vowels(text: str) -> int:
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


# Exercise 5: Summary stats (min, max, average) using a loop (no external libs)
def basic_stats(numbers: list[int | float]) -> tuple[int | float, int | float, float]:
    minimum = numbers[0]
    maximum = numbers[0]
    total = 0
    for val in numbers:
        if val < minimum:
            minimum = val
        if val > maximum:
            maximum = val
        total += val
    average = round(total / len(numbers), 2)
    return (minimum, maximum, average)


def run_demo_and_checks() -> None:
    # Part 1: Variables & Data Types Demo
    challenge_id = 62
    target_accuracy = 0.85
    challenge_name = "ML Summer School 2026"
    week1_active = True

    print("=== Variables & Data Types Demo ===")
    print(f"challenge_id    = {challenge_id!r:<24} | type = {type(challenge_id).__name__}")
    print(f"target_accuracy = {target_accuracy!r:<24} | type = {type(target_accuracy).__name__}")
    print(f"challenge_name  = {challenge_name!r:<24} | type = {type(challenge_name).__name__}")
    print(f"week1_active    = {week1_active!r:<24} | type = {type(week1_active).__name__}")

    # Part 2: Self-checks for the 5 conditional & loop exercises
    checks = [
        ("Ex1 Even/Odd (18)", check_even_odd(18), "Even"),
        ("Ex1 Even/Odd (7)", check_even_odd(7), "Odd"),
        ("Ex2 Grade (92)", assign_grade(92), "A"),
        ("Ex2 Grade (68)", assign_grade(68), "C"),
        ("Ex2 Grade (41)", assign_grade(41), "F"),
        ("Ex3 Sum of Evens 1..10", sum_of_evens(10), 30),
        ("Ex4 Vowel Count ('Amazon ML')", count_vowels("Amazon ML"), 3),
        ("Ex5 Summary [12, 5, 19, 8]", basic_stats([12, 5, 19, 8]), (5, 19, 11.0)),
    ]

    print("\n=== Five Conditional & Loop Exercises (Self-Checks) ===")
    passed = 0
    for label, actual, expected in checks:
        ok = actual == expected
        if ok:
            passed += 1
        tag = "[PASS]" if ok else "[FAIL]"
        print(f"{tag} {label:<28} -> output={actual!r} (expected={expected!r})")

    print(f"\nSummary: {passed}/{len(checks)} exercise checks passed.")


if __name__ == "__main__":
    run_demo_and_checks()
