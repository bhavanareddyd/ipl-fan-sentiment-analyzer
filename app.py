import streamlit as st
import pandas as pd
from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="IPL Fan Sentiment Analyzer",
    page_icon="🏏",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: white;
}

[data-testid="stMetricValue"] {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# TITLE
# -----------------------------
st.markdown("""
<h1 style='text-align:center;color:#FFD700;'>
🏏 IPL Fan Sentiment Analyzer
</h1>

<h4 style='text-align:center;color:gray;'>
Analyze IPL Fan Reactions Using AI & NLP
</h4>
""", unsafe_allow_html=True)

st.write(
    "Upload IPL fan comments and discover audience sentiment."
)

# -----------------------------
# TEAM SELECTION
# -----------------------------
team = st.selectbox(
    "🏏 Select IPL Team",
    [
        "RCB",
        "CSK",
        "MI",
        "KKR",
        "SRH",
        "RR",
        "DC",
        "PBKS",
        "LSG",
        "GT"
    ]
)

team_logos = {
    "RCB": "🔴",
    "CSK": "🟡",
    "MI": "🔵",
    "KKR": "🟣",
    "SRH": "🟠",
    "RR": "💗",
    "DC": "🔷",
    "PBKS": "❤️",
    "LSG": "💙",
    "GT": "⚫"
}

st.markdown(
    f"""
    <h2 style='text-align:center;'>
    {team_logos[team]} {team} Fan Sentiment Dashboard
    </h2>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader(
    "📂 Upload CSV File",
    type=["csv"]
)

# -----------------------------
# SENTIMENT FUNCTION
# -----------------------------
def get_sentiment(comment):

    polarity = TextBlob(
        str(comment)
    ).sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"

# -----------------------------
# NO FILE UPLOADED
# -----------------------------
if uploaded_file is None:

    st.info("""
    👆 Upload a CSV file to begin.

    Required format:

    comment
    Virat Kohli is amazing
    RCB played badly today
    Rajat Patidar is underrated
    """)

# -----------------------------
# FILE PROCESSING
# -----------------------------
else:

    try:

        df = pd.read_csv(uploaded_file)

        if "comment" not in df.columns:

            st.error("""
            ❌ CSV must contain a column named:

            comment

            Example:

            comment
            Virat Kohli is amazing
            RCB played badly today
            """)

            st.stop()

        st.success("✅ File Uploaded Successfully")

        # -----------------------------
        # SENTIMENT ANALYSIS
        # -----------------------------
        df["Sentiment"] = df["comment"].apply(
            get_sentiment
        )

        st.subheader("📄 Uploaded Data")

        st.dataframe(df)

        # -----------------------------
        # COUNTS
        # -----------------------------
        positive = len(
            df[df["Sentiment"] == "Positive"]
        )

        negative = len(
            df[df["Sentiment"] == "Negative"]
        )

        neutral = len(
            df[df["Sentiment"] == "Neutral"]
        )

        # -----------------------------
        # METRICS
        # -----------------------------
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "😊 Positive",
                positive
            )

        with col2:
            st.metric(
                "😐 Neutral",
                neutral
            )

        with col3:
            st.metric(
                "😡 Negative",
                negative
            )

        # -----------------------------
        # CHARTS
        # -----------------------------
        sentiment_counts = (
            df["Sentiment"]
            .value_counts()
        )

        chart1, chart2 = st.columns(2)

        with chart1:

            st.subheader(
                "🥧 Sentiment Distribution"
            )

            fig1, ax1 = plt.subplots()

            ax1.pie(
                sentiment_counts,
                labels=sentiment_counts.index,
                autopct="%1.1f%%"
            )

            st.pyplot(fig1)

        with chart2:

            st.subheader(
                "📊 Sentiment Count"
            )

            fig2, ax2 = plt.subplots()

            sentiment_counts.plot(
                kind="bar",
                ax=ax2
            )

            ax2.set_xlabel(
                "Sentiment"
            )

            ax2.set_ylabel(
                "Count"
            )

            st.pyplot(fig2)

        # -----------------------------
        # WORD CLOUD
        # -----------------------------
        st.subheader(
            "☁️ Word Cloud"
        )

        text = " ".join(
            df["comment"]
            .astype(str)
        )

        wordcloud = WordCloud(
            width=1000,
            height=500,
            background_color="white"
        ).generate(text)

        fig3, ax3 = plt.subplots(
            figsize=(10, 5)
        )

        ax3.imshow(
            wordcloud,
            interpolation="bilinear"
        )

        ax3.axis("off")

        st.pyplot(fig3)

        # -----------------------------
        # TOP COMMENTS
        # -----------------------------
        st.subheader(
            "🔥 Positive Comments"
        )

        positive_comments = df[
            df["Sentiment"] == "Positive"
        ]["comment"]

        for comment in positive_comments.head(5):

            st.success(comment)

        st.subheader(
            "⚠️ Negative Comments"
        )

        negative_comments = df[
            df["Sentiment"] == "Negative"
        ]["comment"]

        for comment in negative_comments.head(5):

            st.error(comment)

        # -----------------------------
        # DOWNLOAD
        # -----------------------------
        csv = df.to_csv(
            index=False
        )

        st.download_button(
            label="📥 Download Results",
            data=csv,
            file_name="ipl_sentiment_results.csv",
            mime="text/csv"
        )

    except Exception as e:

        st.error(
            f"❌ Error: {e}"
        )