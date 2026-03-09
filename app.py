import streamlit as st
from transformers import pipeline
import pandas as pd
import urllib.parse
import textblob

# Page setup
st.set_page_config(
    page_title="TruthGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ TruthGuard AI")
st.subheader("Next-Gen AI Platform for Detecting Misinformation")

st.write("""
TruthGuard AI analyzes suspicious news, viral messages, and social media posts
to detect misinformation and educate users about trustworthy content.
""")

# Load AI models
@st.cache_resource
def load_models():
    classifier = pipeline(
        "text-classification",
        model="distilbert-base-uncased"
    )
    sentiment = pipeline("sentiment-analysis")
    return classifier, sentiment

classifier, sentiment_model = load_models()

# Sidebar education
st.sidebar.title("📚 Learn Digital Literacy")

st.sidebar.write("""
Fake news spreads rapidly online. Follow these tips:

• Check credible sources  
• Avoid emotional headlines  
• Verify using fact-check websites  
• Look for evidence and references
""")

# Input
st.header("🔍 Analyze Content")

text = st.text_area(
    "Paste suspicious news or viral message",
    height=200
)

analyze = st.button("Analyze Content")

if analyze:

    if text.strip() == "":
        st.warning("Please enter text to analyze.")
    else:

        with st.spinner("AI analyzing..."):

            result = classifier(text)[0]
            sentiment = sentiment_model(text)[0]

            credibility = round(result["score"] * 100, 2)

        st.subheader("📊 Credibility Score")

        st.progress(int(credibility))
        st.write(f"### {credibility}%")

        if credibility < 40:
            st.error("⚠ High probability of misinformation")
        elif credibility < 70:
            st.warning("⚠ Content may be misleading")
        else:
            st.success("✅ Content appears relatively reliable")

        # Manipulation detection
        st.subheader("🧠 Emotional Manipulation Detection")

        emotion = sentiment["label"]
        emotion_score = round(sentiment["score"] * 100, 2)

        st.write(f"Detected tone: **{emotion}** ({emotion_score}%)")

        if emotion == "NEGATIVE":
            st.warning("Content may use emotional manipulation to influence readers.")

        # Suspicious keywords
        st.subheader("⚠ Suspicious Language Detection")

        suspicious_words = [
            "shocking",
            "secret",
            "miracle cure",
            "government hiding",
            "100% guaranteed",
            "viral message",
            "share immediately",
            "breaking"
        ]

        found = [w for w in suspicious_words if w in text.lower()]

        if found:
            st.warning("Potential manipulation keywords detected:")
            st.write(found)
        else:
            st.success("No suspicious keywords detected")

        # Source credibility checker
        st.subheader("🌐 Source Credibility Analyzer")

        trusted_sources = [
            "bbc",
            "reuters",
            "who",
            "government",
            "official"
        ]

        detected_sources = [s for s in trusted_sources if s in text.lower()]

        if detected_sources:
            st.success("Trusted source references detected")
        else:
            st.warning("No well-known trusted sources detected in this content")

        # Visualization
        st.subheader("📈 Credibility Visualization")

        df = pd.DataFrame({
            "Category": ["Credible", "Risk"],
            "Score": [credibility, 100 - credibility]
        })

        st.bar_chart(df.set_index("Category"))

        # AI Fact Check Assistant
        st.subheader("🤖 AI Fact Check Assistant")

        query = urllib.parse.quote(text)

        st.markdown(f"[🔎 Search this claim on Google](https://www.google.com/search?q={query})")

        st.markdown(f"[📰 Search on Google News](https://news.google.com/search?q={query})")

        st.markdown(f"[✔ Check on Google Fact Check Explorer](https://toolbox.google.com/factcheck/explorer/search?q={query})")

# Awareness quiz
st.markdown("---")

st.subheader("🧠 Fake News Awareness Challenge")

quiz = st.radio(
    "Which sign usually indicates fake news?",
    [
        "Official news agency report",
        "Headline asking you to share immediately",
        "Government press release",
        "Peer-reviewed research"
    ]
)

if st.button("Submit Answer"):
    if quiz == "Headline asking you to share immediately":
        st.success("Correct! Urgent sharing requests are common in misinformation.")
    else:
        st.error("Incorrect. Fake news often uses sensational headlines.")

# Footer
st.markdown("---")
st.caption("TruthGuard AI | Hackathon Prototype | Combating Digital Misinformation")