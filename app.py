import streamlit as st

# アプリのタイトルを表示
st.title("サンプルアプリ②: 少し複雑なWebアプリ")

# 動作モード1の説明を表示
st.write("##### 動作モード1: 文字数カウント")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで文字数をカウントできます。")

# 動作モード2の説明を表示
st.write("##### 動作モード2: BMI値の計算")
st.write("身長と体重を入力することで、肥満度を表す体系指数のBMI値を算出できます。")

# ユーザーが2つのモードから1つを選択できるラジオボタンを表示
selected_item = st.radio(
    "動作モードを選択してください。",
    ["文字数カウント", "BMI値の計算"]
)

# 視覚的な区切り線を表示
st.divider()

# 選択されたモードに応じて異なるインプットフォームを表示
if selected_item == "文字数カウント":
    # 「文字数カウント」モード: テキスト入力フォームを表示
    input_message = st.text_input(label="文字数のカウント対象となるテキストを入力してください。")
    text_count = len(input_message)

else:
    # 「BMI値の計算」モード: 身長と体重の入力フォームを表示
    height = st.text_input(label="身長を入力してください（単位: cm）")
    weight = st.text_input(label="体重を入力してください（単位: kg）")

# ユーザーが「実行」ボタンを押したときに処理を実行
if st.button("実行"):
    # 視覚的な区切り線を表示
    st.divider()

    # 「文字数カウント」モードの処理
    if selected_item == "文字数カウント":
        # テキストが入力されているかチェック
        if input_message:
            # 文字数を表示
            st.write(f"文字数: **{text_count}**")

        else:
            # 入力がない場合はエラーメッセージを表示
            st.error("カウント対象となるテキストを入力してから「実行」ボタンを押してください。")

    # 「BMI値の計算」モードの処理
    else:
        # 身長と体重の両方が入力されているかチェック
        if height and weight:
            try:
                # BMI値を計算（体重 / (身長m)^2）
                bmi = round(int(weight) / (int(height) / 100) ** 2, 1)
                # 計算結果を表示
                st.write(f"BMI値: **{bmi}**")

            except ValueError:
                # 入力値が数値でない場合はエラーメッセージを表示
                st.error("身長と体重には数値を入力してください。")

        else:
            # 身長または体重が入力されていない場合はエラーメッセージを表示
            st.error("身長と体重の両方を入力してから「実行」ボタンを押してください。")