<p align="center">
  <img src="assets/banner.svg" alt="aivex-media-downloader" width="840">
</p>

<p align="center">
  English | <a href="README.tr.md">Türkçe</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Windows-0078D6?logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/powered%20by-yt--dlp-red" alt="yt-dlp">
</p>
<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/aivex-dev-code/aivex-media-downloader?color=green" alt="license"></a>
  <a href="../../releases/latest"><img src="https://img.shields.io/github/v/release/aivex-dev-code/aivex-media-downloader?label=release" alt="release"></a>
  <a href="../../releases"><img src="https://img.shields.io/github/downloads/aivex-dev-code/aivex-media-downloader/total?label=downloads&color=brightgreen" alt="downloads"></a>
  <a href="../../stargazers"><img src="https://img.shields.io/github/stars/aivex-dev-code/aivex-media-downloader?style=flat&color=yellow" alt="stars"></a>
  <a href="../../forks"><img src="https://img.shields.io/github/forks/aivex-dev-code/aivex-media-downloader?style=flat" alt="forks"></a>
  <a href="../../issues"><img src="https://img.shields.io/github/issues/aivex-dev-code/aivex-media-downloader" alt="issues"></a>
</p>

<p align="center">
  <img src="assets/preview.svg" alt="App preview" width="700">
</p>

**Aivex Media Downloader** is a free, simple Windows app to save audio (**MP3**) or video (**MP4**) from a link. Paste the link, pick a format and quality, press Download. Built on top of [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [FFmpeg](https://ffmpeg.org), so it supports [thousands of sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).

## Features

- MP3 (128 / 192 / 256 / 320 kbps) and MP4 (best / 1080p / 720p / 480p / 360p)
- Works with YouTube, TikTok, Instagram, Twitter/X, SoundCloud, Vimeo and many more
- Optional full playlist download
- Progress bar, live log and cancel button
- One-click **Update yt-dlp** button, so it keeps working when sites change
- English and Turkish interface
- No ads, no tracking, no account

## Download (Windows)

1. Open the **[latest release](../../releases/latest)** and download `AivexMediaDownloader-windows.zip`
2. Extract the zip to any folder (keep all files together)
3. Double-click `AivexMediaDownloader.exe`

> Windows SmartScreen may warn about an unknown publisher because the app is not code-signed. Click **More info → Run anyway**. The full source code is in this repo.

## Run from source

Needs Python 3.9+, [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [FFmpeg](https://ffmpeg.org) (both in your PATH or next to `app.py`).

```bash
pip install yt-dlp
python app.py
```

## Troubleshooting

- **Download fails:** click **Update yt-dlp**. Sites change often and yt-dlp is updated frequently.
- **"Could not find ffmpeg / yt-dlp":** keep `yt-dlp.exe` and `ffmpeg.exe` in the same folder as the app.
- **Some videos can't be downloaded:** private, age-restricted, region-locked or DRM-protected videos are not supported.

## Legal

Only download content that you **own**, that is in the **public domain / under a free license**, or that you have **permission** to download. Downloading may violate a site's terms of service or copyright law in your country. This tool does not bypass DRM. You are responsible for how you use it; the author takes no responsibility for misuse.

## Credits

[yt-dlp](https://github.com/yt-dlp/yt-dlp) (Unlicense) and [FFmpeg](https://ffmpeg.org) (LGPL/GPL) do the heavy lifting. This project is only a small graphical wrapper.

## License

[MIT](LICENSE)
