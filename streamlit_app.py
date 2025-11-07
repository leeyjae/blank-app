import random
import streamlit as st


def determine_winner(user: str, comp: str) -> str:
    """Return 'win', 'lose', or 'draw' from user's perspective."""
    if user == comp:
        return "draw"
    wins = {("가위", "보"), ("바위", "가위"), ("보", "바위")}
    return "win" if (user, comp) in wins else "lose"


st.set_page_config(page_title="가위바위보", page_icon="✊")
st.title("가위바위보 🪨✂️📄")

st.markdown("간단한 가위바위보 게임입니다 — 선택 후 '내기' 버튼을 눌러 컴퓨터와 겨뤄보세요.")

CHOICES = ["가위", "바위", "보"]
EMOJI = {"가위": "✂️", "바위": "🪨", "보": "📄"}

if "wins" not in st.session_state:
    st.session_state.wins = 0
if "losses" not in st.session_state:
    st.session_state.losses = 0
if "draws" not in st.session_state:
    st.session_state.draws = 0
if "rounds" not in st.session_state:
    st.session_state.rounds = 0


col1, col2 = st.columns([1, 1])

with col1:
    user_choice = st.radio("당신의 선택:", CHOICES, index=0, horizontal=False)
    play = st.button("내기")
    reset = st.button("초기화")

with col2:
    st.subheader("기록")
    st.write(f"라운드: {st.session_state.rounds}")
    st.write(f"승: {st.session_state.wins}")
    st.write(f"패: {st.session_state.losses}")
    st.write(f"무: {st.session_state.draws}")

if reset:
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.draws = 0
    st.session_state.rounds = 0
    st.experimental_rerun()

if play:
    comp_choice = random.choice(CHOICES)
    result = determine_winner(user_choice, comp_choice)
    st.session_state.rounds += 1
    if result == "win":
        st.session_state.wins += 1
        st.success(f"이겼습니다! 당신: {EMOJI[user_choice]} {user_choice}  — 컴퓨터: {EMOJI[comp_choice]} {comp_choice}")
    elif result == "lose":
        st.session_state.losses += 1
        st.error(f"졌습니다... 당신: {EMOJI[user_choice]} {user_choice}  — 컴퓨터: {EMOJI[comp_choice]} {comp_choice}")
    else:
        st.session_state.draws += 1
        st.info(f"무승부. 당신: {EMOJI[user_choice]} {user_choice}  — 컴퓨터: {EMOJI[comp_choice]} {comp_choice}")

    # Show current tallies after the result
    st.write("---")
    st.subheader("현재 스코어")
    st.write(f"라운드: {st.session_state.rounds}")
    st.write(f"승: {st.session_state.wins}  |  패: {st.session_state.losses}  |  무: {st.session_state.draws}")

