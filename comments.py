from youtube_api import youtube


def get_comments(video_id, max_comments=100):

    comments = []

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=min(max_comments, 100),
        textFormat="plainText",
        order="relevance"
    )

    response = request.execute()

    for item in response["items"]:

        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]

        comments.append(comment)

    return comments