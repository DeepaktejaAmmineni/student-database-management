-- SQL schema placeholder
-- ===========================================
-- Create Database
-- ===========================================

CREATE DATABASE IF NOT EXISTS student_management;

USE student_management;

-- ===========================================
-- Users Table
-- ===========================================

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL
);

-- ===========================================
-- Students Table
-- ===========================================

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(10),
    department VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(15)
);

-- ===========================================
-- Default Login User
-- Username : admin
-- Password : admin123
-- ===========================================

INSERT INTO users(username, password)
VALUES
('admin','admin123');

-- ===========================================
-- Sample Students
-- ===========================================

INSERT INTO students(name, age, gender, department, email, phone)
VALUES
('Rahul Kumar',21,'Male','Computer Science','rahul@gmail.com','9876543210'),

('Priya Sharma',20,'Female','Information Technology','priya@gmail.com','9876543211'),

('Arjun Reddy',22,'Male','Mechanical','arjun@gmail.com','9876543212'),

('Sneha Patel',21,'Female','Electronics','sneha@gmail.com','9876543213'),

('Karthik Rao',23,'Male','Civil','karthik@gmail.com','9876543214');

-- ===========================================
-- Verify Data
-- ===========================================

SELECT * FROM users;

SELECT * FROM students;