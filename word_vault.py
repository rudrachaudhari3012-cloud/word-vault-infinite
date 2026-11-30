    """
    Call from another Streamlit module:

        from word_vault import render_word_vault
        render_word_vault(st, student_id=user["id"])

    Or run this file directly:
        streamlit run word_vault.py
    """

    init_db()
    inject_style()
    header()

    if "wv_student_id" not in st.session_state:
        st.session_state.wv_student_id = str(student_id)

    # New student/session protection
    if str(st.session_state.wv_student_id) != str(student_id):
        reset_game(student_id)

    if "wv_level" not in st.session_state:
        st.session_state.wv_level = 1

    if "wv_phase" not in st.session_state:
        st.session_state.wv_phase = "ready"

    if "wv_playing" not in st.session_state:
        st.session_state.wv_playing = False

    if "wv_result" not in st.session_state:
        st.session_state.wv_result = None

    count, timer = get_level_settings(st.session_state.wv_level)
    level = st.session_state.wv_level

    # Top information
    c1, c2, c3 = st.columns(3)

    c1.metric("LEVEL", level)
    c2.metric("WORDS", count)
    c3.metric("TIME", f"{timer}s")

    st.markdown(
        f"""
        <div class="wv-card">
            <div class="wv-small">CURRENT RANK</div>
            <div class="wv-highlight">{get_rank(level)}</div>
            <div class="wv-small">
                Memorization: {timer} seconds • Word count: {count}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    tab1, tab2 = st.tabs(["🧠 PLAY", "📊 HISTORY"])

    with tab1:

        phase = st.session_state.wv_phase

        if phase == "ready":
            st.markdown("## Ready for your challenge?")

            st.write("""
            1. બધા words ધ્યાનથી જુઓ.
            2. 10 seconds અથવા level પ્રમાણે સમય મળશે.
            3. Words hide થયા પછી સાચા sequenceમાં લખો.
            4. Result, score અને XP મેળવો.
            """)

            st.markdown(
                """
                <div class="wv-card">
                    <div class="wv-word">MEMORIZE → RECALL → MASTER</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "🚀 START MEMORY MISSION",
                use_container_width=True
            ):
                start_round()
                st.rerun()

        elif phase == "memorize":
            memorization_phase()

        elif phase == "recall":
            recall_phase()

        elif phase == "result":
            result_phase()

    with tab2:
        history_phase(student_id)


# ==========================================================
# STANDALONE MODE
# ==========================================================

if __name__ == "__main__":
    st.set_page_config(
        page_title="Word Vault | AB SCHOOL LOOP AI",
        page_icon="🧠",
        layout="wide"
    )

    render_word_vault(st, student_id="demo_student")
