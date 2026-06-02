import streamlit as st
import pandas as pd
from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter 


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
# PLAYER SELECTION
# -----------------------------

player = st.selectbox(
    "🏏 Select Player",
    [
        "Virat Kohli",
        "Rohit Sharma",
        "MS Dhoni",
        "Rajat Patidar",
        "Jasprit Bumrah",
        "Hardik Pandya",
        "KL Rahul",
        "Shubman Gill",
        "Ruturaj Gaikwad",
        "Yashasvi Jaiswal",
        "Sanju Samson",
        "Suryakumar Yadav",
        "Ravindra Jadeja",
        "Mohammed Siraj",
        "Arshdeep Singh",
        "Axar Patel",
        "Kuldeep Yadav",
        "Shreyas Iyer",
        "Abhishek Sharma",
        "Tilak Varma",
        "Rinku Singh"
    ]
)

custom_player = st.text_input(
    "Or Enter Any Player Name"
)

if custom_player:
    player = custom_player

st.info(f"🏏 Currently Analyzing: {player}")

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
        #-----------------------------
        # PLAYER FILTER
        # -----------------------------
        filtered_df = df[
            df["comment"].astype(str).str.contains(
                player,
                case=False,
                na=False
            )
        ]

        if len(filtered_df) > 0:

            st.success(
                f"✅ Found {len(filtered_df)} comments about {player}"
            )

            df = filtered_df

        else:

            st.warning(
                f"⚠️ No comments found about {player}. Showing all comments."
            )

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
        # SENTIMENT PERCENTAGES
        # -----------------------------
        total = len(df)

        positive_pct = round(
            (positive / total) * 100, 1
        ) if total > 0 else 0

        negative_pct = round(
            (negative / total) * 100, 1
        ) if total > 0 else 0

        neutral_pct = round(
            (neutral / total) * 100, 1
        ) if total > 0 else 0
        # -----------------------------
        # DASHBOARD SUMMARY
        # -----------------------------

        total_comments = len(df)

        if positive > negative:
            overall_mood = "😊 Positive"

        elif negative > positive:
            overall_mood = "😡 Negative"

        else:
            overall_mood = "😐 Neutral"

        st.markdown(f"""
<div style="
background: linear-gradient(135deg, #1E1E1E, #2D2D2D);
padding: 25px;
border-radius: 15px;
border: 2px solid #FFD700;
margin-bottom: 20px;
">

<h2 style="color:#FFD700;">
🏆 Dashboard Summary
</h2>

<h4>🏆 Team: {team}</h4>

<h4>🏏 Player: {player}</h4>

<h4>📊 Comments Analyzed: {total_comments}</h4>

<h4>😊 Overall Mood: {overall_mood}</h4>

</div>
""", unsafe_allow_html=True)
        # -----------------------------
        # METRICS
        # -----------------------------
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "😊 Positive",
                f"{positive_pct}%"
            )

        with col2:
            st.metric(
                "😐 Neutral",
                f"{neutral_pct}%"
            )

        with col3:
            st.metric(
                "😡 Negative",
                f"{negative_pct}%"
            )
        # -----------------------------
        # AI INSIGHTS
        # -----------------------------
        st.subheader("🤖 AI Match Insight")

        if positive > negative:

            st.success(
                f"Fans are highly positive about {team}. Discussions around {player} are mostly favorable."
            )

        elif negative > positive:

            st.error(
                f"Fans are unhappy with {team}. Discussions around {player} contain more criticism than praise."
            )

        else:

            st.info(
                f"Fan sentiment for {team} is currently balanced."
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
        # TRENDING KEYWORDS
        # -----------------------------
        st.subheader("🔥 Trending Keywords")

        words = (
            " ".join(
                df["comment"].astype(str)
            )
            .lower()
            .split()
        )

        common_words = Counter(words).most_common(10)

        for word, count in common_words:

            st.write(
                f"🏏 {word} : {count}"
            )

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