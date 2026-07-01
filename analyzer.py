from youtube_api import search_videos
from comments import get_comments
from sentiment import analyze_sentiment
from aspects import extract_aspects



def analyze_product(product_name):

    videos = search_videos(product_name + " English", max_results=8)

    results = []

    # Use dynamic aspect aggregation so the analyzer works for all product types
    aspect_scores = {}

    total_positive = 0
    total_negative = 0

    for video in videos:

        print(f"\nAnalyzing: {video['title']}")

        try:
            comments = get_comments(video["videoId"])

            if len(comments) == 0:
                print("No comments found.")
                continue

            positive = 0
            negative = 0

            for comment in comments:

                sentiment = analyze_sentiment(comment)
                detected_aspects = extract_aspects(comment, product_name)

                if sentiment["label"] == "POSITIVE":
                    positive += 1
                    total_positive += 1
                else:
                    negative += 1
                    total_negative += 1

                for aspect in detected_aspects:
                    # initialize counters for any discovered aspect
                    if aspect not in aspect_scores:
                        aspect_scores[aspect] = {"positive": 0, "negative": 0}

                    if sentiment["label"] == "POSITIVE":
                        aspect_scores[aspect]["positive"] += 1
                    else:
                        aspect_scores[aspect]["negative"] += 1

            results.append({
                "title": video["title"],
                "positive": positive,
                "negative": negative
            })

        except Exception as e:
            print("Error:", e)

    if total_positive + total_negative == 0:
        reputation = 0
    else:
        reputation = round(
            (total_positive / (total_positive + total_negative)) * 100,
            2
        )

    # AI Recommendation
    if reputation >= 80:
        summary = (
            f"The overall public opinion about {product_name} is highly positive. "
            "Most users praised the product and strongly recommended it."
        )

    elif reputation >= 60:
        summary = (
            f"{product_name} has received mostly positive reviews. "
            "Users appreciated several features, although a few drawbacks were mentioned."
        )

    elif reputation >= 40:
        summary = (
            f"{product_name} has mixed reviews. "
            "Customers highlighted both strengths and weaknesses before recommending it."
        )

    else:
        summary = (
            f"{product_name} received mostly negative feedback. "
            "Many users reported issues and advised caution before purchasing."
        )

    return {
        "results": results,
        "positive": total_positive,
        "negative": total_negative,
        "reputation": reputation,
        "aspects": aspect_scores,
        "summary": summary
    }