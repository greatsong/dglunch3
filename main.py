# main.py
# '두근두근 급식실' 앱: 메뉴 그림을 보고 하트를 눌러 좋아요를 표현합니다.

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")

# 3. 메뉴 목록 (메뉴 이름: 그림 주소)
menus = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
}

# 4. 하트 수 저장 (처음 실행할 때만 0으로 만듭니다)
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 5. 버튼을 누르면 실행되는 함수: 하트 수를 1 올립니다.
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


# 6. 메뉴를 한 줄씩 보여 주기: [그림] [메뉴 이름] [하트 버튼]
for menu, image_url in menus.items():
    # 세 칸으로 나눕니다. (구버전에서도 동작하도록 vertical_alignment는 쓰지 않았어요.)
    col_img, col_name, col_btn = st.columns([2, 3, 2])

    with col_img:
        # 그림을 칸 너비에 맞춰 보여 줍니다.
        st.image(image_url, use_column_width=True)

    with col_name:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.write(f"### {menu}")

    with col_btn:
        # 버튼 글자에 현재 하트 수를 함께 표시합니다.
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )
