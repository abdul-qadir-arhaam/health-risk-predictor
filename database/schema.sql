-- Health App Database Schema
-- MySQL Database Schema for AI-Powered Health Application

CREATE DATABASE IF NOT EXISTS healthapp;
USE healthapp;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    is_active BOOLEAN DEFAULT TRUE,
    INDEX idx_email (email)
);

-- Profiles table
CREATE TABLE IF NOT EXISTS profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT UNIQUE NOT NULL,
    gender VARCHAR(10),
    date_of_birth DATE,
    weight FLOAT,
    height FLOAT,
    activity_level VARCHAR(20),
    diet_type VARCHAR(20),
    sleep_pattern VARCHAR(20),
    smoking_habit VARCHAR(20),
    drinking_habit VARCHAR(20),
    city VARCHAR(100),
    country VARCHAR(100),
    latitude FLOAT,
    longitude FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_complete BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Lab results table
CREATE TABLE IF NOT EXISTS lab_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    cholesterol FLOAT,
    hdl_cholesterol FLOAT,
    ldl_cholesterol FLOAT,
    glucose FLOAT,
    hba1c FLOAT,
    oxygen_level FLOAT,
    systolic_bp INT,
    diastolic_bp INT,
    heart_rate INT,
    body_fat_percentage FLOAT,
    muscle_mass FLOAT,
    bone_density FLOAT,
    stress_level VARCHAR(20),
    energy_level VARCHAR(20),
    sleep_quality VARCHAR(20),
    sleep_duration FLOAT,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_recorded (user_id, recorded_at)
);

-- Predictions table
CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    health_score INT NOT NULL,
    lifestyle_score INT NOT NULL,
    risks JSON,
    heart_disease_percentage FLOAT,
    diabetes_percentage FLOAT,
    obesity_percentage FLOAT,
    stroke_percentage FLOAT,
    hypertension_percentage FLOAT,
    tips JSON,
    weather_risks JSON,
    community_comparison JSON,
    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ai_model VARCHAR(100),
    confidence FLOAT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_prediction (user_id, prediction_date)
);

-- Recipes table
CREATE TABLE IF NOT EXISTS recipes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    ingredients JSON NOT NULL,
    instructions JSON NOT NULL,
    prep_time INT,
    cook_time INT,
    servings INT DEFAULT 1,
    difficulty VARCHAR(20),
    cuisine VARCHAR(50),
    meal_type VARCHAR(20),
    calories FLOAT,
    protein FLOAT,
    carbohydrates FLOAT,
    fat FLOAT,
    fiber FLOAT,
    sugar FLOAT,
    sodium FLOAT,
    is_healthy BOOLEAN DEFAULT TRUE,
    health_tags JSON,
    is_ai_generated BOOLEAN DEFAULT FALSE,
    ai_prompt TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_favorite BOOLEAN DEFAULT FALSE,
    rating FLOAT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_recipe (user_id),
    INDEX idx_meal_type (meal_type),
    INDEX idx_ai_generated (is_ai_generated)
);

-- Diet plans table
CREATE TABLE IF NOT EXISTS diet_plans (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    name VARCHAR(200) NOT NULL,
    goal VARCHAR(50) NOT NULL,
    target_weight FLOAT,
    current_weight FLOAT,
    duration INT NOT NULL,
    weight_change_per_week FLOAT,
    daily_calories INT NOT NULL,
    daily_protein FLOAT NOT NULL,
    daily_carbs FLOAT NOT NULL,
    daily_fat FLOAT NOT NULL,
    daily_fiber FLOAT,
    meal_plan JSON NOT NULL,
    dietary_restrictions JSON,
    allergies JSON,
    disliked_foods JSON,
    is_ai_generated BOOLEAN DEFAULT FALSE,
    ai_prompt TEXT,
    status VARCHAR(20) DEFAULT 'active',
    start_date DATE NOT NULL,
    end_date DATE,
    current_week INT DEFAULT 1,
    progress_notes JSON,
    recommendations JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_status (user_id, status),
    INDEX idx_goal (goal)
);

-- Reports table
CREATE TABLE IF NOT EXISTS reports (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    prediction_id INT,
    report_type VARCHAR(50) NOT NULL,
    title VARCHAR(200) NOT NULL,
    content JSON NOT NULL,
    pdf_path VARCHAR(500),
    pdf_generated BOOLEAN DEFAULT FALSE,
    pdf_generated_at TIMESTAMP NULL,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_public BOOLEAN DEFAULT FALSE,
    tags JSON,
    ai_model VARCHAR(100),
    version VARCHAR(20) DEFAULT '1.0',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (prediction_id) REFERENCES predictions(id) ON DELETE SET NULL,
    INDEX idx_user_generated (user_id, generated_at),
    INDEX idx_report_type (report_type),
    INDEX idx_pdf_generated (pdf_generated)
);

-- Insert sample data for testing
INSERT INTO users (email, password_hash, first_name, last_name) VALUES
('test@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8Kz2', 'John', 'Doe'),
('demo@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8Kz2', 'Jane', 'Smith');

INSERT INTO profiles (user_id, gender, date_of_birth, weight, height, activity_level, diet_type, sleep_pattern, smoking_habit, drinking_habit, city, country, latitude, longitude, is_complete) VALUES
(1, 'male', '1990-05-15', 75.0, 175.0, 'moderately_active', 'omnivore', 'good', 'never', 'occasional', 'New York', 'USA', 40.7128, -74.0060, TRUE),
(2, 'female', '1985-08-22', 65.0, 165.0, 'very_active', 'vegetarian', 'excellent', 'never', 'never', 'Los Angeles', 'USA', 34.0522, -118.2437, TRUE);

-- Create indexes for better performance
CREATE INDEX idx_predictions_date ON predictions(prediction_date);
CREATE INDEX idx_recipes_created ON recipes(created_at);
CREATE INDEX idx_diet_plans_created ON diet_plans(created_at);
CREATE INDEX idx_reports_created ON reports(generated_at);


