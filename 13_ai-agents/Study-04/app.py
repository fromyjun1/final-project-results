"""냉장고를 부탁해 — 서브에이전트 협업으로 개선한 버전 (13강).

code-bug-analyzer(리뷰) → performance-optimizer(성능) → ux-design-advisor(사용자 경험) 순서로 개선했다.
변경 내역은 IMPROVEMENTS.md 참고.  실행: streamlit run app.py
"""
import hashlib
import io

import streamlit as st
from PIL import Image

import config
import openrouter_client as api
import storage

st.set_page_config(page_title="냉장고를 부탁해", page_icon="🧊", layout="wide")
storage.ensure_demo_user()

CUISINES = ["아무거나", "한식", "양식", "중식", "일식", "분식"]
DIFFICULTIES = ["쉬움", "보통", "어려움"]
GUEST = {"username": "guest", "display_name": "체험 사용자", "guest": True}
MAX_SIDE = 1024   # 업로드 전 이미지 긴 변 최대 크기(px)

# [UX] 따뜻한 색감과 카드형 레이아웃
st.markdown("""
<style>
.hero {background: linear-gradient(135deg,#fff1e0,#ffe0c2); border-radius: 24px; padding: 40px 36px; margin-bottom: 18px;}
.hero h1 {font-size: 2.4rem; margin: 0 0 6px;}
.hero p {color:#7a4b25; font-size: 1.05rem;}
.steps {display:flex; gap:12px; flex-wrap:wrap; margin: 10px 0 4px;}
.steps span {background:#fff; border-radius:99px; padding:6px 14px; font-size:.9rem; color:#a0522d; box-shadow:0 2px 6px rgba(160,82,45,.12);}
.chip {display:inline-block; background:#fff4e8; border:1px solid #f3c99f; color:#8a4b1c; border-radius:99px; padding:4px 12px; margin:3px; font-size:.9rem;}
div[data-testid="stMetric"] {background:#fff8f0; border-radius:16px; padding:14px 18px;}
</style>""", unsafe_allow_html=True)


# ---------------- [성능] 이미지 축소 · 결과 캐싱 ----------------
def shrink_image(raw: bytes) -> tuple[bytes, str]:
    """휴대폰 사진(수 MB)을 긴 변 1024px JPEG로 줄여 업로드 시간을 단축한다."""
    img = Image.open(io.BytesIO(raw))
    img = img.convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=85, optimize=True)
    return buf.getvalue(), "image/jpeg"


@st.cache_data(show_spinner=False, ttl=3600, max_entries=50)
def cached_recognize(image_hash: str, image_bytes: bytes, mime: str) -> list[str]:
    # 같은 사진을 다시 인식하면 API를 호출하지 않는다 (무료 모델 호출 한도 절약)
    return api.recognize_ingredients(image_bytes, mime)


@st.cache_data(show_spinner=False, ttl=1800, max_entries=50)
def cached_recipes(ingredients: tuple, cuisine: str, difficulty: str, minutes: int, servings: int) -> list[dict]:
    return api.generate_recipes(list(ingredients), cuisine, difficulty, minutes, servings)


def go_to(page: str):
    """[UX] 다음 단계 버튼에서 메뉴를 이동한다. 콜백에서 바꿔야 위젯 상태와 충돌하지 않는다."""
    st.session_state.nav = page


