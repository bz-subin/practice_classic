from flask import Flask
import os

app = Flask(__name__)

@app.route("/", methods=['GET']) #실행 시 함수 작동
def hello():
    return "Hello World!"

if __name__ == "__main__":  
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


#파이썬의 모든 파일은 실행 시 __name__이라는 숨겨진 이름표를 갖는다.

# 터미널에서 app.py를 직접 입력해서 열면 __name__이 __main__으로 바뀐다.
# 다른 파일을 실행해서 이 파일의 기능만 빌려쓰면 __name__은 파일명인 app으로 바뀐다.