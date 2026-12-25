-- 创建数据库
CREATE DATABASE IF NOT EXISTS ai_housekeeping;
USE ai_housekeeping;

-- 用户表
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    openid VARCHAR(100) UNIQUE NOT NULL,
    nickname VARCHAR(50),
    avatar_url VARCHAR(200),
    address TEXT,
    family_members TEXT,
    points INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 房屋信息表
CREATE TABLE house_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    area FLOAT,
    furniture_density INT,
    ventilation INT,
    sunlight INT,
    oil_smoke_speed INT,
    room_type VARCHAR(20),
    dirty_gen_rate FLOAT,
    recommended_freq VARCHAR(50),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 订单表
CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    cleaner_id INT,
    scheduled_time DATETIME,
    actual_arrival DATETIME,
    status VARCHAR(20),
    price DECIMAL(8,2),
    ar_markers TEXT,
    ai_load_score FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (cleaner_id) REFERENCES cleaners(id)
);

-- 保洁员表
CREATE TABLE cleaners (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    phone VARCHAR(20),
    emotion_status VARCHAR(20),
    emotion_check_time DATETIME,
    avg_rating DECIMAL(2,1),
    total_ratings INT,
    neighborhood_score INT
);

-- 邻里信用联动表
CREATE TABLE neighborhood_ratings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cleaner_id INT NOT NULL,
    user_id INT NOT NULL,
    building_unit VARCHAR(20),
    rating INT CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cleaner_id) REFERENCES cleaners(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 家居损耗记录表
CREATE TABLE house_wear_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    photo_url VARCHAR(200),
    location VARCHAR(100),
    wear_level INT,
    predicted_risk VARCHAR(50),
    suggested_maintenance TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 家庭成员作息表
CREATE TABLE family_schedules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    member_name VARCHAR(20),
    day_of_week INT,
    leave_home TIME,
    return_home TIME,
    nap_start TIME,
    nap_end TIME,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 轻家务积分记录表
CREATE TABLE light_tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    photo_url VARCHAR(200),
    ai_verified BOOLEAN DEFAULT FALSE,
    points INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 动态价格记录表
CREATE TABLE dynamic_pricing_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    base_price DECIMAL(8,2),
    adjustment_rate DECIMAL(5,2),
    reason VARCHAR(100),
    final_price DECIMAL(8,2),
    month_year DATE,
    FOREIGN KEY (user_id) REFERENCES users(id)
);