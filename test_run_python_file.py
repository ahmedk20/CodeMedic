from functions.run_python_file import run_python_file

def run_tests():
    test_cases = [
        ("calculator", "main.py", None),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py", None),
        ("calculator", "../main.py", None),
        ("calculator", "nonexistent.py", None),
        ("calculator", "lorem.txt", None)
    ]

    for wd, fp, args in test_cases:
        print(f"Running: run_python_file({wd!r}, {fp!r}, {args})")
        result = run_python_file(wd, fp, args)
        print(result)
        print("-" * 50)

if __name__ == "__main__":
    run_tests()
