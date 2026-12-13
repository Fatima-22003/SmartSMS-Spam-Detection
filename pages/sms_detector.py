
import streamlit as st
import joblib
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="SmartSMS | AI Spam Detector",
    page_icon="📩",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #10172A, #171F38);
    color: #F8FAFC;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    text-align: center;
    padding: 30px 15px 20px 15px;
}

.logo {
    font-size: 48px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 46px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero p {
    color: #AAB6D3;
    font-size: 17px;
}

.section-title {
    color: #FFFFFF;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 12px;
}

div[data-testid="stTextArea"] textarea {
    background-color: #222D49;
    color: white;
    border: 1px solid #465575;
    border-radius: 12px;
    font-size: 16px;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #A78BFA;
    box-shadow: 0 0 0 1px #A78BFA;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #7C3AED, #6366F1);
    color: white;
    border: none;
    border-radius: 12px;
    height: 50px;
    font-size: 17px;
    font-weight: 700;
    width: 100%;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: linear-gradient(90deg, #6D28D9, #4F46E5);
    color: white;
    border: none;
}

.result-card {
    background: #222D49;
    border: 1px solid #465575;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    margin-top: 20px;
}

.result-card h2 {
    font-size: 27px;
    margin-bottom: 8px;
}

.result-card p {
    color: #C5CEE2;
    font-size: 16px;
}

.info-card {
    background: #222D49;
    border: 1px solid #465575;
    border-radius: 14px;
    padding: 18px;
    margin-top: 15px;
}

.footer {
    text-align: center;
    color: #8491AD;
    font-size: 13px;
    margin-top: 35px;
    padding-top: 20px;
    border-top: 1px solid #35415E;
}

label {
    color: #E2E8F0 !important;
}

/* ---------------- BACK BUTTON DESIGN ---------------- */

div[data-testid="stButton"]:has(button[kind="secondary"]) {
    width: fit-content;
    margin-top: 25px;
    margin-bottom: 15px;
}

div[data-testid="stButton"]:has(button[kind="secondary"]) button {
    width: auto;
    min-width: 180px;
    height: 42px;
    padding: 0 18px;
    background: #222D49;
    color: #C4B5FD;
    border: 1px solid #7C3AED;
    border-radius: 10px;
    font-size: 14px;
    font-weight: 600;
}

div[data-testid="stButton"]:has(button[kind="secondary"]) button:hover {
    background: #35415E;
    color: white;
    border: 1px solid #A78BFA;
}

</style>
""", unsafe_allow_html=True)

# ---------------- BACK TO WELCOME BUTTON ----------------

if st.button("← Back to Welcome", type="secondary"):
    st.switch_page("welcome")

# ---------------- LOAD TRAINED MODEL ----------------

@st.cache_resource
def load_model():

    # Load model from the main project folder
    model_path = (
        Path(__file__).resolve().parent.parent
        / "smartsms_model.joblib"
    )

    if not model_path.exists():
        st.error(
            "Trained model file not found. "
            "Please make sure smartsms_model.joblib "
            "is uploaded to the main GitHub project folder."
        )
        st.stop()

    bundle = joblib.load(model_path)

    return bundle


model_bundle = load_model()

model = model_bundle["model"]
vectorizer = model_bundle["vectorizer"]
threshold = model_bundle["threshold"]

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="logo">📩</div>
    <h1>SmartSMS</h1>
    <p>Intelligent SMS Spam Detection System</p>
    <p>Protect yourself by checking suspicious messages.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ---------------- MESSAGE INPUT ----------------

st.markdown(
    '<div class="section-title">🔍 Analyze Your Message</div>',
    unsafe_allow_html=True
)

st.write(
    "Paste an English SMS message below. "
    "Our machine learning model will analyze it."
)

with st.form("sms_form"):

    message = st.text_area(
        "Your SMS Message",
        placeholder="Example: Congratulations! You have won a free prize. Call now!",
        height=160
    )

    submitted = st.form_submit_button("🔎 Analyze Message")

# ---------------- PREDICTION AND INPUT VALIDATION ----------------

if submitted:

    cleaned_message = message.strip()

    # Check for empty input
    if not cleaned_message:

        st.warning(
            "Please enter an SMS message before analyzing."
        )

    else:

        # Extract words using the trained vectorizer's analyzer
        analyzer = vectorizer.build_analyzer()

        words = analyzer(cleaned_message)

        # Check which words exist in the trained vocabulary
        known_words = [
            word for word in words
            if word in vectorizer.vocabulary_
        ]

        # Reject input with no recognizable vocabulary words
        if not known_words:

            st.warning(
                "Invalid input! We could not recognize this as "
                "a meaningful English SMS message. "
                "Please enter a valid SMS message."
            )

        else:

            # Convert message into TF-IDF features
            message_tfidf = vectorizer.transform(
                [cleaned_message]
            )

            # Get Spam probability
            spam_index = list(model.classes_).index("spam")

            spam_probability = model.predict_proba(
                message_tfidf
            )[0][spam_index]

            # Display prediction
            if spam_probability >= threshold:

                st.markdown("""
                <div class="result-card">
                    <h2 style="color:#F87171;">🚨 SPAM MESSAGE</h2>
                    <p>This message has been classified as Spam.</p>
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown("""
                <div class="result-card">
                    <h2 style="color:#4ADE80;">✅ NOT SPAM (HAM)</h2>
                    <p>This message has been classified as Not Spam.</p>
                </div>
                """, unsafe_allow_html=True)

            # Display analysis result
            st.markdown(
                '<div class="section-title">📊 Analysis Result</div>',
                unsafe_allow_html=True
            )

            st.metric(
                "Estimated Spam Probability",
                f"{spam_probability * 100:.2f}%"
            )

            st.progress(float(spam_probability))

            st.caption(
                "This percentage represents the model's estimated "
                "likelihood that the message belongs to the Spam class."
            )

# ---------------- INFORMATION SECTION ----------------

st.markdown("""
<div class="info-card">
    <h4 style="color:#C4B5FD;">🔒 Privacy</h4>
    <p style="color:#CBD5E1;">
    Messages are processed for prediction and are not stored by this application.
    </p>
</div>

<div class="info-card">
    <h4 style="color:#C4B5FD;">⚠️ Important Notice</h4>
    <p style="color:#CBD5E1;">
    SmartSMS classifies messages as Spam or Not Spam.
    A Not Spam prediction does not guarantee that a message or its links are safe.
    </p>
</div>

<div class="footer">
    SmartSMS | AI-Based SMS Spam Detection System<br>
    Powered by Machine Learning
</div>
""", unsafe_allow_html=True)
