from youtube_api import search_videos
from transcript import get_transcript

videos = search_videos("iPhone 17 review MKBHD", max_results=1)

print(videos[0]["title"])

text = get_transcript(videos[0]["videoId"])

print("\nTranscript Preview:\n")
print(text[:1000])