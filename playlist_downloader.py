# yt_playlist_downloader.py

import pytube
import os

def download_video(video, download_path):
    """
    Download a single video from the playlist.
    
    :param video: pytube.YouTube object
    :param download_path: Path to save the downloaded video
    """
    video.streams.get_highest_resolution().download(download_path)

def download_playlist(playlist_url, download_path):
    """
    Download all videos from a YouTube playlist.
    
    :param playlist_url: URL of the YouTube playlist
    :param download_path: Path to save the downloaded videos
    """
    playlist = pytube.Playlist(playlist_url)
    print(f'Downloading playlist: {playlist.title}')
    for video in playlist.videos:
        print(f'Downloading: {video.title}')
        download_video(video, download_path)

if __name__ == "__main__":
    playlist_url = 'https://youtube.com/playlist?list=PL_cUvD4qzbkyZ_Q_P7W70rID0JkQ8rqic&si=zntHV9tyc9mDcbQK'
    download_path = 'C:/Users/HP/Documents/Python/TubePal'
    if not os.path.exists(download_path):
        os.makedirs(download_path)
    download_playlist(playlist_url, download_path)
    print("Download completed!")
