"""Application code for the prep kit.

Importing this package wires up the import paths for the practice modules,
so `import starter_numpy` works from anywhere in the app.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROBLEMS_DIR = os.path.join(ROOT, "problems")
SQL_DIR = os.path.join(ROOT, "sql")
DATA_DIR = os.path.join(ROOT, "data")

for _path in (PROBLEMS_DIR, SQL_DIR):
    if _path not in sys.path:
        sys.path.insert(0, _path)
