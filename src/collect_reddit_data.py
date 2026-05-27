import argparse
import os
import pandas as pd
import snscrape.modules.reddit as reddit


def scrape_reddit_posts(query: str, limit: int, output_path: str) -> None:
    """
    Scrape Reddit posts for a given search query using snscrape.
    Saves the results as a CSV in the specified output_path.
    """
    print(f"Scraping up to {limit} posts for query: '{query}'")

    posts = []
    scraper = reddit.RedditSearchScraper(query)

    for i, post in enumerate(scraper.get_items()):
        posts.append({
            "date": post.date,
            "title": post.title,
            "text": post.selftext,
            "subreddit": post.subreddit,
            "url": post.url
        })
        if i + 1 >= limit:
            break

    if not posts:
        print("No posts found. Try a different query.")
        return

    df = pd.DataFrame(posts)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Saved {len(df)} posts to {output_path}")
    print(df.head())


def parse_args():
    parser = argparse.ArgumentParser(description="Scrape Reddit posts using snscrape.")
    parser.add_argument("--query", type=str, required=True, help="Search query, e.g. 'Tesla stock'")
    parser.add_argument("--limit", type=int, default=200, help="Number of posts to scrape (default: 200)")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    # Make filename safe (replace spaces with underscores)
    file_name = args.query.replace(" ", "_").lower() + ".csv"
    output_path = os.path.join("data", "raw", file_name)

    scrape_reddit_posts(query=args.query, limit=args.limit, output_path=output_path)