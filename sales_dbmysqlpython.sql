-- Create the database
CREATE DATABASE IF NOT EXISTS coffee_shop;
USE coffee_shop;

-- Create the sales table
CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date VARCHAR(20),
    payment_type VARCHAR(10),
    amount DECIMAL(10,2),
    coffee_type VARCHAR(50)
);

-- Insert sample data (25 rows)
INSERT INTO sales (date, payment_type, amount, coffee_type) VALUES
('01-03-2024', 'card', 38.7, 'Latte'),
('01-03-2024', 'card', 38.7, 'Hot Chocolate'),
('01-03-2024', 'card', 28.9, 'Americano'),
('01-03-2024', 'card', 38.7, 'Latte'),
('01-03-2024', 'card', 33.8, 'Americano with Milk'),
('02-03-2024', 'card', 28.9, 'Americano'),
('02-03-2024', 'cash', 40.0, 'Latte'),
('02-03-2024', 'card', 33.8, 'Americano with Milk'),
('02-03-2024', 'card', 33.8, 'Americano with Milk'),
('02-03-2024', 'card', 28.9, 'Americano'),
('03-03-2024', 'cash', 40.0, 'Latte'),
('03-03-2024', 'card', 38.7, 'Latte'),
('03-03-2024', 'card', 28.9, 'Cortado'),
('03-03-2024', 'card', 38.7, 'Hot Chocolate'),
('03-03-2024', 'card', 38.7, 'Cocoa'),
('04-03-2024', 'card', 38.7, 'Latte'),
('04-03-2024', 'card', 38.7, 'Latte'),
('04-03-2024', 'card', 24.0, 'Espresso'),
('05-03-2024', 'card', 38.7, 'Latte'),
('05-03-2024', 'card', 38.7, 'Hot Chocolate'),
('05-03-2024', 'card', 38.7, 'Cocoa'),
('06-03-2024', 'cash', 35.0, 'Americano with Milk'),
('06-03-2024', 'card', 38.7, 'Cappuccino'),
('07-03-2024', 'cash', 40.0, 'Latte'),
('07-03-2024', 'card', 38.7, 'Hot Chocolate');
