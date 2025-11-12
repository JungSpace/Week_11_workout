from flask import Flask, render_template, jsonify
import json # JSON 파일을 다루기 위해 import

app = Flask(__name__)

# 시작할 때 data.json 파일을 미리 읽어옵니다.
# 'utf-8' 인코딩을 꼭 지정해 주세요. (한글 깨짐 방지)
with open('data.json', 'r', encoding='utf-8') as f:
    project_data = json.load(f)

# --- 웹 페이지 라우트 ---

@app.route('/')
@app.route('/main')
def main_page():
    return render_template('main.html', title=project_data["main"]["project_title"])

@app.route('/subject')
def subject_page():
    return render_template('subject.html', data=project_data["subject"])

# (추가) 실용적 근거 페이지
@app.route('/rationale')
def rationale_page():
    return render_template('rationale.html', data=project_data["rationale"])

# (추가) 핵심기능 페이지
@app.route('/features')
def features_page():
    return render_template('features.html', data=project_data["features"])

# (추가) 구현환경 페이지
@app.route('/environment')
def environment_page():
    return render_template('environment.html', data=project_data["environment"])

# (추가) 팀 구성 페이지
@app.route('/team')
def team_page():
    return render_template('team.html', data=project_data["team"])


# --- API 라우트 ---

@app.route('/api/subject')
def api_subject():
    return jsonify(project_data["subject"])

@app.route('/api/rationale')
def api_rationale():
    return jsonify(project_data["rationale"])

@app.route('/api/features')
def api_features():
    return jsonify(project_data["features"])

@app.route('/api/environment')
def api_environment():
    return jsonify(project_data["environment"])

@app.route('/api/team')
def api_team():
    return jsonify(project_data["team"])


# Flask 서버 실행
if __name__ == '__main__':
    # port=5000으로 실행 (과제 예시와 동일)
    app.run(host="0.0.0.0", port=5000)