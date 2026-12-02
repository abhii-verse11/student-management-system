CREATE DATABASE IF NOT EXISTS student_management
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE student_management;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    course VARCHAR(100) NOT NULL,
    year TINYINT UNSIGNED NOT NULL,
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT chk_student_year CHECK (year BETWEEN 1 AND 8)
);

-- Optional sample records for testing the dashboard.
INSERT IGNORE INTO students (name, email, course, year, phone) VALUES
('Aarav Sharma', 'aarav@example.com', 'Computer Science', 2, '9876501234'),
('Diya Patel', 'diya@example.com', 'Information Technology', 3, '9876505678'),
('Rohan Das', 'rohan@example.com', 'Electronics', 1, '9876509876');
