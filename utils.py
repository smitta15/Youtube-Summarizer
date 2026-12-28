from urllib.parse import urlparse,parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
def get_video_id(url):
    parsed=urlparse(url)
    if parsed.hostname in ['www.youtube.com','youtube.com']:
        return parse_qs(parsed.query)['v'][0]
    elif parsed.hostname=='youtu.be':
        return parsed.path[1:]
    return None
def get_transcript(video_id):
    api=YouTubeTranscriptApi()
    transcript=api.fetch(video_id)
    text=" ".join(entry.text for entry in transcript)
    return text