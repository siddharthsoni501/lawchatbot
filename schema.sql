-- Mock Schema for Law Bot
CREATE TABLE IF NOT EXISTS old_laws (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    act_name TEXT,
    section_number TEXT,
    description TEXT
);

CREATE TABLE IF NOT EXISTS new_laws (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    act_name TEXT,
    section_number TEXT,
    description TEXT
);

CREATE TABLE IF NOT EXISTS precedents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_name TEXT,
    old_section_id INTEGER,
    new_section_id INTEGER,
    summary TEXT
);
