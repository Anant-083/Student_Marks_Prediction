import streamlit as st
import pandas as pd
from pathlib import Path
from predict import predict_marks

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# ---------- STYLING ----------

st.markdown("""
<style>
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(120deg, #172554, #1e40af);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    margin-bottom: 8px;
}

.hero p {
    color: #dbeafe;
    margin-bottom: 0;
}

.result-card {
    background: linear-gradient(120deg, #0f766e, #115e59);
    padding: 25px;
    border-radius: 18px;
    color: white;
    text-align: center;
}

.result-card h1 {
    color: white;
    font-size: 55px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------

st.markdown("""
<div class="hero">
    <h1>🎓 Student Performance Predictor</h1>
    <p>Predict exam scores and explore five machine learning models.</p>
</div>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs([
    "🎯 Predict Marks",
    "📊 Model Comparison"
])

# ---------- PREDICTION TAB ----------

with tab1:

    st.subheader("Student Information")

    with st.form("prediction_form"):

        st.markdown("### 📚 Academic Details")

        col1, col2 = st.columns(2)

        with col1:
            hours = st.slider("Study Hours per Week", 1, 44, 20)
            attendance = st.slider("Attendance (%)", 60, 100, 80)
            previous = st.slider("Previous Exam Score", 50, 100, 70)

        with col2:
            sleep = st.slider("Sleep Hours", 4, 10, 7)
            tutoring = st.slider("Tutoring Sessions", 0, 8, 1)
            physical = st.slider("Physical Activity Hours", 0, 6, 3)

        st.markdown("### 🏫 School Information")

        col3, col4 = st.columns(2)

        with col3:
            school = st.selectbox("School Type", ["Public", "Private"])
            teacher = st.selectbox(
                "Teacher Quality",
                ["Low", "Medium", "High", "Unknown"]
            )
            resources = st.selectbox(
                "Access to Resources",
                ["Low", "Medium", "High"]
            )

        with col4:
            distance = st.selectbox(
                "Distance from Home",
                ["Near", "Moderate", "Far", "Unknown"]
            )
            parental = st.selectbox(
                "Parental Involvement",
                ["Low", "Medium", "High"]
            )
            education = st.selectbox(
                "Parental Education Level",
                ["High School", "College", "Postgraduate", "Unknown"]
            )

        with st.expander("Additional Student Information"):

            col5, col6 = st.columns(2)

            with col5:
                income = st.selectbox(
                    "Family Income",
                    ["Low", "Medium", "High"]
                )
                motivation = st.selectbox(
                    "Motivation Level",
                    ["Low", "Medium", "High"]
                )
                peer = st.selectbox(
                    "Peer Influence",
                    ["Positive", "Neutral", "Negative"]
                )
                gender = st.selectbox(
                    "Gender",
                    ["Male", "Female"]
                )

            with col6:
                internet = st.selectbox(
                    "Internet Access",
                    ["Yes", "No"]
                )
                activities = st.selectbox(
                    "Extracurricular Activities",
                    ["Yes", "No"]
                )
                disabilities = st.selectbox(
                    "Learning Disabilities",
                    ["Yes", "No"]
                )

        submitted = st.form_submit_button(
            "🎯 Predict Exam Score",
            use_container_width=True
        )

    if submitted:

        student = {
            "Hours_Studied": hours,
            "Attendance": attendance,
            "Parental_Involvement": parental,
            "Access_to_Resources": resources,
            "Extracurricular_Activities": activities,
            "Sleep_Hours": sleep,
            "Previous_Scores": previous,
            "Motivation_Level": motivation,
            "Internet_Access": internet,
            "Tutoring_Sessions": tutoring,
            "Family_Income": income,
            "Teacher_Quality": teacher,
            "School_Type": school,
            "Peer_Influence": peer,
            "Physical_Activity": physical,
            "Learning_Disabilities": disabilities,
            "Parental_Education_Level": education,
            "Distance_from_Home": distance,
            "Gender": gender
        }

        prediction = predict_marks(student)

        st.markdown("### Prediction Result")

        st.markdown(
            f"""
            <div class="result-card">
                <p>Predicted Exam Score</p>
                <h1>{prediction:.2f}</h1>
                <p>Model: Ridge Regression</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption(
            "This prediction is an estimate and should not be treated "
            "as a guaranteed academic outcome."
        )

# ---------- MODEL COMPARISON TAB ----------

with tab2:

    st.subheader("Five-Model Comparison")

    BASE_DIR = Path(__file__).resolve().parent

    comparison_file = BASE_DIR / "results" / "model_comparison.csv"

    if comparison_file.exists():

        comparison = pd.read_csv(comparison_file)

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Cross-Validation MAE")

        st.bar_chart(
            comparison.set_index("Model")["CV_MAE"]
        )

        st.info(
            "Lower MAE means better average prediction performance. "
            "Ridge Regression achieved the lowest validation MAE "
            "in our initial comparison."
        )

    else:
        st.warning("Model comparison results not found.")

st.divider()

st.caption(
    "Student Performance Prediction | "
    "Five Regression Models | Built with Python and Streamlit"
)