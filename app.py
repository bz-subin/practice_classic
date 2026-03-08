from flask import Flask
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy #DB 도구 추가
import os

app = Flask(__name__)

#DB 설계도
#-------------------------ai (한 번 돌려서 구조파악 후 학습)
# DB 파일 설정 (현재 폴더에 instagram.db 생성)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instagram.db')
db = SQLAlchemy(app)

# [장부 1] 유저 양식
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    userid = db.Column(db.String(20), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

# [장부 2] 게시물 양식
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    # 외래키(Foreign Key): User 테이블의 id와 연결하는 수작!
    author_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# 실제로 DB 파일을 만드는 명령어
with app.app_context():
    db.create_all()
#-------------------------ai

# 임시 DB 역할을 할 리스트 (서버 끄기 전까지 유지)
temp_db = []

@app.route('/')
def index(): # R 전체 목록 조회
    return render_template('index.html', tasks=temp_db) #* 던지는 부분

@app.route('/input_go', methods=['POST'])
def add(): #* C
    content = request.form.get("input-user") #유저 입력
    if content: #ID 생성 (마지막 ID + 1)
        new_id = temp_db[-1]['id'] + 1 if temp_db else 1
        temp_db.append({"id": new_id, "content": content})
    return redirect(url_for('index'))


@app.route('/edit/<int:task_id>', methods=['POST'])
def edit(task_id): #* U
    new_content = request.form.get("RRR")
    for task in temp_db:
        if task['id'] == task_id:
            task['content'] = new_content
            break
    return redirect(url_for('index'))


@app.route('/delete/<int:task_id>', methods=['POST'])
def delete(task_id):
    #* D
    global temp_db
    temp_db = [t for t in temp_db if t['id'] != task_id]
    return redirect(url_for('index'))


if __name__ == "__main__":  
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=True)