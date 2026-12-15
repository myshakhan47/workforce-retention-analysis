-- Fictional snapshot. A departure flag of NULL means the outcome is unknown.
CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY,
    department TEXT,
    left_company INTEGER CHECK (left_company IN (0, 1))
);

INSERT INTO employees (employee_id, department, left_company) VALUES
    (1, 'Operations', 1), (2, 'Operations', 0),
    (3, 'Operations', 1), (4, 'Operations', 0),
    (5, 'Sales', 1), (6, 'Sales', 0),
    (7, 'Sales', 0), (8, 'Sales', NULL),
    (9, 'HR', 0), (10, 'HR', 1),
    (11, NULL, 0), (12, NULL, 1);
