<p align="center">
  <img src="assets/banner.svg" alt="aivex-media-downloader" width="840">
</p>

<p align="center">
  <a href="README.md">English</a> | Türkçe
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
  <img src="assets/preview.svg" alt="Uygulama önizlemesi" width="700">
</p>

**Aivex Media Downloader**, bir linkten ses (**MP3**) veya video (**MP4**) kaydetmeni sağlayan ücretsiz ve basit bir Windows uygulaması. Linki yapıştır, format ve kaliteyi seç, İndir'e bas. [yt-dlp](https://github.com/yt-dlp/yt-dlp) ve [FFmpeg](https://ffmpeg.org) üzerine kuruludur, yani [binlerce siteyi](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md) destekler.

## Özellikler

- MP3 (128 / 192 / 256 / 320 kbps) ve MP4 (en iyi / 1080p / 720p / 480p / 360p)
- YouTube, TikTok, Instagram, Twitter/X, SoundCloud, Vimeo ve daha fazlası
- İsteğe bağlı tüm oynatma listesini indirme
- İlerleme çubuğu, canlı kayıt ve iptal butonu
- Tek tıkla **yt-dlp'yi güncelle** butonu, siteler değişince uygulama çalışmaya devam eder
- Türkçe ve İngilizce arayüz
- Reklam yok, takip yok, hesap yok

## İndirme (Windows)

1. **[Son sürüm](../../releases/latest)** sayfasından `AivexMediaDownloader-windows.zip` dosyasını indir
2. Zip'i bir klasöre çıkar (tüm dosyalar birlikte kalmalı)
3. `AivexMediaDownloader.exe` dosyasına çift tıkla

> Uygulama kod imzalı olmadığı için Windows SmartScreen "bilinmeyen yayıncı" uyarısı verebilir. **Ek bilgi → Yine de çalıştır** de. Tüm kaynak kodu bu repoda açık.

## Kaynak koddan çalıştırma

Python 3.9+, [yt-dlp](https://github.com/yt-dlp/yt-dlp) ve [FFmpeg](https://ffmpeg.org) gerekir (ikisi de PATH'te veya `app.py` ile aynı klasörde olmalı).

```bash
pip install yt-dlp
python app.py
```

## Sık Karşılaşılan Sorunlar

- **İndirme başarısız:** **yt-dlp'yi güncelle** butonuna bas. Siteler sık değişir, yt-dlp de sık güncellenir.
- **"ffmpeg / yt-dlp bulunamadı":** `yt-dlp.exe` ve `ffmpeg.exe` uygulamayla aynı klasörde durmalı.
- **Bazı videolar inmiyor:** Özel, yaş sınırlı, bölge kilitli veya DRM korumalı videolar desteklenmez.

## Yasal Uyarı

Sadece **sahibi olduğun**, **kamu malı / serbest lisanslı** veya **indirme iznin olan** içerikleri indir. İndirme, sitenin kullanım şartlarını veya ülkendeki telif yasalarını ihlal edebilir. Bu araç DRM'i aşmaz. Kullanımından sen sorumlusun; yazar kötüye kullanımdan sorumlu değildir.

## Emeği Geçenler

Asıl işi [yt-dlp](https://github.com/yt-dlp/yt-dlp) (Unlicense) ve [FFmpeg](https://ffmpeg.org) (LGPL/GPL) yapıyor. Bu proje sadece küçük bir grafik arayüz.

## Lisans

[MIT](LICENSE)