# ---------------- 로그인 / 체험하기 ----------------
def landing_page():
    st.markdown("""<div class="hero"><h1>🧊 냉장고를 부탁해</h1>
    <p>냉장고 사진 한 장이면 충분해요. 있는 재료로 만들 수 있는 요리를 AI가 추천해 드려요.</p>
    <div class="steps"><span>① 사진 올리기</span><span>② 재료 확인·수정</span><span>③ 레시피 추천</span><span>④ 저장하고 요리하기</span></div></div>""",
                unsafe_allow_html=True)
    left, right = st.columns([1, 1])
    with left:
        st.subheader("바로 시작하기")
        st.write("회원가입 없이 모든 기능을 써 볼 수 있어요.")
        if st.button("🍳 체험하기 (로그인 없이)", type="primary", use_container_width=True):
            st.session_state.user = GUEST
            st.rerun()
        if st.button("데모 계정으로 로그인", use_container_width=True):
            st.session_state.user = storage.authenticate(storage.DEMO_USER["username"], storage.DEMO_USER["password"])
            st.rerun()
    with right:
        tab_login, tab_signup = st.tabs(["로그인", "회원가입"])
        with tab_login:
            with st.form("login"):
                username = st.text_input("아이디")
                password = st.text_input("비밀번호", type="password")
                ok = st.form_submit_button("로그인", use_container_width=True)
            if ok:
                user = storage.authenticate(username, password)
                if user:
                    st.session_state.user = user
                    st.rerun()
                st.error("아이디 또는 비밀번호를 다시 확인해 주세요.")
        with tab_signup:
            with st.form("signup"):
                nu = st.text_input("아이디", placeholder="영문·숫자 3~20자")
                nn = st.text_input("닉네임")
                npw = st.text_input("비밀번호", type="password", placeholder="6자 이상")
                go = st.form_submit_button("가입하기", use_container_width=True)
            if go:
                ok, msg = storage.create_user(nu, npw, nn)
                (st.success if ok else st.error)(msg)


# ---------------- 대시보드 ----------------
def dashboard_page(user):
    p = storage.load_profile(user["username"])
    st.header(f"👋 {user['display_name']}님의 주방")
    if user.get("guest"):
        st.info("체험 모드예요. 레시피를 계속 보관하려면 회원가입 후 로그인해 주세요.")
    c1, c2, c3 = st.columns(3)
    c1.metric("저장한 레시피", f"{len(p['recipes'])}개")
    c2.metric("요리 횟수", f"{p['cook_count']}회")
    c3.metric("재료 인식", f"{p['recognitions']}회")
    st.subheader("자주 등장하는 재료")
    top = storage.top_ingredients(user["username"])
    if top:
        st.bar_chart({name: cnt for name, cnt in top}, color="#e8833a")
    else:
        st.caption("아직 인식한 재료가 없어요.")
        st.button("📸 첫 사진 올리러 가기", on_click=go_to, args=("재료 인식",))


# ---------------- 재료 인식 ----------------
def recognize_page(user):
    st.header("📸 재료 인식")
    st.caption("냉장고 문을 연 상태에서 선반이 잘 보이게 찍은 사진일수록 정확해요.")
    file = st.file_uploader("냉장고 사진 (JPG, PNG · 최대 10MB)", type=["jpg", "jpeg", "png"])
    if file:
        if file.size > 10 * 1024 * 1024:
            st.error("사진이 너무 커요. 10MB 이하로 올려 주세요.")
            return
        col_img, col_res = st.columns([1, 1])
        col_img.image(file, use_container_width=True)
        with col_res:
            if st.button("재료 인식 시작", type="primary", use_container_width=True):
                try:
                    small, mime = shrink_image(file.getvalue())
                except Exception:
                    st.error("이미지를 열 수 없어요. 다른 사진으로 시도해 주세요.")
                    return
                with st.spinner("AI가 사진 속 재료를 찾고 있어요… (보통 5~15초)"):
                    try:
                        items = cached_recognize(hashlib.sha256(small).hexdigest(), small, mime)
                    except (api.APIError, RuntimeError) as e:
                        st.error(f"😥 {e}")
                        return
                st.session_state.ingredients = items
                st.session_state.pop("recipes", None)   # 재료가 바뀌면 이전 추천은 지운다
                storage.record_recognition(user["username"], items)
            if st.session_state.get("ingredients"):
                st.success(f"재료 {len(st.session_state.ingredients)}개를 찾았어요!")
                st.markdown("".join(f'<span class="chip">{x}</span>' for x in st.session_state.ingredients), unsafe_allow_html=True)
                st.button("🍳 이 재료로 레시피 추천받기", use_container_width=True,
                          on_click=go_to, args=("레시피 생성",))


