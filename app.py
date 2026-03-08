from flask import Flask
from flask import Flask, render_template, request, redirect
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

@app.route("/", methods=['GET']) #실행 시 함수 작동
def home():
    return render_template('index.html') #오
#-------------------------ai

if __name__ == "__main__":  
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=True)







#파이썬의 모든 파일은 실행 시 __name__이라는 숨겨진 이름표를 갖는다.

# 터미널에서 app.py를 직접 입력해서 열면 __name__이 __main__으로 바뀐다.
# 다른 파일을 실행해서 이 파일의 기능만 빌려쓰면 __name__은 파일명인 app으로 바뀐다.