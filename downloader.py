#!/usr/bin/env python3
import sys
import os
from yt_dlp import YoutubeDL

DOWNLOAD_DIR = "downloads"

def download_fb_video(url):
    # Ensure download directory exists
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    # Configure download path and naming format
    # '%(title)s.%(ext)s' saves it as the actual video title from FB
    ydl_opts = {
        'format': 'best',
        'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
        'quiet': False,
        'no_warnings': True,
    }

    print(f"\n[*] Processing URL: {url}")
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("[+] Download completed successfully!\n")
    except Exception as e:
        print(f"[-] An error occurred: {e}\n")

def main():
    print("=" * 50)
    print("  Facebook Video Downloader Engine (CLI Tool)")
    print("  Paste your link and hit Enter. Press Ctrl+C to exit.")
    print("=" * 50)

    while True:
        try:
            # Interactive prompt where you just paste the link
            video_url = input("🔗 Paste Facebook Video/Reel Link: ").strip()
            
            if not video_url:
                continue
                
            download_fb_video(video_url)
            
        except KeyboardInterrupt:
            print("\n[-] Exiting program. Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()