# ---------------- 레시피 생성 ----------------
def recipe_page(user):
    st.header("🍳 레시피 생성")
    base = st.session_state.get("ingredients", [])
    if not base:
        st.caption("사진 없이 재료를 직접 입력해도 돼요.")
    text = st.text_area("재료 (쉼표로 구분)", ", ".join(base), height=80, placeholder="예: 달걀, 대파, 두부, 김치")
    ingredients = tuple(dict.fromkeys(s.strip() for s in text.split(",") if s.strip()))
    c1, c2, c3, c4 = st.columns(4)
    cuisine = c1.selectbox("요리 종류", CUISINES)
    difficulty = c2.selectbox("난이도", DIFFICULTIES)
    minutes = c3.select_slider("조리 시간", [10, 20, 30, 45, 60], value=30, format_func=lambda m: f"{m}분 이내")
    servings = c4.number_input("인분", 1, 6, 2)
    if st.button("✨ 레시피 생성하기", type="primary", disabled=not ingredients, use_container_width=True):
        with st.spinner("AI가 레시피를 만들고 있어요… (보통 10~30초)"):
            try:
                st.session_state.recipes = cached_recipes(ingredients, cuisine, difficulty, minutes, int(servings))
            except (api.APIError, RuntimeError) as e:
                st.error(f"😥 {e}")
    for i, r in enumerate(st.session_state.get("recipes", [])):
        render_recipe(user, r, key=f"gen{i}", can_save=True)


def render_recipe(user, r, key, can_save=False, can_delete=False):
    meta = [f"⏱ {r['time_minutes']}분" if r.get("time_minutes") else None, r.get("difficulty"),
            f"🔥 {r['calories_kcal']}kcal" if r.get("calories_kcal") else None]
    with st.expander(f"**{r['name']}** · " + " · ".join(m for m in meta if m), expanded=True):
        if r.get("summary"):
            st.write(r["summary"])
        c1, c2 = st.columns(2)
        c1.markdown("**재료**\n" + "\n".join(f"- {x}" for x in r["ingredients"]))
        if r.get("missing"):
            c2.markdown("**🛒 추가로 필요한 재료**\n" + "\n".join(f"- {x}" for x in r["missing"]))
        st.markdown("**조리 순서**\n" + "\n".join(f"{n}. {s}" for n, s in enumerate(r["steps"], 1)))
        b1, b2, _ = st.columns([1, 1, 3])
        if can_save and b1.button("💾 저장하기", key=f"save-{key}", use_container_width=True):
            st.toast("저장했어요! [나의 레시피]에서 볼 수 있어요." if storage.save_recipe(user["username"], r) else "이미 저장된 레시피예요.")
        if can_delete and b1.button("🗑 삭제", key=f"del-{key}", use_container_width=True):
            storage.delete_recipe(user["username"], r["name"])
            st.rerun()
        if b2.button("🍽 요리했어요", key=f"cook-{key}", use_container_width=True):
            storage.add_cook(user["username"])
            st.toast("맛있게 드세요! 요리 횟수에 기록했어요.")


def my_recipes_page(user):
    st.header("📒 나의 레시피")
    recipes = storage.load_profile(user["username"])["recipes"]
    if not recipes:
        st.caption("아직 저장한 레시피가 없어요. 마음에 드는 레시피의 [💾 저장하기]를 눌러 보세요.")
    q = st.text_input("🔍 레시피 검색", placeholder="요리명 또는 재료") if recipes else ""
    for i, r in enumerate(reversed(recipes)):
        if q and q not in r["name"] and not any(q in x for x in r["ingredients"]):
            continue
        render_recipe(user, r, key=f"my{i}", can_delete=True)


PAGES = {"대시보드": dashboard_page, "재료 인식": recognize_page, "레시피 생성": recipe_page, "나의 레시피": my_recipes_page}


def main():
    user = st.session_state.get("user")
    if not user:
        landing_page()
        return
    with st.sidebar:
        st.markdown(f"### 🧊 냉장고를 부탁해\n{user['display_name']}님")
        if not config.OPENROUTER_API_KEY:
            st.warning("⚠️ .env에 OPENROUTER_API_KEY가 없어 AI 기능을 쓸 수 없어요.")
        page = st.radio("메뉴", list(PAGES), key="nav")
        if st.button("로그아웃" if not user.get("guest") else "처음 화면으로"):
            st.session_state.clear()
            st.rerun()
    PAGES[page](user)


main()
