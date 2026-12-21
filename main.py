# main.py
# '두근두근 급식실' 앱: 급식 메뉴마다 하트를 눌러 좋아요를 표현하는 앱입니다.

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")

# 3. 오늘의 메뉴 목록 (리스트에 문자열로 저장)
menus = [
    "추가밥",
    "영양닭죽",
    "돈육메추리알조림",
    "오징어초무침",
    "동치미",
    "군고구마",
    "흰우유",
]

# 4. 하트 수 저장하기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억하는 저장 공간입니다.
# 처음 실행할 때만 메뉴별 하트 수를 0으로 만들어 줍니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 5. 버튼을 눌렀을 때 실행할 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올립니다.
    st.session_state["hearts"][menu_name] += 1


# 6. 메뉴를 한 줄씩 보여 주고, 옆에 하트 버튼 만들기
for menu in menus:
    # 화면을 두 칸(왼쪽: 메뉴 이름, 오른쪽: 버튼)으로 나눕니다.
    col1, col2 = st.columns([3, 2])

    with col1:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.write(f"### {menu}")

    with col2:
        # 버튼 글자에 현재 하트 수를 함께 표시합니다.
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 key가 필요합니다.
            on_click=add_heart,       # 누르면 add_heart 함수를 실행합니다.
            args=(menu,),             # 함수에 전달할 값(메뉴 이름)
        )
