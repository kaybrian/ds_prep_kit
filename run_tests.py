"""
Grade your work from the terminal.

    python run_tests.py             # grade your answers in problems/starter_*.py
    python run_tests.py solutions   # grade the reference answers (all should pass)
    python run_tests.py pandas      # grade one domain: numpy, pandas, stats,
                                    # ml, algorithms or credit
"""

from src.grader import main

if __name__ == "__main__":
    main()
