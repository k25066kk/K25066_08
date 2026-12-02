from flask import Flask, request, render_template
from datetime import datetime
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
@app.route("/uranai")
def uranai():
    return render_template("uranai_form.html")


def calculate_uranai(birthday, name):
    # 入力不備のチェック
    if not birthday or not name:
        return 1, "入力不備で占えませんでした"

    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    try:
        # 生年月日をdatetime型に変換
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
        # 現在日付をyyyyMMdd形式の整数に変換
        today_int = int(datetime.now().strftime("%Y%m%d"))
        # 生年月日をyyyyMMdd形式の整数に変換
        birth_int = int(birth_date.strftime("%Y%m%d"))
        # 現在日付と生年月日の差の絶対値
        diff = abs(today_int - birth_int)
        # 名前の文字コードの合計を計算
        name_value = sum(ord(char) for char in name)

        # 日付の差、名前の文字数、名前の文字コードを使用
        result = diff * len(name) + name_value
        # 占い結果を格納したリスト
        results_table = [5, 1, 3, 2, 4]
        # 5で割った余りをインデックスとして使用
        index = result % 5
        # 占い結果
        uranai_rank = results_table[index]
        # 結果に応じたメッセージ
        messages = {
            1: "今日は少し慎重に行動しましょう。焦らず進めることが大切です。",
            2: "穏やかな一日になりそうです。周囲との協力を大切にしましょう。",
            3: "まずまずの運勢です。新しいことに挑戦してみましょう！",
            4: "良い運勢です！積極的に行動すると幸運が訪れそうです。",
            5: "最高の運勢です！今日は自信を持って行動しましょう！"
        }

        return uranai_rank, messages[uranai_rank]
    except ValueError:
        # 日付形式が不正な場合
        return 1, "入力不備で占えませんでした"

@app.route("/uranai/play", methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "").strip()

    rank, message = calculate_uranai(birthday, name)

    return render_template(
        "uranai_play.html",
        name=name,
        rank=rank,
        message=message
    )

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8885, debug=True)