from youtube_api import search_videos, get_comments

videos = search_videos("iPhone 17")

print("=" * 60)
print("TOP VIDEO")
print("=" * 60)

print(videos[0]["title"])
print()

comments = get_comments(videos[0]["videoId"])

print("=" * 60)
print("COMMENTS")
print("=" * 60)

for i, comment in enumerate(comments, start=1):
    print(f"{i}. {comment}")