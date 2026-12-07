"""냉장고를 부탁해 — 냉장고 사진으로 재료를 인식하고 레시피를 추천하는 Streamlit 앱 (12강 1~3단계 완성본).

실행: streamlit run app.py
"""
import streamlit as st

import openrouter_client as api
import storage

st.set_page_config(page_title="냉장고를 부탁해", page_icon="🧊", layout="wide")
storage.ensure_demo_user()

CUISINES = ["아무거나", "한식", "양식", "중식", "일식", "분식"]
DIFFICULTIES = ["쉬움", "보통", "어려움"]


# ---------------- 3단계: 로그인 ----------------
def login_page():
    st.title("🧊 냉장고를 부탁해")
    st.caption("냉장고 사진 한 장으로 오늘의 요리를 추천받으세요.")
    tab_login, tab_signup = st.tabs(["로그인", "회원가입"])
    with tab_login:
        with st.form("login"):
            username = st.text_input("아이디")
            password = st.text_input("비밀번호", type="password")
            ok = st.form_submit_button("로그인", type="primary")
        if ok:
            user = storage.authenticate(username, password)
            if user:
                st.session_state.user = user
                st.rerun()
            st.error("아이디 또는 비밀번호가 올바르지 않아요.")
        st.info(f"테스트 계정 — 아이디 `{storage.DEMO_USER['username']}` / 비밀번호 `{storage.DEMO_USER['password']}`")
        if st.button("데모 계정으로 시작하기"):
            st.session_state.user = storage.authenticate(storage.DEMO_USER["username"], storage.DEMO_USER["password"])
            st.rerun()
    with tab_signup:
        with st.form("signup"):
            nu = st.text_input("아이디 (영문·숫자 3~20자)")
            nn = st.text_input("닉네임")
            npw = st.text_input("비밀번호 (6자 이상)", type="password")
            go = st.form_submit_button("가입하기")
        if go:
            ok, msg = storage.create_user(nu, npw, nn)
            (st.success if ok else st.error)(msg)


# ---------------- 대시보드 ----------------
def dashboard_page(user):
    p = storage.load_profile(user["username"])
    st.header(f"👋 {user['display_name']}님의 주방")
    c1, c2, c3 = st.columns(3)
    c1.metric("저장한 레시피", f"{len(p['recipes'])}개")
    c2.metric("요리 횟수", f"{p['cook_count']}회")
    c3.metric("재료 인식", f"{p['recognitions']}회")
    st.subheader("자주 등장하는 재료")
    top = storage.top_ingredients(user["username"])
    if top:
        st.bar_chart({name: cnt for name, cnt in top})
    else:
        st.caption("아직 인식한 재료가 없어요. [재료 인식] 메뉴에서 냉장고 사진을 올려 보세요.")


# ---------------- 1단계: 재료 인식 ----------------
def recognize_page(user):
    st.header("📸 재료 인식")
    file = st.file_uploader("냉장고 사진을 올려 주세요", type=["jpg", "jpeg", "png"])
    if file:
        st.image(file, width=420)
        if st.button("재료 인식 시작", type="primary"):
            with st.spinner("AI가 사진 속 재료를 찾고 있어요…"):
                try:
                    items = api.recognize_ingredients(file.getvalue(), file.type or "image/jpeg")
                except (api.APIError, RuntimeError) as e:
                    st.error(str(e))
                    return
            st.session_state.ingredients = items
            storage.record_recognition(user["username"], items)
    if st.session_state.get("ingredients"):
        st.success(f"재료 {len(st.session_state.ingredients)}개를 찾았어요!")
        st.write(" · ".join(st.session_state.ingredients))
        st.caption("👉 사이드바의 [레시피 생성]에서 요리를 추천받으세요.")


# ---------------- 2단계: 레시피 생성 ----------------
def recipe_page(user):
    st.header("🍳 레시피 생성")
    base = st.session_state.get("ingredients", [])
    text = st.text_area("재료 (쉼표로 구분, 자유롭게 수정·추가하세요)", ", ".join(base), height=90)
    ingredients = [s.strip() for s in text.split(",") if s.strip()]
    c1, c2 = st.columns(2)
    cuisine = c1.selectbox("요리 종류", CUISINES)
    difficulty = c2.selectbox("난이도", DIFFICULTIES)
    if st.button("레시피 생성", type="primary", disabled=not ingredients):
        with st.spinner("AI가 레시피를 만들고 있어요…"):
            try:
                st.session_state.recipes = api.generate_recipes(ingredients, cuisine, difficulty, 30, 2)
            except (api.APIError, RuntimeError) as e:
                st.error(str(e))
    for i, r in enumerate(st.session_state.get("recipes", [])):
        render_recipe(user, r, key=f"gen{i}", can_save=True)


def render_recipe(user, r, key, can_save=False, can_delete=False):
    with st.expander(f"**{r['name']}** · ⏱ {r['time_minutes']}분 · {r['difficulty']}", expanded=True):
        if r.get("summary"):
            st.write(r["summary"])
        c1, c2 = st.columns(2)
        c1.markdown("**재료**\n" + "\n".join(f"- {x}" for x in r["ingredients"]))
        if r.get("missing"):
            c2.markdown("**추가로 필요한 재료**\n" + "\n".join(f"- {x}" for x in r["missing"]))
        st.markdown("**조리 순서**\n" + "\n".join(f"{n}. {s}" for n, s in enumerate(r["steps"], 1)))
        b1, b2 = st.columns([1, 5])
        if can_save and b1.button("저장", key=f"save-{key}"):
            st.toast("저장했어요!" if storage.save_recipe(user["username"], r) else "이미 저장된 레시피예요.")
        if can_delete and b1.button("삭제", key=f"del-{key}"):
            storage.delete_recipe(user["username"], r["name"])
            st.rerun()
        if b2.button("🍽 이 요리를 했어요", key=f"cook-{key}"):
            storage.add_cook(user["username"])
            st.toast("요리 횟수에 기록했어요!")


# ---------------- 3단계: 나의 레시피 ----------------
def my_recipes_page(user):
    st.header("📒 나의 레시피")
    recipes = storage.load_profile(user["username"])["recipes"]
    if not recipes:
        st.caption("저장한 레시피가 없어요.")
    for i, r in enumerate(reversed(recipes)):
        render_recipe(user, r, key=f"my{i}", can_delete=True)


def main():
    user = st.session_state.get("user")
    if not user:
        login_page()
        return
    with st.sidebar:
        st.markdown(f"### 🧊 냉장고를 부탁해\n{user['display_name']}님")
        page = st.radio("메뉴", ["대시보드", "재료 인식", "레시피 생성", "나의 레시피"])
        if st.button("로그아웃"):
            st.session_state.clear()
            st.rerun()
    {"대시보드": dashboard_page, "재료 인식": recognize_page,
     "레시피 생성": recipe_page, "나의 레시피": my_recipes_page}[page](user)


main()
