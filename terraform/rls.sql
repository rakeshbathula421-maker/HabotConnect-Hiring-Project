-- Example Row-Level Security Policy

CREATE ROW ACCESS POLICY student_access
ON `project.dataset.students`
GRANT TO ("group:data-team@example.com")
FILTER USING (TRUE);