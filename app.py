import streamlit as st
from transformers import pipeline
import pandas as pd
import urllib.parse

# Page configuration
st.set_page_config(
    page_title="TruthGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Title
st.title("🛡️ TruthGuard AI")
st.subheader("AI-Powered Tool for Combating Misinformation")

st.write("""
Paste a suspicious message, news article, or viral content.
The AI will analyze the text and estimate its credibility.
""")

# Load Fake News Detection Model
@st.cache_resource
def load_model():
    model = pipeline(
        "text-classification",
        model="hamzab/roberta-fake-news-classification"
    )
    return model

classifier = load_model()

# Sidebar Education
st.sidebar.title("📚 Learn to Identify Fake News")

st.sidebar.write("""
**Tips to identify misinformation**

• Check the original source  
• Verify with trusted news outlets  
• Look for sensational language  
• Cross-check with fact-check websites  
• Avoid sharing without verification
""")

st.sidebar.markdown("### Trusted Fact Check Websites")

st.sidebar.markdown("""
- https://toolbox.google.com/factcheck  
- https://pib.gov.in/factcheck.aspx  
- https://www.snopes.com  
""")

# User Input
st.header("Analyze Content")

text = st.text_area(
    "Paste news text or viral message",
    height=200
)

analyze = st.button("Analyze")

# Analysis
if analyze:

    if text.strip() == "":
        st.warning("Please enter some text to analyze.")
    else:

        with st.spinner("AI analyzing content..."):

            result = classifier(text)[0]

            label = result["label"]
            score = result["score"]

            if label == "FAKE":
                credibility = (1 - score) * 100
            else:
                credibility = score * 100

        credibility = round(credibility, 2)

        st.subheader("🔍 AI Analysis Result")

        st.write(f"### Credibility Score: {credibility}%")

        st.progress(int(credibility))

        if credibility < 40:
            st.error("⚠ High probability of misinformation")

        elif credibility < 70:
            st.warning("⚠ Content may be misleading")

        else:
            st.success("✅ Content appears reliable")

        # Suspicious Keyword Detection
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

        found_words = []

        for word in suspicious_words:
            if word in text.lower():
                found_words.append(word)

        if found_words:
            st.warning("Manipulative keywords detected:")
            st.write(found_words)
        else:
            st.success("No suspicious keywords detected")

        # Visualization
        st.subheader("📊 Credibility Visualization")

        df = pd.DataFrame({
            "Category": ["Credible", "Suspicious"],
            "Score": [credibility, 100 - credibility]
        })

        st.bar_chart(df.set_index("Category"))

        # Fact Check Search
        st.subheader("🔎 Verify This News")

        search_query = urllib.parse.quote(text)

        st.markdown(
            f"[Search this claim on Google](https://www.google.com/search?q={search_query})"
        )

        st.markdown(
            f"[Google Fact Check Explorer](https://toolbox.google.com/factcheck/explorer/search?q={search_query})"
        )

        # Educational Section
        st.subheader("📚 How to Identify Fake News")

        st.write("""
Before sharing any information online:

1. Check if the news appears on trusted media websites.
2. Verify the claim using fact-check websites.
3. Look for the publication date and original context.
4. Avoid messages that create panic or urgency.
5. Confirm information from multiple reliable sources.
""")

# Footer
st.markdown("---")
st.caption("Hackathon Prototype – AI Powered Misinformation Detection Tool")