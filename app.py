from flask import Flask, render_template, request
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("APIkey")
print(api_key)
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    ket_qua = {
        'status': "Chờ nhập dữ liệu",
        'label': '___',
        'score': '0%',
        'text_cu': ''
    }
    
    if request.method == "POST":
        user_input = request.form.get('text_content', '')
        if user_input.strip() == "":
            ket_qua['status'] = "Vui lòng nhập dữ liệu"
        else:
            text_lower = user_input.lower()
            if "tốt" in text_lower or "tuyệt" in text_lower or "thích" in text_lower or "hay" in text_lower:
                emotion = "Tích cực"
                score = "85%"
            elif "tồi" in text_lower or "chán" in text_lower or "ghét" in text_lower or "tệ" in text_lower:
                emotion = "Tiêu cực"
                score = "80%"
            else:
                emotion = "Trung tính"
                score = "60%"
                
            ket_qua['status'] = "Phân tích thành công!"
            ket_qua['label'] = emotion
            ket_qua['score'] = score
            ket_qua['text_cu'] = user_input
            
    return render_template("index.html", ket_qua=ket_qua)

if __name__ == '__main__':
    app.run(debug=True)