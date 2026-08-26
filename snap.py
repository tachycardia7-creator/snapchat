import streamlit as st

# ---------- PAGE SETTINGS ----------
st.set_page_config(
    page_title="BSE Challenge",
    page_icon="💀",
    layout="centered"
)

# ---------- SESSION STATE ----------
if "page" not in st.session_state:
    st.session_state.page = 1

if "name" not in st.session_state:
    st.session_state.name = ""

if "bse_guess" not in st.session_state:
    st.session_state.bse_guess = ""

if "password" not in st.session_state:
    st.session_state.password = ""

if "q1" not in st.session_state:
    st.session_state.q1 = ""

if "q2" not in st.session_state:
    st.session_state.q2 = ""

if "q3" not in st.session_state:
    st.session_state.q3 = ""

if "code_attempts" not in st.session_state:
    st.session_state.code_attempts = 0

# ---------- DESIGN ----------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #ffe6f0, #eee6ff);
}

.block-container {
    max-width: 700px;
    padding-top: 60px;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    margin-bottom: 35px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    margin: 20px 0;
}

.clue {
    background: white;
    padding: 20px;
    border-radius: 15px;
    margin: 12px 0;
    text-align: center;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# PAGE 1 — NAME
# ============================================================

if st.session_state.page == 1:

    st.markdown(
        '<div class="title">✨ HELLO THERE ✨</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Before we begin...</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="card"><h2>What is your name? 👀</h2></div>',
        unsafe_allow_html=True
    )

    name = st.text_input(
        "Your name",
        placeholder="Enter your name...",
        label_visibility="collapsed"
    )

    if st.button("ENTER →", use_container_width=True):

        if name.strip():

            st.session_state.name = name.strip()
            st.session_state.page = 2
            st.rerun()

        else:

            st.warning("You forgot your name 😂")


# ============================================================
# PAGE 2 — BSE
# ============================================================

elif st.session_state.page == 2:

    st.markdown(
        f'<div class="title">💫 WELCOME {st.session_state.name.upper()} 💫</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="card"><h1>B S E</h1></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="card"><h3>Do you know what BSE stands for? 👀</h3></div>',
        unsafe_allow_html=True
    )

    guess = st.text_input(
        "BSE guess",
        placeholder="Take your best guess...",
        label_visibility="collapsed"
    )

    if st.button("LOCK MY ANSWER 🔒", use_container_width=True):

        if guess.strip():

            st.session_state.bse_guess = guess.strip()
            st.session_state.page = 3
            st.rerun()

        else:

            st.warning("You have to guess something 😂")


# ============================================================
# PAGE 3 — REVEAL
# ============================================================

elif st.session_state.page == 3:

    st.markdown(
        '<div class="title">🤔 INTERESTING...</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="card">
        <h3>Your answer:</h3>
        <h2>{st.session_state.bse_guess}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.error("❌ WRONG ANSWER 😂")

    st.markdown(
        '<div class="card"><h2>BSE = Boring Software Engineer 💀</h2></div>',
        unsafe_allow_html=True
    )

    if st.button("WHAT'S NEXT? 👀", use_container_width=True):

        st.session_state.page = 4
        st.rerun()


# ============================================================
# PAGE 4 — PASSWORD
# ============================================================

elif st.session_state.page == 4:

    st.markdown(
        '<div class="title">🔐 LEVEL 2</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="card">
        <h2>Level 2 is locked.</h2>
        <p>You need a password to continue.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter password..."
    )

    if st.button("UNLOCK 🔓", use_container_width=True):

        # CHANGE THIS PASSWORD TO YOUR OWN
        if password == "BSE":

            st.success("✅ ACCESS GRANTED!")
            st.session_state.page = 5
            st.rerun()

        else:

            st.error("❌ ACCESS DENIED")
            st.write("Nice try, BSE. 😂")


# ============================================================
# PAGE 5 — CODE 0701
# ============================================================

elif st.session_state.page == 5:

    st.markdown(
        '<div class="title">🔢 CRACK THE CODE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Four clues. One code. 👀</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="clue">
        🧩 <b>CLUE 1</b><br><br>
        The first digit is something that,
        if you get in an exam...<br><br>
        <b>YOU FAIL. 💀</b>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="clue">
        🧩 <b>CLUE 2</b><br><br>
        The second digit is the number of
        <b>wonders in the world. 🌎</b>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="clue">
        🧩 <b>CLUE 3</b><br><br>
        The third digit is a number strongly
        associated with the history of Indian mathematics. 🇮🇳
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="clue">
        🧩 <b>CLUE 4</b><br><br>
        Your guess if you know, you know. 👀<br><br>
        <b>Related to YOU.</b>
        </div>
        """,
        unsafe_allow_html=True
    )

    code = st.text_input(
        "4 digit code",
        max_chars=4,
        placeholder="_ _ _ _",
        label_visibility="collapsed"
    )

    if st.button("UNLOCK CODE 🔓", use_container_width=True):

        st.session_state.code_attempts += 1

        if code == "0701":

            st.success("🎉 ACCESS GRANTED!")

            st.session_state.page = 6
            st.rerun()

        else:

            attempts_left = 3 - st.session_state.code_attempts

            if attempts_left > 0:

                st.error("❌ WRONG CODE 😂")
                st.info(f"Attempts remaining: {attempts_left}")

            else:

                st.error("💀 OUT OF ATTEMPTS")


# ============================================================
# PAGE 6 — LEVEL 3 INTRO
# ============================================================

elif st.session_state.page == 6:

    st.markdown(
        '<div class="title">🔓 LEVEL 3</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="card">
        <h2>THE HONESTY TEST 👀</h2>
        <p>
        You made it this far...
        </p>
        <p>
        Now answer <b>3 questions honestly.</b>
        </p>
        <p>
        No skipping. 😌
        </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("BEGIN →", use_container_width=True):

        st.session_state.page = 7
        st.rerun()


# ============================================================
# PAGE 7 — QUESTION 1
# ============================================================

elif st.session_state.page == 7:

    st.markdown("## 💭 Question 1 / 3")

    st.markdown(
        '<div class="card"><h2>What is one thing you like most about yourself?</h2></div>',
        unsafe_allow_html=True
    )

    answer = st.text_area(
        "Answer",
        placeholder="Be honest...",
        label_visibility="collapsed"
    )

    if st.button("LOCK MY ANSWER 🔒", use_container_width=True):

        if answer.strip():

            st.session_state.q1 = answer
            st.session_state.page = 8
            st.rerun()

        else:

            st.warning("No escaping. Answer honestly 😂")


# ============================================================
# PAGE 8 — QUESTION 2
# ============================================================

elif st.session_state.page == 8:

    st.markdown("## 🎵 Question 2 / 3")

    st.markdown(
        '<div class="card"><h2>What is one song that makes you think about me?</h2></div>',
        unsafe_allow_html=True
    )

    answer = st.text_input(
        "Song",
        placeholder="Song name...",
        label_visibility="collapsed"
    )

    if st.button("LOCK MY ANSWER 🔒", use_container_width=True):

        if answer.strip():

            st.session_state.q2 = answer
            st.session_state.page = 9
            st.rerun()

        else:

            st.warning("Surely you know ONE song 😂")


# ============================================================
# PAGE 9 — QUESTION 3
# ============================================================

elif st.session_state.page == 9:

    st.markdown("## 😊 Question 3 / 3")

    st.markdown(
        '<div class="card"><h2>What is one thing that makes you happy?</h2></div>',
        unsafe_allow_html=True
    )

    answer = st.text_area(
        "Answer",
        placeholder="Anything — big or small...",
        label_visibility="collapsed"
    )

    if st.button("LOCK MY ANSWER 🔒", use_container_width=True):

        if answer.strip():

            st.session_state.q3 = answer
            st.session_state.page = 10
            st.rerun()

        else:

            st.warning("Last one. Don't escape now 😂")


# ============================================================
# PAGE 10 — GUESS SPECIAL
# ============================================================

elif st.session_state.page == 10:

    st.markdown(
        '<div class="title">🔓 LEVEL 4</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">GUESS THE WORD 👀</div>',
        unsafe_allow_html=True
    )

    clues = [
        "Not everyone gets to be this... but unfortunately, you might. 😂",
        "It's definitely NOT boring. Sorry, BSE. 💀",
        "It makes you stand out from the NPCs. 😂",
        "It's the opposite of ordinary.",
        "It starts with S and ends with L. Premium-level assistance provided. 💀"
    ]

    for i, clue in enumerate(clues, 1):

        st.markdown(
            f'<div class="clue">🧩 <b>CLUE {i}</b><br><br>{clue}</div>',
            unsafe_allow_html=True
        )

    guess = st.text_input(
        "Word",
        placeholder="_ _ _ _ _ _ _",
        label_visibility="collapsed"
    )

    if st.button("LOCK MY GUESS 🔒", use_container_width=True):

        if guess.strip().lower() == "special":

            st.success("✨ CORRECT! ✨")
            st.session_state.page = 11
            st.rerun()

        else:

            st.error("❌ Nope 😂")
            st.info("Think... S _ _ _ _ _ _ L 👀")


# ============================================================
# PAGE 11 — CONGRATULATIONS
# ============================================================

elif st.session_state.page == 11:

    st.balloons()

    st.markdown(
        '<div class="title">🎉 CONGRATULATIONS! 🎉</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="card">
        <h2>YOU ACTUALLY DID IT. 😂</h2>
        <p>Challenge completed successfully.</p>
        <p><b>BSE has officially survived.</b> 💀</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        '<div class="title">🎁 YOUR REWARD</div>',
        unsafe_allow_html=True
    )

    st.info("📸 Your funny photo will appear here!")

    st.markdown(
        """
        <div class="card">
        <h2>MISSION COMPLETE 🫡</h2>
        <p>Thank you for participating in this completely unnecessary investigation.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
