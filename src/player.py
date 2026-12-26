'''
    Project: Youtube Music Player
    Description:
        Player class gives the functions of the Music Player
    Author: dontfixyourpc
    Version: 0.1
    Date: 26/12/2026
'''
from yt_dlp_ejs import yt
from  ytmusicapi import YTMusic
import mpv, locale

class Player:
    def __init__(self):
        self.name = "Youtube Music Player"
        #set locale for the german keyboard
        self.locale = locale.setlocale(locale.LC_NUMERIC, "C")
        #define Player
        self.yt = YTMusic()
        self.player = mpv.MPV(video=False, ytdl=True)

    def playSong(self, url):
        if(url != None):
            self.player.play(url)
            self.player.wait_for_playback()

    def stopSong(self):
        self.player.stop()

    def searchSong(self, songName):
        song = yt.search(songName, filter="songs")[0]
        return song

    def getSongID(self,song):
        return song["videoId"]

    def buildURL(self, songID):
        return f"https://www.youtube.com/watch?v={songID}"
