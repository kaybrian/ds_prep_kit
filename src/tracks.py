"""Career tracks.

A track is a curated slice of the problem catalog aimed at one kind of
interview. Every run of the app starts with a track choice, and the pick is
remembered as the user's career preference. Adding a track is one new dict
here plus the section ids it should include.
"""

TRACKS = [
    {
        "id": "data_science",
        "label": "Data Science",
        "blurb": "Data wrangling, statistics and SQL. Built for analytics "
                 "and product data science interviews.",
        "sections": ["numpy", "pandas", "stats", "sql_general", "sql_banking"],
    },
    {
        "id": "machine_learning",
        "label": "Machine Learning",
        "blurb": "Model building blocks from scratch: metrics, splits, "
                 "loss functions, plus the credit risk evaluation module.",
        "sections": ["numpy", "stats", "ml", "credit"],
    },
    {
        "id": "software_engineering",
        "label": "Software Engineering",
        "blurb": "Classic coding screens (hash maps, windows, DP, binary "
                 "search) and the SQL that backend interviews ask for.",
        "sections": ["algorithms", "sql_general"],
    },
    {
        "id": "everything",
        "label": "Everything",
        "blurb": "The whole catalog: every Python domain and both SQL "
                 "sandboxes.",
        "sections": ["numpy", "pandas", "stats", "ml", "algorithms",
                     "credit", "sql_general", "sql_banking"],
    },
]

BY_ID = {t["id"]: t for t in TRACKS}


def get(track_id):
    """Return the track dict for an id, or None if it does not exist."""
    return BY_ID.get(track_id)
