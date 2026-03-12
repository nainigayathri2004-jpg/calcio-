import streamlit as st
import requests

st.title("TOP NEWS - USA")

url = "https://api.worldnewsapi.com/top-news?source-country={country}&language={language}&api-key=78ba0a3f03364ea5bf69bbaf0c915098"

if st.button("Load News"):

    res = requests.get(url)

    if res.status_code == 200:

        data = res.json()

        news_clusters = data.get("top_news", [])

        for cluster in news_clusters:

            articles = cluster.get("news", [])

            for article in articles:
                st.subheader(article.get("title"))
                st.write(article.get("text"))
                st.write(article.get("url"))
                st.write("---")

    else:
        st.error("Failed to load news")