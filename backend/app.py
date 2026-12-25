from flask import Flask, request, jsonify
from flask_cors import CORS
from config import Config
from models import db, User, HouseInfo, Order, Cleaner, FamilySchedule
from ai_services import *
import json
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)
db.init_app(app)

@app.route('/api/login', methods=['POST'])
def wx_login():
    data = request.json
    code = data.get('code')
    openid = 'mock_openid_' + str(hash(code))
    user = User.query.filter_by(openid=openid).first()
    if not user:
        user = User(openid=openid)
        db.session.add(user)
        db.session.commit()
    return jsonify({'user_id': user.id, 'openid': openid})

@app.route('/api/ai/space_load', methods=['POST'])
def space_load():
    data = request.json
    user_id = data['user_id']
    house = HouseInfo.query.filter_by(user_id=user_id).first()
    if not house:
        return jsonify({'error': '请先填写房屋信息'}), 400
    rate = AISpaceLoad.calc_dirty_gen_rate(
        house.area, house.furniture_density, house.ventilation,
        house.sunlight, house.oil_smoke_speed
    )
    freq = AISpaceLoad.recommend_frequency(rate, house.area)
    return jsonify({'dirty_rate': rate, 'recommended_freq': freq, 'next_push': '3天后'})

@app.route('/api/ai/room_recognition', methods=['POST'])
def room_recognition():
    if 'image' not in request.files:
        return jsonify({'error': '缺少图片'}), 400
    file = request.files['image']
    room_type = AIRoomRecognition.classify_room(file.read())
    instructions = AIRoomRecognition.get_special_cleaning_instructions(room_type)
    return jsonify({'room_type': room_type, 'instructions': instructions})

@app.route('/api/ar/mark', methods=['POST'])
def ar_mark():
    data = request.json
    markers = data.get('markers', [])
    return jsonify({'status': 'saved', 'marker_count': len(markers)})

@app.route('/api/cleaner/emotion_check', methods=['POST'])
def emotion_check():
    if 'face_image' not in request.files:
        return jsonify({'error': '缺少人脸图片'}), 400
    cleaner_id = request.form.get('cleaner_id')
    face_bytes = request.files['face_image'].read()
    emotion = RealEmotionAnalyzer.analyze_emotion(face_bytes)
    cleaner = Cleaner.query.get(cleaner_id)
    if cleaner:
        cleaner.emotion_status = emotion
        cleaner.emotion_check_time = datetime.now()
        db.session.commit()
    if emotion in ['tired', 'irritated']:
        return jsonify({'pass': False, 'reason': f'保洁员当前情绪状态为{emotion}，已自动取消派单'})
    return jsonify({'pass': True, 'emotion': emotion})

@app.route('/api/cleaner/neighborhood_credit', methods=['GET'])
def neighborhood_credit():
    cleaner_id = request.args.get('cleaner_id')
    building_unit = request.args.get('building_unit')
    score = NeighborhoodCredit.calculate_neighborhood_score(cleaner_id, building_unit, db.session)
    return jsonify({'neighborhood_score': score, 'limit': score < 60})

@app.route('/api/order/burden_evaluate', methods=['POST'])
def burden_evaluate():
    data = request.json
    user_id = data['user_id']
    house = HouseInfo.query.filter_by(user_id=user_id).first()
    if not house:
        return jsonify({'error': '房屋信息不全'}), 400
    user = User.query.get(user_id)
    family = json.loads(user.family_members or '[]')
    is_elderly = any(m.get('is_elderly', False) for m in family)
    result = PhysicalBurdenEvaluator.evaluate_burden(
        house.area, 2, False, house.furniture_density, is_elderly
    )
    return jsonify(result)

@app.route('/api/house/wear_predict', methods=['POST'])
def wear_predict():
    if 'current_image' not in request.files:
        return jsonify({'error': '缺少当前照片'}), 400
    current_img = request.files['current_image'].read()
    location = request.form.get('location', '窗台胶条')
    previous_photos = []
    risk, suggestion = HouseWearPredictor.predict_risk(previous_photos, current_img, location)
    return jsonify({'risk': risk, 'suggestion': suggestion, 'maintenance_link': '/api/maintenance/order'})

@app.route('/api/schedule/best_time', methods=['POST'])
def best_clean_time():
    data = request.json
    user_id = data['user_id']
    records = FamilySchedule.query.filter_by(user_id=user_id).all()
    schedules = []
    for rec in records:
        schedules.append({
            'leave_home': rec.leave_home,
            'return_home': rec.return_home,
            'nap_start': rec.nap_start,
            'nap_end': rec.nap_end,
        })
    start, end = ScheduleOptimizer.find_best_time(schedules, data.get('duration_minutes', 120))
    return jsonify({'recommended_start': start, 'recommended_end': end})

@app.route('/api/pricing/monthly_dynamic', methods=['GET'])
def dynamic_monthly_price():
    user_id = request.args.get('user_id')
    base_price = 399
    final_price, adj = DynamicPricing.calculate_monthly_price(base_price)
    return jsonify({
        'base': base_price,
        'adjustment': f"{adj*100:.0f}%",
        'final_price': final_price,
        'reason': '基于未来30天天气预测'
    })

@app.route('/api/points/upload_light_task', methods=['POST'])
def upload_light_task():
    if 'photo' not in request.files:
        return jsonify({'error': '请上传照片'}), 400
    file = request.files['photo']
    task_type = request.form.get('task_type', 'cleaning')
    verified, points = LightTaskPoints.verify_and_award(file.read(), task_type)
    if verified:
        return jsonify({'verified': True, 'points_awarded': points})
    return jsonify({'verified': False, 'message': '未识别到有效清洁行为'})

@app.route('/api/order/create', methods=['POST'])
def create_order():
    data = request.json
    user_id = data['user_id']
    order = Order(user_id=user_id, status='pending', price=199.00)
    db.session.add(order)
    db.session.commit()
    return jsonify({'order_id': order.id, 'message': '订单创建成功，AI已优化所有环节'})
@app.route('/api/user', methods=['GET'])
def get_user():
    user_id = request.args.get('user_id') or get_user_id_from_token()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'id': 0, 'nickname': '游客', 'phone': ''})
    return jsonify({'id': user.id, 'nickname': user.nickname, 'phone': user.phone})

@app.route('/api/user/points', methods=['GET'])
def get_user_points():
    user_id = request.args.get('user_id') or get_user_id_from_token()
    # 假设 light_tasks 表聚合积分
    total = db.session.query(db.func.sum(LightTask.points)).filter_by(user_id=user_id, ai_verified=True).scalar() or 0
    return jsonify({'points': total})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)