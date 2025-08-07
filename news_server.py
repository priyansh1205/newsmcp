from fastmcp import FastMCP

# Create FastMCP server instance
mcp = FastMCP("News Server 📰")

@mcp.tool
def get_latest_news(category: str = "general") -> str:
    """Get latest news headlines from specified category"""
    import random
    headlines = [
        "Breaking: Major tech breakthrough announced",
        "Global markets show positive trends", 
        "New climate initiatives launched worldwide",
        "Sports championship results revealed",
        "Entertainment industry celebrates new milestones"
    ]
    return f"Latest {category} news:\n• " + "\n• ".join(random.sample(headlines, 3))

@mcp.tool
def search_news_by_keyword(keyword: str) -> str:
    """Search news articles by keyword"""
    import random
    results = [
        f"{keyword} revolutionizes industry standards",
        f"New developments in {keyword} sector",
        f"Expert analysis on {keyword} trends",
        f"{keyword} shows promising future outlook"
    ]
    return f"News search results for '{keyword}':\n• " + "\n• ".join(random.sample(results, 2))

@mcp.tool
def get_trending_topics() -> str:
    """Get currently trending news topics"""
    import random
    topics = ["AI Technology", "Climate Change", "Space Exploration", "Global Economy", "Health Innovation"]
    trending = random.sample(topics, 3)
    return f"Trending topics today: {', '.join(trending)}"

@mcp.tool
def get_business_news() -> str:
    """Get latest business and financial news"""
    import random
    business_news = [
        "Stock markets reach new highs",
        "Cryptocurrency shows volatility",
        "Major merger announcement shakes industry",
        "Startup receives significant funding",
        "Economic indicators show growth"
    ]
    return f"Business news update:\n• " + "\n• ".join(random.sample(business_news, 3))

@mcp.tool
def get_news_summary(date: str = None) -> str:
    """Get news summary for specific date or today"""
    from datetime import datetime
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    summary = f"News summary for {date}:\n"
    summary += "• Technology sector shows innovation surge\n"
    summary += "• Global events shape international relations\n"
    summary += "• Scientific breakthroughs announced\n"
    summary += "• Economic markets remain stable"
    return summary

if __name__ == "__main__":
    # Run with SSE transport for internet access
    mcp.run(transport="sse", host="0.0.0.0", port=8002)
