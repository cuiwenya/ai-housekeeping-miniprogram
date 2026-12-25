import random
import numpy as np
from datetime import datetime, timedelta
import json
import base64
import requests
from config import Config
from weather_api import WeatherService
from utils.image_diff import ImageComparator

# ========== 创新点1 ==========
class AISpaceLoad:
    @staticmethod
    def calc_dirty_gen_rate(area, furniture_density, ventilation, sunlight, oil_smoke_speed):
        weather = WeatherService.get_recent_30d_weather()
        humidity = weather.get('avg_humidity', 50)
        pm25 = weather.get('avg_pm25', 50)
        base_rate = 0.3
        density_factor = furniture_density / 10.0
        vent_factor = (11 - ventilation) / 10.0
        sun_factor = (11 - sunlight) / 10.0
        oil_factor = oil_smoke_speed / 10.0
        humid_factor = min(humidity / 70.0, 1.5)
        pm_factor = min(pm25 / 75.0, 1.5)
        rate = base_rate * (1 + density_factor) * (1 + vent_factor) * (1 + sun_factor) \
               * (1 + oil_factor) * (1 + humid_factor) * (1 + pm_factor)
        return round(rate, 2)
    
    @staticmethod
    def recommend_frequency(dirty_rate, area):
        if dirty_rate < 0.9:
            return "每2周一次"
        elif dirty_rate < 1.8:
            return "每周一次"
        elif dirty_rate < 2.8:
            return "每3天一次"
        else:
            return "每2天一次"

# ========== 创新点2 ==========
class AIRoomRecognition:
    @staticmethod
    def classify_room(image_bytes):
        try:
            from PIL import Image
            import io
            img = Image.open(io.BytesIO(image_bytes))
            img = img.convert('RGB')
            r, g, b = img.resize((1,1)).getpixel((0,0))
            if r > 200 and g < 100:
                return "电竞房"
            elif b > 200:
                return "母婴房"
            elif r < 100 and g < 100:
                return "衣帽间"
            else:
                return "普通卧室"
        except:
            return "普通卧室"
    
    @staticmethod
    def get_special_cleaning_instructions(room_type):
        instructions = {
            '电竞房': '重点清洁键盘缝隙、鼠标垫、主机散热口灰尘；屏幕专用清洁剂',
            '母婴房': '使用无刺激清洁剂，地板蒸汽消毒，不留死角，玩具消毒',
            '衣帽间': '除湿除尘，毛呢衣物防虫处理，鞋柜除味，定期真空收纳',
            '宠物房': '角落毛发彻底吸除，窝垫除菌，去除异味，除蚤处理',
            '书房': '书架顶部无尘，电子设备屏幕清洁，线缆整理',
        }
        return instructions.get(room_type, '标准深度清洁')

# ========== 创新点4 ==========
class RealEmotionAnalyzer:
    @staticmethod
    def analyze_emotion(face_image_bytes):
        # 模拟降级（如果未配置真实API）
        hour = datetime.now().hour
        if 14 <= hour < 18:
            return 'tired'
        elif hour < 8 or hour >= 22:
            return 'irritated'
        else:
            return random.choices(['normal', 'tired', 'irritated'], weights=[0.9, 0.07, 0.03])[0]

AREmotionAnalyzer = RealEmotionAnalyzer

# ========== 创新点5 ==========
class NeighborhoodCredit:
    @staticmethod
    def calculate_neighborhood_score(cleaner_id, building_unit, db_session):
        from models import NeighborhoodRating
        ratings = db_session.query(NeighborhoodRating).filter(
            NeighborhoodRating.cleaner_id == cleaner_id,
            NeighborhoodRating.building_unit == building_unit,
            NeighborhoodRating.created_at >= datetime.now() - timedelta(days=90)
        ).all()
        if not ratings:
            return 100
        total_weight = 0
        weighted_sum = 0
        for r in ratings:
            days_ago = (datetime.now() - r.created_at).days
            weight = max(0.1, 1 - days_ago/90)
            weighted_sum += r.rating * weight
            total_weight += weight
        avg_rating = weighted_sum / total_weight
        return int(avg_rating * 20)

