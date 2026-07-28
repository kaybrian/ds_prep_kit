"""Rich, story-style problem statements for the web app.

Keyed by (section, problem_key): ("numpy", "softmax"), ("sql_general", "q1"),
("sql_banking", "b3"), ... Markdown. The app falls back to the starter
docstring for any problem without an entry here.
"""

from .arrays_stats import STATEMENTS as _arrays_stats
from .dataframes import STATEMENTS as _dataframes
from .algorithms import STATEMENTS as _algorithms
from .ml_credit import STATEMENTS as _ml_credit
from .sql import STATEMENTS as _sql

STATEMENTS = {}
for _part in (_arrays_stats, _dataframes, _algorithms, _ml_credit, _sql):
    STATEMENTS.update(_part)
