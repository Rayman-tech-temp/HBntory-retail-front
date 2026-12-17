CREATE DATABASE HBntory_retail;

USE HBntory_retail;

CREATE TABLE stock (product_id int UNSIGNED, stock smallint UNSIGNED NOT NULL, branch_id int UNSIGNED, FOREIGN KEY (branch_id) REFERENCES branches(branch_id), last_updated DATETIME DEFAULT CURRENT_TIMESTAMP);

INSERT INTO stock VALUES (3, 100, 0), (3, 50, 2), (27, 100, 2), (48, 49, 1), (48, 98, 0), (23, 700, 1), (100, 598, 0);

CREATE TABLE branches (branch_id int UNSIGNED PRIMARY KEY, address varchar(124) NOT NULL,post_code smallint(62));

INSERT INTO branches VALUES (branch_id, address, popst_code),
(0, "1234 Collins St, Docklands", 3008),
(1, "49 Park St, Hawthorn", 3122),
(2, "161 Church St, Manifold Heights", 3218);

CREATE TABLE employees (user_id int UNSIGNED, FOREIGN KEY (user_id) REFERENCES users(user_id), branch_id int UNSIGNED, FOREIGN KEY (branch_id) REFERENCES branches(branch_id), role tinytext NOT NULL);

INSERT INTO employees VALUES (0, 0, "Admin"), (1, 1, "common user"), (2, 1, "common user"), (3, 0, "common user"), (4, 2, "common user"), (5, 2, "common user"), (6, 0, "common user");

CREATE TABLE users (user_id int UNSIGNED PRIMARY KEY, name varchar(62) NOT NULL, password varchar(124) NOT NULL,	phone_mob char(10),	active bool NOT NULL);

INSERT INTO users VALUES (0, "Ben_Urich", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0466375910", 1), (1, "Jimmy_Olsen", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0415673198", 1), (2, "Louis_Lane", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0485769132", 1), (3, "James_Jona_Jamason", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0491347655", 0), (4, "April_O'Neil", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0411689335", 1), (5, "Tintin", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0399974563", 1), (6, "Peter_Parker", "$argon2id$v=19$m=65536,t=3,p=4$SRELhH4OQ1PIo/zxu9rWQg$8BoP08jPXAFNIOl/8rgC2jUJVeen1gX0WIL6+FZV2Jw", "0374469512", 0);
