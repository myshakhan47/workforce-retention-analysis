CREATE TABLE cohort (
    employee_id INTEGER PRIMARY KEY,
    opening_department TEXT,
    departed_in_quarter INTEGER CHECK (departed_in_quarter IN (0, 1))
);
