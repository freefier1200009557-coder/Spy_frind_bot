from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"status": "online", "message": "FF Control Server"})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    uid = data.get('uid', '').strip()
    password = data.get('password', '').strip()

    if not uid or not password:
        return jsonify({"success": False, "error": "أدخل UID وكلمة المرور"}), 400

    # هنا هنربط Login Layer المحدث لاحقاً
    return jsonify({
        "success": False,
        "error": "السيرفر قيد التجهيز - Login Layer غير متصل"
    }), 503

@app.route('/command', methods=['POST'])
def command():
    data = request.json
    cmd = data.get('cmd', '').strip()

    if not cmd:
        return jsonify({"success": False, "error": "أمر فارغ"}), 400

    return jsonify({
        "success": False,
        "error": "السيرفر قيد التجهيز - Login Layer غير متصل"
    }), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