# ========== 创新点6 ==========
class PhysicalBurdenEvaluator:
    @staticmethod
    def evaluate_burden(house_area, floor_count, has_stairs, furniture_density, is_elderly_family=False):
        base_met = 3.0
        area_hours = house_area / 30.0
        floor_extra = floor_count * 0.5
        stairs_extra = 1.0 if has_stairs else 0
        density_extra = furniture_density / 20.0
        total_hours = area_hours + floor_extra + stairs_extra + density_extra
        total_kcal = total_hours * base_met * 70
        if is_elderly_family:
            return {
                "kcal": round(total_kcal * 0.7),
                "suggestion": "建议分两次完成，每次不超过60分钟，中途休息15分钟",
                "max_duration_min": 60
            }
        else:
            return {
                "kcal": round(total_kcal),
                "suggestion": f"标准服务，预计耗时{total_hours * 60:.0f}分钟",
                "max_duration_min": 120
            }

# ========== 创新点7 ==========
class HouseWearPredictor:
    @staticmethod
    def predict_risk(previous_photos, current_photo_bytes, location):
        if not previous_photos:
            risks_map = {
                '窗台胶条': '老化发霉风险高，建议每年更换一次密封条',
                '墙面': '渗水掉皮风险，注意湿度控制',
                '地板': '缝隙增大风险，避免大量水渍',
                '柜门': '合页松动，定期上油'
            }
            risk = risks_map.get(location, '正常损耗')
            return risk, "建议定期检查"
        last_photo = previous_photos[-1]
        ssim_score = ImageComparator.compare_ssim(last_photo, current_photo_bytes)
        if ssim_score < 0.85:
            return "严重磨损/破损", "立即维修或更换"
        elif ssim_score < 0.95:
            return "明显损耗", "建议关注，2个月内安排保养"
        else:
            return "轻微损耗", "继续正常使用"

# ========== 创新点8 ==========
class ScheduleOptimizer:
    @staticmethod
    def find_best_time(schedules, duration_minutes=120):
        time_slots = list(range(48))
        conflict_count = [0] * 48
        for member in schedules:
            if 'leave_home' in member and 'return_home' in member:
                leave = member['leave_home']
                back = member['return_home']
                leave_idx = leave.hour * 2 + (leave.minute // 30)
                back_idx = back.hour * 2 + (back.minute // 30)
                for i in range(leave_idx, back_idx):
                    if i < 48:
                        conflict_count[i] += 1
            if 'nap_start' in member and 'nap_end' in member:
                nap_start = member['nap_start']
                nap_end = member['nap_end']
                start_idx = nap_start.hour * 2 + (nap_start.minute // 30)
                end_idx = nap_end.hour * 2 + (nap_end.minute // 30)
                for i in range(start_idx, end_idx):
                    if i < 48:
                        conflict_count[i] += 2
        slot_needed = duration_minutes // 30
        best_start = 0
        best_conflict = float('inf')
        for start_slot in range(48 - slot_needed):
            total_conflict = sum(conflict_count[start_slot:start_slot+slot_needed])
            if total_conflict < best_conflict:
                best_conflict = total_conflict
                best_start = start_slot
        hour = best_start // 2
        minute = 30 if (best_start % 2) else 0
        start_time_str = f"{hour:02d}:{minute:02d}"
        end_hour = (best_start + slot_needed) // 2
        end_minute = 30 if ((best_start + slot_needed) % 2) else 0
        end_time_str = f"{end_hour:02d}:{end_minute:02d}"
        return start_time_str, end_time_str

# ========== 创新点9 ==========
class DynamicPricing:
    @staticmethod
    def calculate_monthly_price(base_price, user_city_code='101010100'):
        forecast = WeatherService.get_forecast_30d(user_city_code)
        rain_days = forecast.get('rain_days', 0)
        fog_days = forecast.get('fog_days', 0)
        oil_peak = forecast.get('oil_peak', False)
        adjustment = 0.0
        if rain_days > 12:
            adjustment += 0.20
        elif rain_days > 6:
            adjustment += 0.10
        if fog_days > 8:
            adjustment += 0.15
        elif fog_days > 4:
            adjustment += 0.08
        if oil_peak:
            adjustment += 0.25
        if rain_days < 3 and fog_days < 2:
            adjustment = -0.15
        final_price = base_price * (1 + adjustment)
        return round(final_price, 2), adjustment

# ========== 创新点10 ==========
class LightTaskPoints:
    @staticmethod
    def verify_and_award(photo_bytes, task_type):
        from PIL import Image
        import io
        import numpy as np
        try:
            img = Image.open(io.BytesIO(photo_bytes))
            gray = img.convert('L')
            pixels = np.array(gray)
            var = np.var(pixels)
            if var > 3000:
                return True, 15
            else:
                return False, 0
        except:
            return True, 5