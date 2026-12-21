# main.py
# '두근두근 급식실' 앱 + GitHub Pages용 index.html 생성기를 하나로 합친 파일입니다.
#
# [사용 방법]
# 1) 내 컴퓨터에서 `python main.py`를 한 번 실행하면 index.html이 만들어집니다.
# 2) 만들어진 index.html과 main.py를 GitHub 저장소 맨 바깥(루트)에 올립니다.
# 3) Settings → Pages에서 main 브랜치 / (root)를 선택합니다.
# 4) stlite(브라우저)에서 실행될 때는 아래 급식실 앱 화면이 보입니다.

import sys

# ------------------------------------------------------------
# 1. index.html 내용 (GitHub Pages가 가장 먼저 여는 파일)
# ------------------------------------------------------------
INDEX_HTML = """<!doctype html>
<html lang="ko">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>두근두근 급식실</title>
    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/@stlite/browser@0.76.0/build/stlite.css"
    />
  </head>
  <body>
    <!-- src에 적은 main.py를 불러와서 실행합니다. -->
    <streamlit-app src="main.py"></streamlit-app>
    <script
      type="module"
      src="https://cdn.jsdelivr.net/npm/@stlite/browser@0.76.0/build/stlite.js"
    ></script>
  </body>
</html>
"""


# ------------------------------------------------------------
# 2. 급식실 앱 (Streamlit 화면)
# ------------------------------------------------------------
def run_app():
    import streamlit as st

    # 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
    st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

    # 앱 제목
    st.title("두근두근 급식실")
    st.subheader("12월 21일(월) 점심 메뉴")

    # 오늘의 메뉴 목록 (메뉴 이름: 그림 주소)
    menus = {
        "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
        "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
        "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
        "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
        "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
        "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
        "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
    }

    # 하트 수 저장하기 (처음 실행할 때만 0으로 만듭니다)
    if "hearts" not in st.session_state:
        st.session_state["hearts"] = {menu: 0 for menu in menus}

    # 버튼을 눌렀을 때 실행할 함수: 해당 메뉴의 하트 수를 1 올립니다.
    def add_heart(menu_name):
        st.session_state["hearts"][menu_name] += 1

    # 메뉴를 한 줄씩 보여 주기: [그림] [메뉴 이름] [하트 버튼]
    for menu, image_url in menus.items():
        col_img, col_name, col_btn = st.columns([2, 3, 2], vertical_alignment="center")

        with col_img:
            st.image(image_url, use_container_width=True)

        with col_name:
            st.write(f"### {menu}")

        with col_btn:
            count = st.session_state["hearts"][menu]
            st.button(
                f"❤️ {count}",
                key=f"heart_{menu}",
                on_click=add_heart,
                args=(menu,),
            )


# ------------------------------------------------------------
# 3. 실행 구분
# ------------------------------------------------------------
# 내 컴퓨터에서 `python main.py`로 실행하면 index.html을 만들어 줍니다.
# stlite나 `streamlit run main.py`로 실행하면 앱 화면을 보여 줍니다.
def is_plain_python():
    # 일반 파이썬 실행인지, Streamlit 안에서 실행 중인지 구분합니다.
    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx
        return get_script_run_ctx() is None
    except Exception:
        return True


if is_plain_python() and sys.platform != "emscripten":
    # 일반 파이썬: index.html 파일 만들기
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(INDEX_HTML)
    print("index.html 파일을 만들었어요! main.py와 함께 GitHub에 올려 주세요.")
else:
    # Streamlit(stlite) 안: 앱 실행
    run_app()
