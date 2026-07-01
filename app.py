import streamlit as st
import pickle

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="Spam Detection",
    page_icon="📩",
    layout="centered"
)

# ------------------------------
# Load Model & Vectorizer
# ------------------------------
model = pickle.load(open("spam_model.pkl", "rb"))
tfidf = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

# ------------------------------
# Custom CSS
# ------------------------------
st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

.title{
    text-align:center;
    color:#0F62FE;
    font-size:42px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}

.result{
    padding:20px;
    border-radius:10px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}

.stButton>button{
    width:100%;
    background:#0F62FE;
    color:white;
    border:none;
    border-radius:10px;
    height:50px;
    font-size:20px;
}

.stButton>button:hover{
    background:#084CDF;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------
# Title
# ------------------------------
st.markdown("<div class='title'>📩 Spam Message Detector</div>", unsafe_allow_html=True)

st.markdown(
"<div class='subtitle'>Detect whether an SMS is <b>Spam</b> or <b>Ham (Not Spam)</b> using Machine Learning.</div>",
unsafe_allow_html=True)

st.write("")
st.write("")

# ------------------------------
# Input
# ------------------------------
message = st.text_area(
    "✍ Enter your SMS Message",
    height=180,
    placeholder="Type your message here..."
)

# ------------------------------
# Prediction
# ------------------------------
if st.button("🔍 Predict"):

    if message.strip() == "":
        st.warning("Please enter a message.")
    else:

        vector = tfidf.transform([message])

        prediction = model.predict(vector)[0]

        if prediction == 1:
            st.markdown("""
            <div class='result' style='background:#ffdddd;color:#b30000'>
            🚨 SPAM MESSAGE
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div class='result' style='background:#ddffdd;color:#006400'>
            ✅ NOT SPAM (HAM)
            </div>
            """, unsafe_allow_html=True)

# ------------------------------
# Footer
# ------------------------------
st.write("")
st.markdown("---")
st.markdown(
"""
<center>
Made with ❤️ using <b>Python</b>, <b>Scikit-Learn</b>, <b>TF-IDF</b> & <b>Streamlit</b>
</center>
""",
unsafe_allow_html=True
)