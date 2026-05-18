import pandas as pd
import json


def load_posts(filepath: str) -> pd.DataFrame:
    """Load posts from a JSON file into a DataFrame."""
    with open(filepath) as f:
        posts = json.load(f)
    df = pd.DataFrame(posts)
    df["created_at"] = pd.to_datetime(df["created_utc"], unit="s")
    df["hour"] = df["created_at"].dt.hour
    df["weekday"] = df["created_at"].dt.day_name()
    df["title_length"] = df["title"].str.len()
    return df


def score_by_hour(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("hour")["score"].mean().reset_index()


def score_by_weekday(df: pd.DataFrame) -> pd.DataFrame:
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    result = (
        df.groupby("weekday")["score"]
        .mean()
        .reindex(order)
        .fillna(0)       # fehlende Wochentage mit 0 füllen statt NaN
        .reset_index()
    )
    return result


def score_by_post_type(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("post_type")["score"].mean().reset_index()


def score_by_flair(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.dropna(subset=["flair"])          # NaN-Flairs direkt hier entfernen
        .groupby("flair")["score"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )


def title_length_vs_score(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()                           # Copy-on-Write: explizite Kopie in pandas 3.0
    df["length_bucket"] = pd.cut(df["title_length"], bins=5)
    return df.groupby("length_bucket", observed=True)["score"].mean().reset_index()