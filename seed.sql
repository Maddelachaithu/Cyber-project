-- =====================================================================
-- B.Tech Cyber Security Final Year Project: Database Seed Scripts
-- Platform: Cyber Security Learning & Attack Simulation Platform
-- Save Location: /seed.sql
-- =====================================================================

USE cyber_security_platform;

-- 1. Pre-populate Courses
INSERT INTO courses (title, category, difficulty, duration) VALUES
('Web Application Security Fundamentals', 'Web Security', 'Beginner', '2 hours'),
('Secure Coding & Remediation Practices', 'Defensive Security', 'Intermediate', '3 hours');

-- 2. Pre-populate Study Modules (Course Modules)
INSERT INTO modules (course_id, title, content, order_num) VALUES
(1, 'Introduction to HTTP & Web Security', 'HTTP represents the default protocol of data transmission. Understanding request verbs, SSL handshakes, and cookie headers is fundamental to defending client applications.', 1),
(1, 'Understanding SQL Injection (SQLi)', 'SQL Injection occurs when malicious user input is direct-concatenated into SQL query logic rather than parameterized, allowing query bypass.', 2),
(2, 'Input Validation & Sanitization', 'Validation strictly restricts inputs to an allowed set of trusted values, while sanitization cleans strings of executable tokens before database ingestion.', 1);

-- 3. Pre-populate Cyber Lab Sandboxes
INSERT INTO labs (name, category, difficulty, description, vulnerability_code, remediation_guidelines) VALUES
('SQL Injection Sandbox', 'Injection', 'Easy', 'Learn to bypass login queries by introducing logical OR escapes inside login strings.', 'query = f"SELECT * FROM users WHERE name=\'{username}\' AND pwd=\'{password}\'"', 'Use SQLAlchemy parameterized bindings: User.query.filter_by(username=username).first()'),
('Reflected XSS Sandbox', 'Cross-Site Scripting', 'Easy', 'Inject executable JavaScript scripts within URL search strings to run custom DOM popups.', '<p>Search results for: {{ search_term | safe }}</p>', 'Use automatic HTML escaping engines or Jinja without the safe filter.');

-- 4. Pre-populate Quizzes
INSERT INTO quizzes (title, difficulty, time_limit_sec) VALUES
('General Cybersecurity Awareness', 'Easy', 120),
('Web Security Vulnerabilities (OWASP Top 10)', 'Medium', 180);

-- 5. Pre-populate Multiple Choice Questions (MCQs)
INSERT INTO questions (quiz_id, question_text, option_a, option_b, option_c, option_d, correct_option, explanation) VALUES
(1, 'Which represents the strongest policy for credentials security?', 'Short password with one symbol', 'Long passphrase of random words', 'Using your first name with birth year', 'Re-using the same password across standard mail channels', 'B', 'Length is the primary factor resisting brute force entropy attacks. Passphrases offer security and memorize easily.'),
(2, 'How can software developers reliably defend against injection parameters?', 'Client-side Javascript input verification', 'Regular expression blocklist filters', 'Strict prepared statements & parameterized inputs', 'Running the database server on the root user privileges', 'C', 'Parameterized queries isolate candidate parameters, forcing the execution engines to treat inputs purely as data values rather than compiled queries.');
