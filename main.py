# main.py
# '두근두근 급식실' 앱: 급식 메뉴마다 그림을 보고 하트를 눌러 좋아요를 표현하는 앱입니다.

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")

# 3. 오늘의 메뉴 목록
# 딕셔너리는 '이름: 값' 형태로 짝지어 저장합니다.
# 여기서는 '메뉴 이름: 그림 주소'로 저장했습니다.
menus = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
}

# 4. 하트 수 저장하기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억하는 저장 공간입니다.
# 처음 실행할 때만 메뉴별 하트 수를 0으로 만들어 줍니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 5. 버튼을 눌렀을 때 실행할 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올립니다.
    st.session_state["hearts"][menu_name] += 1


# 6. 메뉴를 한 줄씩 보여 주기: [그림] [메뉴 이름] [하트 버튼]
# menus.items()는 (메뉴 이름, 그림 주소)를 하나씩 꺼내 줍니다.
for menu, image_url in menus.items():
    # 화면을 세 칸으로 나눕니다. (왼쪽: 그림, 가운데: 메뉴 이름, 오른쪽: 버튼)
    col_img, col_name, col_btn = st.columns([2, 3, 2], vertical_alignment="center")

    with col_img:
        # 메뉴 그림을 보여 줍니다. 칸 너비에 맞게 크기가 조절됩니다.
        st.image(image_url, use_container_width=True)

    with col_name:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.write(f"### {menu}")

    with col_btn:
        # 버튼 글자에 현재 하트 수를 함께 표시합니다.
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 key가 필요합니다.
            on_click=add_heart,       # 누르면 add_heart 함수를 실행합니다.
            args=(menu,),             # 함수에 전달할 값(메뉴 이름)
        )
