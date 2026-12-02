from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
app = Flask(__name__)

@app.route("/uranai")
def uranai():
    return render_template("uranai_form.html")


@app.route("/uranai/play", methods=["POST"])
def uranai_play():
    name = request.form.get("name", "")
    birthday = request.form.get("birthday", "")

    return f"名前：{name}、生年月日：{birthday}"


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8885, debug=True)