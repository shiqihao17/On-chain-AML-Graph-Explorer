"""CSV-backed MVP placeholder.

The MVP intentionally avoids a database. This module marks the boundary where a
future persistent store can be introduced without changing API route imports.
"""

DATABASE_KIND = "csv"
