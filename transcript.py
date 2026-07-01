from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):
    try:
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)

        print("Transcript fetched successfully")

        return " ".join([line.text for line in transcript])

    except Exception as e:
        print("Transcript Error:", e)
        return ""