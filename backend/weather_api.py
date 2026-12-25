import requests
from datetime import datetime, timedelta
from config import Config

class WeatherService:
    @staticmethod
    def get_recent_30d_weather(city_code='101010100'):
        """获取最近30天的平均湿度、雾霾天数、降雨天数（模拟+实际调用）"""
        # 模拟数据（可替换为真实和风历史API）
        # 实际使用时请取消注释并填入正确API调用
        return {
            'avg_humidity': 68,
            'avg_pm25': 85,
            'rain_days': 12,
            'fog_days': 6,
        }
    
    @staticmethod
    def get_forecast_30d(city_code='101010100'):
        """获取未来30天天气预报（用于动态定价）"""
        # 模拟数据
        return {
            'rain_days': 10,
            'fog_days': 5,
            'oil_peak': True
        }