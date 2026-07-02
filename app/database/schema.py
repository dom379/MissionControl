DATABASE_SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,
    description TEXT,

    project TEXT NOT NULL,

    priority TEXT NOT NULL DEFAULT 'Normal',

    status TEXT NOT NULL DEFAULT 'Open',

    due_date TEXT,

    created_at TEXT NOT NULL,

    completed_at TEXT
);

CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL UNIQUE,

    color TEXT,

    created_at TEXT NOT NULL
);
"""