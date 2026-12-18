CREATE DATABASE HBntory_retail;

USE HBntory_retail;


-- Create branches first.
CREATE TABLE branches (
    branch_id INT UNSIGNED PRIMARY KEY,
    address VARCHAR(124) NOT NULL,
    post_code SMALLINT(62)
);

-- Create users.
CREATE TABLE users (
    user_id INT UNSIGNED PRIMARY KEY,
    name VARCHAR(62) NOT NULL,
    password VARCHAR(124) NOT NULL,
    phone_mob CHAR(10),
    active BOOL NOT NULL
);

-- Create employees after users and branches.
CREATE TABLE employees (
    user_id INT UNSIGNED,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    branch_id INT UNSIGNED,
    FOREIGN KEY (branch_id) REFERENCES branches(branch_id),
    role TINYTEXT NOT NULL
);

-- Create stock after branches.
CREATE TABLE stock (
    product_id INT UNSIGNED,
    stock SMALLINT UNSIGNED NOT NULL,
    branch_id INT UNSIGNED,
    FOREIGN KEY (branch_id) REFERENCES branches(branch_id),
    last_updated TIMESTAMP
);


-- Insert branches.
INSERT INTO branches VALUES
(0, "1234 Collins St, Docklands", 3008),
(1, "49 Park St, Hawthorn", 3122),
(2, "161 Church St, Manifold Heights", 3218);


-- Insert users.
INSERT INTO users VALUES
(0, "Ben_Urich", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0466375910", 1),
(1, "Jimmy_Olsen", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0415673198", 1),
(2, "Louis_Lane", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0485769132", 1),
(3, "James_Jona_Jamason", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0491347655", 0),
(4, "April_O'Neil", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0411689335", 1),
(5, "Tintin", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0399974563", 1),
(6, "Peter_Parker", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0374469512", 0);


-- Insert employees.
INSERT INTO employees VALUES
(0, 0, "Admin"),
(1, 1, "common user"),
(2, 1, "common user"),
(3, 0, "common user"),
(4, 2, "common user"),
(5, 2, "common user"),
(6, 0, "common user");


-- Insert stock records.
INSERT INTO stock (product_id, stock, branch_id, last_updated) VALUES
(3, 100, 0, CURRENT_TIMESTAMP),
(3, 50, 2, CURRENT_TIMESTAMP),
(27, 100, 2, CURRENT_TIMESTAMP),
(48, 49, 1, CURRENT_TIMESTAMP),
(48, 98, 0, CURRENT_TIMESTAMP),
(23, 700, 1, CURRENT_TIMESTAMP),
(100, 598, 0, CURRENT_TIMESTAMP);
