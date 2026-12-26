from  ytmusicapi import YTMusic
import mpv, locale

yt = YTMusic()
song = yt.search(input("Search: "), filter="songs")[0]
print(f"Playing: {song['title']} - {song['artists'][0]['name']}")

locale.setlocale(locale.LC_NUMERIC, "C")
player = mpv.MPV(video=False, ytdl=True)
player.play(f"https://www.youtube.com/watch?v={song['videoId']}")
player.wait_for_playback()

