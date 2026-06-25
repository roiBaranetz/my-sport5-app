import urllib.request
from bs4 import BeautifulSoup
import streamlit as st

# הגדרות עיצוב (CSS) מתקדמות לחווית קריאה מושלמת בנייד
st.markdown(
    """
    <style>
    /* הגדרת כיוון כללי לעברית */
    .stApp {
        direction: RTL;
        text-align: right;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    /* עיצוב קופסת הכתבה */
    .article-box {
        background-color: #ffffff;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        border-right: 4px solid #1e88e5; /* פס כחול בצד הכתבה */
    }
    /* עיצוב הקישור */
    a {
        text-decoration: none;
        color: #2c3e50;
        font-size: 18px;
        font-weight: 600;
        line-height: 1.4;
        display: block;
    }
    a:hover {
        color: #1e88e5;
    }
    /* הסתרת כפתורים מיותרים של סטרימליט לחוויה נקייה */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⚽ ספורט 5 - הכתבות החמות")
st.write("25 המבזקים האחרונים – נקי, מהיר ובלי משקל עודף.")


@st.cache_data(ttl=120)  # רענון אוטומטי בתוך האפליקציה כל שתי דקות
def get_top_headlines(limit=25):
    try:
        url = "https://www.sport5.co.il/"
        req = urllib.request.Request(
            url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        )

        with urllib.request.urlopen(req, timeout=5) as response:
            html = response.read()

        soup = BeautifulSoup(html, "html.parser")
        articles = []

        for link in soup.find_all("a", href=True):
            href = link["href"]
            title = link.get_text(strip=True)

            if "articles.aspx" in href and title and len(title) > 15:
                full_url = href if href.startswith("http") else f"https://www.sport5.co.il/{href}"

                if not any(a["link"] == full_url for a in articles):
                    articles.append({"title": title, "link": full_url})

                # ברגע שהגענו למכסה שביקשנו (למשל 25), נעצור את הלולאה מיד
                if len(articles) >= limit:
                    break

        return articles
    except Exception as e:
        st.error(f"שגיאה בעדכון הכתבות: {e}")
        return None


# כפתור רענון
if st.button("🔄 עדכן עכשיו"):
    st.cache_data.clear()
    st.rerun()

# קריאה ל-25 הכתבות האחרונות
articles = get_top_headlines(limit=25)

if articles:
    for i, art in enumerate(articles, 1):
        st.markdown(
            f"""
            <div class="article-box">
                <a href="{art['link']}" target="_blank">{i}. {art['title']}</a>
            </div>
            """,
            unsafe_allow_html=True,
        )
elif articles is not None:
    st.info("לא נמצאו כתבות כרגע. נסה לרענן.")