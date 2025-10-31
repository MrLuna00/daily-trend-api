# app.py
# 🌍 GLOBAL TREND TRACKER
# Fetches trending data from multiple platforms (Google, Reddit, News, Twitter/X placeholder)
# Countries: US, GB, CA, AU, DE

import requests

# ---------- GOOGLE TRENDS ----------
def get_google_trends(country_code):
    print(f"\n🔍 Google Trends for {country_code}")
    url = f"https://trends.google.com/trends/api/dailytrends?hl=en-US&geo={country_code}&ns=15"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            text_data = response.text
            if "title" in text_data:
                print("✅ Google trend data fetched.")
                snippet = text_data[text_data.find("title") : text_data.find("title") + 400]
                print(snippet[:400])
            else:
                print("⚠️ No Google trend data found.")
        else:
            print("❌ Google API error:", response.status_code)
    except Exception as e:
        print("⚠️ Google Trend error:", e)


# ---------- REDDIT TRENDS ----------
def get_reddit_trends():
    print("\n👽 Reddit Hot Topics (Global)")
    url = "https://www.reddit.com/r/trendingsubreddits/hot.json?limit=5"
    headers = {"User-Agent": "trend-tracker-bot"}
    try:
        res = requests.get(url, headers=headers)
        if res.status_code == 200:
            data = res.json()
            for post in data["data"]["children"]:
                print("🔥", post["data"]["title"])
        else:
            print("❌ Reddit fetch failed:", res.status_code)
    except Exception as e:
        print("⚠️ Reddit error:", e)


# ---------- NEWS HEADLINES ----------
def get_news(country):
    print(f"\n🗞️ Top News Headlines for {country}")
    try:
        url = f"https://newsdata.io/api/1/news?country={country.lower()}&language=en"
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            if "results" in data:
                for i, article in enumerate(data["results"][:5]):
                    print(f"{i+1}. {article['title']}")
            else:
                print("⚠️ No news found.")
        else:
            print("❌ News API error:", res.status_code)
    except Exception as e:
        print("⚠️ News fetch error:", e)


# ---------- TWITTER / X PLACEHOLDER ----------
def get_twitter_placeholder():
    print("\n🐦 Twitter/X Trends (Demo Only)")
    print("⚙️ Twitter API requires authentication. Placeholder:")
    fake_trends = ["#MotivationMonday", "#CryptoNews", "#AI", "#YouTubeGrowth", "#PassiveIncome"]
    for trend in fake_trends:
        print("🔥", trend)


# ---------- MAIN APP ----------
def main():
    print("🚀 GLOBAL TREND TRACKER IS RUNNING 🚀")

    countries = ["US", "GB", "CA", "AU", "DE"]

    for c in countries:
        get_google_trends(c)
        get_news(c)

    get_reddit_trends()
    get_twitter_placeholder()

    print("\n✅ All Trend Sources Checked Successfully.")


if __name__ == "__main__":
    main()
