import streamlit as st
import time

from text_extractor import extract_text_from_pdf
from llm_engine import extract_concepts, generate_questions
from quiz_engine import init_quiz_state, evaluate_quiz

st.set_page_config(
    page_title="SmartQuizzer",
    layout="wide",
    initial_sidebar_state="collapsed"
)

init_quiz_state(st)

# Initialize state
if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False
if "show_review" not in st.session_state:
    st.session_state.show_review = False
if "show_config_modal" not in st.session_state:
    st.session_state.show_config_modal = False
if "show_quiz_modal" not in st.session_state:
    st.session_state.show_quiz_modal = False

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .upload-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 2rem;
    }
    .score-badge {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin: 2rem 0;
    }
    .correct-answer {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
        color: #000000;
    }
    .incorrect-answer {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
        color: #000000;
    }
    div[data-testid="stExpander"] {
        background-color: white;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🧠 SmartQuizzer</h1>
    <p>AI-powered MCQ quiz generator from your documents</p>
</div>
""", unsafe_allow_html=True)

# STAGE 1: Upload Document
if not st.session_state.get("extracted_text") and not st.session_state.quiz_submitted:
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.markdown("### 📄 Upload Your Document")
    st.markdown("Upload a PDF or TXT file to generate a quiz")
    
    uploaded = st.file_uploader("", type=["pdf", "txt"], label_visibility="collapsed")
    
    if uploaded:
        with st.spinner("Extracting text from document..."):
            st.session_state.extracted_text = extract_text_from_pdf(uploaded)
        st.success("✅ Text extracted successfully!")
        time.sleep(0.5)
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# STAGE 2: Generate Quiz (show config modal)
elif st.session_state.get("extracted_text") and not st.session_state.get("questions"):
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### ✅ Document Loaded")
        st.info("Your document is ready. Configure and generate your quiz!")
        
        if st.button("⚙️ Configure & Generate Quiz", use_container_width=True, type="primary"):
            st.session_state.show_config_modal = True

    # Configuration Modal
    if st.session_state.show_config_modal:
        st.markdown("---")
        st.markdown("### ⚙️ Quiz Configuration")
        
        col1, col2 = st.columns(2)
        with col1:
            n_questions = st.slider("Number of questions", 3, 20, 8)
            difficulty = st.selectbox("Difficulty", ["mix", "easy", "medium", "hard"])
        with col2:
            include_explanations = st.checkbox("Include explanations", True)
            st.write("")  # spacing
            st.write("")  # spacing
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🚀 Generate Quiz", use_container_width=True, type="primary"):
                with st.spinner("Generating your personalized quiz..."):
                    st.session_state.questions = generate_questions(
                        st.session_state.extracted_text,
                        n_questions,
                        include_explanations,
                        difficulty
                    )
                    st.session_state.current_question = 0
                    st.session_state.answers = {}
                    st.session_state.quiz_started = False
                    st.session_state.quiz_submitted = False
                    st.session_state.show_review = False
                    st.session_state.show_config_modal = False
                st.success("✅ Quiz generated successfully!")
                time.sleep(1)
                st.rerun()

# STAGE 3: Start Quiz Button
elif st.session_state.get("questions") and not st.session_state.quiz_started and not st.session_state.quiz_submitted:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### 🎯 Quiz Ready!")
        st.info(f"Your quiz has {len(st.session_state.questions)} questions. Good luck!")
        
        if st.button("▶️ Start Quiz", use_container_width=True, type="primary"):
            st.session_state.quiz_started = True
            st.session_state.show_quiz_modal = True
            st.rerun()

# STAGE 4: Quiz Modal (Taking the Quiz)
if st.session_state.quiz_started and not st.session_state.quiz_submitted:
    st.markdown("---")
    
    # Progress bar
    progress = (st.session_state.current_question + 1) / len(st.session_state.questions)
    st.progress(progress)
    
    q = st.session_state.questions[st.session_state.current_question]
    
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        st.markdown(f"### Question {st.session_state.current_question + 1} of {len(st.session_state.questions)}")
        st.markdown(f"**{q['question']}**")
        st.write("")
        
        options = [q["answer"]] + q["distractors"]
        selected = st.radio(
            "Select your answer:",
            options,
            key=f"q_{st.session_state.current_question}",
            index=None if st.session_state.current_question not in st.session_state.answers else options.index(st.session_state.answers[st.session_state.current_question])
        )
        
        if selected:
            st.session_state.answers[st.session_state.current_question] = selected
        
        st.write("")
        
        # Navigation buttons
        col_prev, col_submit, col_next = st.columns([1, 1, 1])
        
        with col_prev:
            if st.session_state.current_question > 0:
                if st.button("⬅️ Previous", use_container_width=True):
                    st.session_state.current_question -= 1
                    st.rerun()
        
        with col_next:
            if st.session_state.current_question < len(st.session_state.questions) - 1:
                if st.button("Next ➡️", use_container_width=True):
                    st.session_state.current_question += 1
                    st.rerun()
        
        with col_submit:
            answered_count = len(st.session_state.answers)
            total_count = len(st.session_state.questions)
            
            if st.button(f"✅ Submit Quiz ({answered_count}/{total_count})", use_container_width=True, type="primary"):
                if answered_count < total_count:
                    st.warning(f"You've answered {answered_count} out of {total_count} questions. Submit anyway?")
                else:
                    st.session_state.score = evaluate_quiz(
                        st.session_state.questions,
                        st.session_state.answers
                    )
                    st.session_state.quiz_submitted = True
                    st.session_state.quiz_started = False
                    st.rerun()

# STAGE 5: Results
if st.session_state.quiz_submitted and not st.session_state.show_review:
    score = st.session_state.score
    total = len(st.session_state.questions)
    percentage = (score / total) * 100
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div class="score-badge">
            🎉 Your Score<br>
            {score} / {total}
            <div style="font-size: 1.5rem; margin-top: 1rem;">
                {percentage:.1f}%
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if percentage >= 80:
            st.balloons()
            st.success("🌟 Excellent work! You've mastered this material!")
        elif percentage >= 60:
            st.info("👍 Good job! You have a solid understanding.")
        else:
            st.warning("📚 Keep studying! Review the explanations below.")
        
        st.write("")
        if st.button("📊 View Detailed Results", use_container_width=True, type="primary"):
            st.session_state.show_review = True
            st.rerun()
        
        if st.button("🔄 Start New Quiz", use_container_width=True):
            for key in ["extracted_text", "questions", "answers", "score", "quiz_started", "quiz_submitted", "show_review"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

# STAGE 6: Detailed Review
if st.session_state.show_review:
    score = st.session_state.score
    total = len(st.session_state.questions)
    
    st.markdown(f"""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 10px; margin-bottom: 2rem;">
        <h2>📊 Detailed Results: {score} / {total}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    for i, q in enumerate(st.session_state.questions):
        user_answer = st.session_state.answers.get(i, "Not answered")
        correct_answer = q["answer"]
        is_correct = user_answer == correct_answer
        
        # Show question with colored background based on correctness
        if is_correct:
            st.markdown(f"""
            <div class="correct-answer">
                <strong>Question {i + 1}:</strong> {q['question']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="incorrect-answer">
                <strong>Question {i + 1}:</strong> {q['question']}
            </div>
            """, unsafe_allow_html=True)
        
        # Expandable section for answer and explanation
        with st.expander("View Answer & Explanation"):
            st.markdown(f"**Your answer:** {user_answer}", unsafe_allow_html=False)
            if not is_correct:
                st.markdown(f"**Correct answer:** {correct_answer}", unsafe_allow_html=False)
            
            if q.get("explanation"):
                st.markdown("**💡 Explanation:**", unsafe_allow_html=False)
                st.markdown(f"<div style='color: #000000;'>{q['explanation']}</div>", unsafe_allow_html=True)
    
    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Start New Quiz", use_container_width=True, type="primary"):
            for key in ["extracted_text", "questions", "answers", "score", "quiz_started", "quiz_submitted", "show_review"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()