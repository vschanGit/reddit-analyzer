import praw
import json
import os
from datetime import datetime
from dotenv import load_dotenv
import prawcore

load_dotenv()

reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    user_agent=os.getenv("REDDIT_USER_AGENT"),
    read_only=True,
)

def fetch_posts(subreddit_name: str, limit: int = 500) -> list[dict]:
    """Fetch hot posts from a subreddit. Read-only."""
    posts = []

    try:
        subreddit = reddit.subreddit(subreddit_name)
        for post in subreddit.hot(limit=limit):
            posts.append({
                "id": post.id,
                "title": post.title,
                "score": post.score,
                "upvote_ratio": post.upvote_ratio,
                "num_comments": post.num_comments,
                "created_utc": post.created_utc,
                "post_type": "text" if post.is_self else "link",
                "flair": post.link_flair_text,
            })
    except prawcore.exceptions.NotFound:
        print(f"Subreddit r/{subreddit_name} not found.")
    except prawcore.exceptions.Forbidden:
        print(f"Subreddit r/{subreddit_name} is private or banned.")
    except prawcore.exceptions.ResponseException as e:
        print(f"Reddit API error: {e}")

    return posts


def save_posts(posts: list[dict], subreddit_name: str) -> str:
    """Save fetched posts to a JSON file in data/."""
    if not posts:
        print("No posts to save.")
        return ""
    os.makedirs("data", exist_ok=True)
    filename = f"data/{subreddit_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, "w") as f:
        json.dump(posts, f, indent=2)
    print(f"Saved {len(posts)} posts to {filename}")
    return filename


if __name__ == "__main__":
    subreddit = input("Subreddit name: ")
    limit = int(input("How many posts? (max 500): "))
    posts = fetch_posts(subreddit, limit)
    save_posts(posts, subreddit)