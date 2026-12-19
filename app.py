import streamlit as st

from ai_engine import generate_challenge
from evaluator import evaluate_answer


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SkillSpark AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. SESSION STATE
# ==========================================

if "challenge" not in st.session_state:
    st.session_state.challenge = None

if "evaluation" not in st.session_state:
    st.session_state.evaluation = None

if "selected_category" not in st.session_state:
    st.session_state.selected_category = "Python"

if "selected_difficulty" not in st.session_state:
    st.session_state.selected_difficulty = "Easy"


# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #eaf4ff 0%,
        #ffffff 50%,
        #eaf4ff 100%
    );
}

.main-title {
    text-align: center;
    font-size: 46px;
    font-weight: 800;
    color: #145da0;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #52677d;
    font-size: 18px;
    margin-bottom: 25px;
}

.section-title {
    color: #145da0;
    font-weight: bold;
}

.category-card {
    background-color: white;
    padding: 20px 10px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #c9def5;
    min-height: 115px;
}

.question-card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border-left: 5px solid #1769aa;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.06);
    color: #17324d;
}

div.stButton > button {
    background-color: #1769aa;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #0d477a;
    color: white;
}

.footer {
    text-align: center;
    color: #60758a;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">⚡ SkillSpark AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Learn • Practice • Improve • Succeed'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 5. SIDEBAR SETTINGS
# ==========================================

st.sidebar.title("⚙️ Challenge Settings")

st.sidebar.write(
    "Customize your challenge according to your skills."
)

category = st.sidebar.selectbox(
    "Choose Your Category",
    [
        "Python",
        "Communication",
        "Aptitude",
        "General Knowledge"
    ],
    key="selected_category"
)

difficulty = st.sidebar.selectbox(
    "Choose Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ],
    key="selected_difficulty"
)

st.sidebar.divider()

st.sidebar.info(
    "Select a category and difficulty, "
    "then generate your personalized AI challenge."
)


# ==========================================
# 6. HOMEPAGE
# ==========================================

st.subheader("👋 Welcome to SkillSpark!")

st.write(
    """
    SkillSpark is an AI-powered learning platform that
    helps students improve their knowledge through
    personalized challenges and instant feedback.
    """
)

st.subheader("📚 Explore Our Categories")

col1, col2, col3, col4 = st.columns(4)

category_details = [
    (col1, "🐍", "Python", "Programming skills"),
    (col2, "💬", "Communication", "English and speaking"),
    (col3, "🧮", "Aptitude", "Logical thinking"),
    (col4, "🌍", "General Knowledge", "World awareness")
]

for col, emoji, name, description in category_details:

    with col:

        st.markdown(
            f"""
            <div class="category-card">
                <h2>{emoji}</h2>
                <b>{name}</b>
                <p style="font-size:12px;color:#60758a;">
                    {description}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.write("")


# ==========================================
# 7. GENERATE CHALLENGE
# ==========================================

st.divider()

st.subheader("🎯 Generate Your Challenge")

st.write(
    f"**Selected Category:** {category}  \n"
    f"**Selected Difficulty:** {difficulty}"
)

if st.button(
    "⚡ Generate Challenge",
    use_container_width=True
):

    try:

        with st.spinner(
            "SkillSpark AI is preparing your challenge..."
        ):

            # Calling Member 2
            # Member 2 internally calls Member 3

            challenge = generate_challenge(
                category,
                difficulty
            )

            st.session_state.challenge = challenge

            # Clear previous evaluation
            st.session_state.evaluation = None

        st.success("Your challenge is ready!")

    except Exception as e:

        st.error(
            f"Unable to generate challenge: {e}"
        )


# ==========================================
# 8. DISPLAY GENERATED QUESTION
# ==========================================

if st.session_state.challenge:

    challenge = st.session_state.challenge

    st.divider()

    st.subheader("📝 Your Challenge")

    st.caption(
        f"Category: {challenge.get('category', category)} "
        f"| Difficulty: {challenge.get('difficulty', difficulty)}"
    )

    st.markdown(
        f"""
        <div class="question-card">
            <h4>Question</h4>
            <p>{challenge['question']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # ======================================
    # 9. ANSWER SUBMISSION
    # ======================================

    st.subheader("✍️ Submit Your Answer")

    with st.form("answer_submission_form"):

        student_answer = st.text_area(
            "Enter your answer below:",
            placeholder="Type your answer here...",
            height=150
        )

        submit_answer = st.form_submit_button(
            "🚀 Submit Answer",
            use_container_width=True
        )

    if submit_answer:

        if not student_answer.strip():

            st.warning(
                "Please enter your answer before submitting."
            )

        else:

            try:

                with st.spinner(
                    "AI is evaluating your answer..."
                ):

                    # Calling Member 4
                    # Exact parameters from evaluator.py

                    evaluation = evaluate_answer(
                        question=challenge["question"],
                        expected_answer=challenge["expected_answer"],
                        student_answer=student_answer,
                        category=challenge.get(
                            "category",
                            category
                        )
                    )

                    st.session_state.evaluation = evaluation

                st.success("Answer evaluated successfully!")

            except Exception as e:

                st.error(
                    f"Answer evaluation failed: {e}"
                )


# ==========================================
# 10. DISPLAY EVALUATION RESULTS
# ==========================================

if st.session_state.evaluation:

    result = st.session_state.evaluation

    st.divider()

    st.subheader("🏆 Your Performance")

    score = float(result.get("score", 0))
    score = max(0, min(10, score))

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Your Score",
            f"{score:g}/10"
        )

    with col2:

        st.metric(
            "Percentage",
            f"{score * 10:.0f}%"
        )

    st.progress(score / 10)

    if score >= 8:

        st.success(
            "Excellent! You have performed very well! 🎉"
        )

    elif score >= 5:

        st.info(
            "Good attempt! Keep practising to improve. 👍"
        )

    else:

        st.warning(
            "Don't give up! Practice makes you better. 💪"
        )

    # ======================================
    # FEEDBACK
    # ======================================

    st.subheader("💬 AI Feedback")

    st.write(
        result.get(
            "feedback",
            "No feedback available."
        )
    )

    # ======================================
    # CORRECT POINTS
    # ======================================

    st.subheader("✅ Correct Points")

    correct_points = result.get("correct_points", [])

    if correct_points:

        for point in correct_points:
            st.write(f"✔️ {point}")

    else:

        st.write("No correct points identified.")

    # ======================================
    # MISSING POINTS
    # ======================================

    st.subheader("📌 Missing Points")

    missing_points = result.get("missing_points", [])

    if missing_points:

        for point in missing_points:
            st.write(f"• {point}")

    else:

        st.write("No major points are missing.")

    # ======================================
    # CORRECT ANSWER
    # ======================================

    st.subheader("📖 Correct Answer")

    st.info(
        result.get(
            "correct_answer",
            challenge["expected_answer"]
        )
    )

    # ======================================
    # EXPLANATION
    # ======================================

    st.subheader("💡 Explanation")

    st.write(
        result.get(
            "explanation",
            challenge.get("explanation", "")
        )
    )

    # ======================================
    # IMPROVEMENT SUGGESTIONS
    # ======================================

    st.subheader("🚀 Improvement Suggestions")

    suggestions = result.get(
        "improvement_suggestions",
        []
    )

    if suggestions:

        for suggestion in suggestions:
            st.write(f"👉 {suggestion}")

    else:

        st.write("Keep practising regularly!")

    # ======================================
    # TRY AGAIN
    # ======================================

    if st.button(
        "🔄 Generate Another Challenge",
        use_container_width=True
    ):

        st.session_state.challenge = None
        st.session_state.evaluation = None

        st.rerun()


# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div class="footer">
        ⚡ <b>SkillSpark AI</b><br>
        Practice Today, Excel Tomorrow!<br>
        Empowering Students Through AI
    </div>
    """,
    unsafe_allow_html=True
)
