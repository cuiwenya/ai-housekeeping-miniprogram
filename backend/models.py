from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    openid = db.Column(db.String(100), unique=True, nullable=False)
    nickname = db.Column(db.String(50))
    avatar_url = db.Column(db.String(200))
    address = db.Column(db.Text)
    family_members = db.Column(db.Text)
    points = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class HouseInfo(db.Model):
    __tablename__ = 'house_info'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    area = db.Column(db.Float)
    furniture_density = db.Column(db.Integer)
    ventilation = db.Column(db.Integer)
    sunlight = db.Column(db.Integer)
    oil_smoke_speed = db.Column(db.Integer)
    room_type = db.Column(db.String(20))
    dirty_gen_rate = db.Column(db.Float)
    recommended_freq = db.Column(db.String(50))

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    cleaner_id = db.Column(db.Integer, db.ForeignKey('cleaners.id'))
    scheduled_time = db.Column(db.DateTime)
    actual_arrival = db.Column(db.DateTime)
    status = db.Column(db.String(20))
    price = db.Column(db.Numeric(8,2))
    ar_markers = db.Column(db.Text)
    ai_load_score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Cleaner(db.Model):
    __tablename__ = 'cleaners'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    emotion_status = db.Column(db.String(20))
    emotion_check_time = db.Column(db.DateTime)
    avg_rating = db.Column(db.Numeric(2,1))
    total_ratings = db.Column(db.Integer)
    neighborhood_score = db.Column(db.Integer)

class NeighborhoodRating(db.Model):
    __tablename__ = 'neighborhood_ratings'
    id = db.Column(db.Integer, primary_key=True)
    cleaner_id = db.Column(db.Integer, db.ForeignKey('cleaners.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    building_unit = db.Column(db.String(20))
    rating = db.Column(db.Integer)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class HouseWearRecord(db.Model):
    __tablename__ = 'house_wear_records'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    photo_url = db.Column(db.String(200))
    location = db.Column(db.String(100))
    wear_level = db.Column(db.Integer)
    predicted_risk = db.Column(db.String(50))
    suggested_maintenance = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class FamilySchedule(db.Model):
    __tablename__ = 'family_schedules'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    member_name = db.Column(db.String(20))
    day_of_week = db.Column(db.Integer)
    leave_home = db.Column(db.Time)
    return_home = db.Column(db.Time)
    nap_start = db.Column(db.Time)
    nap_end = db.Column(db.Time)

class LightTask(db.Model):
    __tablename__ = 'light_tasks'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    photo_url = db.Column(db.String(200))
    ai_verified = db.Column(db.Boolean, default=False)
    points = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class DynamicPricingLog(db.Model):
    __tablename__ = 'dynamic_pricing_log'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    base_price = db.Column(db.Numeric(8,2))
    adjustment_rate = db.Column(db.Numeric(5,2))
    reason = db.Column(db.String(100))
    final_price = db.Column(db.Numeric(8,2))
    month_year = db.Column(db.Date)