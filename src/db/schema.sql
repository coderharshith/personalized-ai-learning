CREATE TABLE IF NOT EXISTS students (
id INT AUTO_INCREMENT PRIMARY KEY,
external_id VARCHAR(64) UNIQUE,
name VARCHAR(128),
email VARCHAR(128),
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE IF NOT EXISTS assessments (
id INT AUTO_INCREMENT PRIMARY KEY,
student_id INT,
quiz_id VARCHAR(64),
score FLOAT,
taken_at DATETIME,
FOREIGN KEY (student_id) REFERENCES students(id)
);


CREATE TABLE IF NOT EXISTS events (
id INT AUTO_INCREMENT PRIMARY KEY,
student_id INT,
reading_time_min FLOAT,
attendance_rate FLOAT,
assignments_completed INT,
captured_at DATETIME,
FOREIGN KEY (student_id) REFERENCES students(id)
);


CREATE TABLE IF NOT EXISTS materials (
id INT AUTO_INCREMENT PRIMARY KEY,
title VARCHAR(255),
topic VARCHAR(128),
url TEXT,
content MEDIUMTEXT
);


CREATE TABLE IF NOT EXISTS embeddings (
id INT AUTO_INCREMENT PRIMARY KEY,
material_id INT,
vector BLOB,
FOREIGN KEY (material_id) REFERENCES materials(id)
);


CREATE TABLE IF NOT EXISTS recommendations (
id INT AUTO_INCREMENT PRIMARY KEY,
student_id INT,
material_id INT,
score FLOAT,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
FOREIGN KEY (student_id) REFERENCES students(id),
FOREIGN KEY (material_id) REFERENCES materials(id)
);