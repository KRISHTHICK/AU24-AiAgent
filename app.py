import streamlit as st
from agent import NewsAgent

st.set_page_config(page_title="AI News Summarizer Agent", layout="wide")

agent = NewsAgent()

st.title("📰 AI News Summarizer Agent")

option = st.radio("Choose input type:", ["Paste URL", "Paste Text"])

article_text = ""

if option == "Paste URL":
    url = st.text_input("Enter News URL:")
    if st.button("Fetch Article"):
        with st.spinner("Fetching article..."):
            article_text = agent.fetch_article(url)
            st.text_area("Fetched Article", article_text, height=200)
else:
    article_text = st.text_area("Paste news text here:", height=200)

if st.button("Summarize"):
    if article_text.strip():
        with st.spinner("Summarizing..."):
            summary = agent.summarize(article_text)
            st.subheader("📝 Summary")
            st.write(summary)
    else:
        st.warning("Please provide article text or a valid URL.")
