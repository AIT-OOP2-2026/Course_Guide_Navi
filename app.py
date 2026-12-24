from flask import Flask, render_template
from routes import blueprints

app = Flask(__name__)

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/course_edit')
def course_edit():
    return render_template('course_edit.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
