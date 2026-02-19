import argparse
import yt_dlp

def download_yt(url, template, is_audio):
    ydl_opts = {
        'outtmpl' : template,
        "cookiefile": "cookies.txt",
    }
    if is_audio:
        ydl_opts["format"] = 'bestaudio'
        ydl_opts['postprocessors'] = [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }]
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def main(args):
    template = "downloads/%(title)s.%(ext)s"
    if args.out:
        template = args.out + ".%(ext)s"
    download_yt(args.URL, template, args.mp3)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("URL", type=str)
    group = parser.add_mutually_exclusive_group(required=False)
    group.add_argument("-mp3", action="store_true", default=True)
    group.add_argument("-mp4", action="store_true", default=False)
    parser.add_argument("-out", type=str, default=None)

    args = parser.parse_args()
    main(args)