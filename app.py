import streamlit as st
import matplotlib.pyplot as plt
from supabase import create_client

# ------------------ SUPABASE CONFIG ------------------
SUPABASE_URL = "https://dxyxapxmwrawimflooza.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImR4eXhhcHhtd3Jhd2ltZmxvb3phIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQ3ODY5MDYsImV4cCI6MjA5MDM2MjkwNn0.Mq_o49YLuJ7QWS_-OGsuLtYU6wOC54wUHPwGBMwZ-3s"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


# ------------------ UPDATED CSS FOR VISIBILITY ------------------
def add_custom_css():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(to bottom, #f8f9fa, #e9ecef);
        }

        /* Fix Invisible Text: Force dark colors for labels and titles */
        h1, h2, h3, p, label, .stMarkdown {
            color: #1e293b !important; 
        }

        /* Input Field Styling: White text inside dark inputs */
        input {
            color: white !important;
        }

        /* Card-like containers */
        .stNumberInput {
            background-color: white;
            padding: 10px;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        }

        /* Predict Button */
        div.stButton > button:first-child {
            background-color: #1e3a8a;
            color: white !important;
            border-radius: 10px;
            width: 100%;
            font-weight: bold;
            border: none;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# ------------------ FUNCTION TO STORE DATA ------------------
def insert_data(age, glucose, result):
    data = {"age": age, "glucose": glucose, "result": result}
    supabase.table("users_data").insert(data).execute()


# ------------------ STREAMLIT UI ------------------
st.set_page_config(page_title="Diabetes Prediction", layout="centered")
add_custom_css()

st.title("🩺 Diabetes Prediction System")
st.write("Please provide the patient details below for a clinical assessment.")

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Enter Age", min_value=1, max_value=120, value=25)
with col2:
    glucose = st.number_input("Enter Glucose Level (mg/dL)", min_value=0.0, value=100.0)

if st.button("Generate Prediction Report"):
    if glucose > 140:
        result = "Diabetic"
        st.error("⚠️ **Assessment:** You may be Diabetic.")
    else:
        result = "Not Diabetic"
        st.success("✅ **Assessment:** Glucose levels are within normal range.")

    insert_data(age, glucose, result)

    st.markdown("---")
    st.subheader("📊 Clinical Analysis")

    # ------------------ IMPROVED PROFESSIONAL GRAPHS ------------------
    plt.rcParams.update({'font.size': 10, 'font.family': 'sans-serif'})

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor('#f8f9fa')  # Match app background

    # Graph 1: Glucose Comparison
    colors = ['#3b82f6', '#94a3b8']
    bars = ax1.bar(["Your Glucose", "Normal"], [glucose, 100], color=colors, width=0.6)
    ax1.set_title("Glucose Comparison", fontweight='bold', pad=15)
    ax1.set_ylabel("mg/dL")
    ax1.grid(axis='y', linestyle='--', alpha=0.7)
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)

    # Graph 2: Risk Meter
    if glucose < 100:
        risk, level, r_color = 1, "Low", "#22c55e"
    elif glucose <= 140:
        risk, level, r_color = 2, "Moderate", "#f59e0b"
    else:
        risk, level, r_color = 3, "High", "#ef4444"

    ax2.barh(["Risk Level"], [risk], color=r_color, height=0.4)
    ax2.set_xlim(0, 3)
    ax2.set_xticks([1, 2, 3])
    ax2.set_xticklabels(['Low', 'Moderate', 'High'])
    ax2.set_title(f"Status: {level}", fontweight='bold', pad=15, color=r_color)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['left'].set_visible(False)

    plt.tight_layout()
    st.pyplot(fig)
