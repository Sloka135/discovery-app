import pandas as pd

def recommend_events(df, category):
    if category == "All":
        return df.head(5)
    
    return df[df["category"] == category].head(5)
