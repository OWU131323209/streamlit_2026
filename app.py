import streamlit as st

st.title("自分専用・お出かけパッキングリスト")

# --- 1. 入力・条件の取得 ---
# ※ ここに天気APIから取得した降水確率（rain_prob）が入る想定です
rain_prob = st.slider("今日の降水確率は？（仮の入力）", 0, 100, 50)

# --- 2. 持ち物リストの生成 ---
items = ["スマホ", "お財布", "家の鍵"] # いつでも絶対に持っていく基本セット

# 【マイルール】靴擦れ対策はデフォルトで追加！
items.append("絆創膏（靴擦れ対策！）")

# 天候による気遣い
if rain_prob > 30:
    items.extend(["折りたたみ傘", "タオル", "濡れたものを入れるビニール袋"])


# --- 3. 画面への表示 ---
st.write("### 今日の持ち物リスト")
for item in items:
    st.checkbox(item)