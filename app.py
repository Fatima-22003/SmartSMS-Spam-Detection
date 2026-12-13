
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="SmartSMS | Welcome",
    page_icon="📩",
    layout="centered"
)

# ---------------- CHECK PROJECT FILES ----------------

project_root = Path(__file__).resolve().parent

st.write("Project root files:", [
    p.name for p in project_root.iterdir()
])

pages_dir = project_root / "pages"

if pages_dir.exists():
    st.write("Pages folder files:", [
        p.name for p in pages_dir.iterdir()
    ])
else:
    st.error("The pages folder does not exist.")

detector_file = pages_dir / "sms_detector.py"

if not detector_file.is_file():
    st.error(f"Detector page not found at: {detector_file}")
    st.stop()

# ---------------- REGISTER DETECTOR PAGE ----------------

detector_page = st.Page(
    detector_file,
    title="SMS Detector",
    icon="📩"
)

# ---------------- WELCOME PAGE ----------------

def welcome_page():

    # Custom CSS
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #10172A, #1D2645);
        color: white;
    }

    .main .block-container {
        max-width: 850px;
        padding-top: 5rem;
        padding-bottom: 2rem;
    }

    .welcome-box {
        background: rgba(255, 255, 255, 0.07);
        padding: 45px 35px;
        border-radius: 22px;
        border: 1px solid rgba(255,255,255,0.15);
        text-align: center;
    }

    .logo {
        font-size: 65px;
        margin-bottom: 15px;
    }

    .app-title {
        font-size: 48px;
        font-weight: 800;
        color: #FFFFFF;
        margin-bottom: 10px;
    }

    .subtitle {
        font-size: 22px;
        color: #A9B8FF;
        margin-bottom: 25px;
    }

    .description {
        font-size: 17px;
        color: #D5DDF0;
        line-height: 1.8;
    }

    .stButton > button {
        background: #6758D9;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 13px;
        font-size: 18px;
        font-weight: bold;
        width: 100%;
    }

    .stButton > button:hover {
        background: #796BEA;
        color: white;
        border: none;
    }

    .footer-text {
        color: #C5D0EA;
        text-align: center;
        font-size: 14px;
        margin-top: 25px;
    }

    footer {
        visibility: hidden;
    }
    </style>
    """, unsafe_allow_html=True)

    # Welcome page design
    st.markdown("""
    <div class="welcome-box">
    <div class="logo">📩</div>
    <div class="app-title">SmartSMS</div>
    <div class="subtitle">AI-Powered SMS Spam Detector</div>
    <div class="description">
    Protect yourself from unwanted and suspicious
    text messages with intelligent SMS classification.
    <br><br>
    SmartSMS uses Machine Learning to identify
    whether a message is <b>Spam</b> or <b>Not Spam</b>.
    </div>
    </div>
    """, unsafe_allow_html=True)

    # Get Started button
    st.write("")

    if st.button("Get Started →", use_container_width=True):
        st.switch_page(detector_page)

    # Footer
    st.markdown("""
    <div class="footer-text">
    Simple &nbsp; • &nbsp; Fast &nbsp; • &nbsp; Privacy-conscious
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.caption("SmartSMS | AI-Based SMS Spam Detection System")


# ---------------- REGISTER BOTH PAGES ----------------

welcome = st.Page(
    welcome_page,
    title="Welcome",
    icon="📩",
    default=True
)

pg = st.navigation(
    [welcome, detector_page],
    position="hidden"
)

# ---------------- RUN APPLICATION ----------------

pg.run()
