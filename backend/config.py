import os


class Config:
    """配置类：所有敏感信息均从环境变量注入，仓库中不保存任何真实密钥。"""

    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-in-production'

    # ==================== 数据库 ====================
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'mysql+pymysql://{user}:{pwd}@{host}:{port}/{db}'.format(
            user=os.environ.get('MYSQL_USER', 'root'),
            pwd=os.environ.get('MYSQL_PASSWORD', ''),
            host=os.environ.get('MYSQL_HOST', 'localhost'),
            port=os.environ.get('MYSQL_PORT', '3306'),
            db=os.environ.get('MYSQL_DB', 'ai_housekeeping'),
        ),
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ==================== 微信小程序配置 ====================
    WX_APPID = os.environ.get('WX_APPID', '')
    WX_SECRET = os.environ.get('WX_SECRET', '')

    # ==================== 第三方 API 密钥（不配置则自动降级为模拟模式） ====================
    HE_FENG_WEATHER_KEY = os.environ.get('HE_FENG_WEATHER_KEY', '')
    BAIDU_API_KEY = os.environ.get('BAIDU_API_KEY', '')
    BAIDU_SECRET_KEY = os.environ.get('BAIDU_SECRET_KEY', '')
