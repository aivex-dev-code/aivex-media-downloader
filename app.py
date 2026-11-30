"""Aivex Media Downloader - simple GUI for yt-dlp (MP3 / MP4)."""
import os
import re
import shutil
import subprocess
import sys
import threading

APP_NAME = "Aivex Media Downloader"

TEXT = {
    "en": {
        "url": "Link (YouTube, TikTok, Instagram, SoundCloud...):",
        "format": "Format:",
        "quality": "Quality:",
        "folder": "Save to:",
        "browse": "Browse...",
        "playlist": "Download whole playlist (if the link is a playlist)",
        "download": "Download",
        "cancel": "Cancel",
        "update": "Update yt-dlp",
        "lang": "Language:",
        "need_url": "Please paste a link first.",
        "missing_tool": "Could not find {tool}. Keep it in the same folder as this program.",
        "starting": "Starting download...",
        "done": "Done! Files saved to: {folder}",
        "failed": "Download failed. See the log above.",
        "cancelled": "Cancelled.",
        "best": "Best",
        "legal": "Only download content you own or have permission to download.",
    },
    "tr": {
        "url": "Link (YouTube, TikTok, Instagram, SoundCloud...):",
        "format": "Format:",
        "quality": "Kalite:",
        "folder": "Kayıt yeri:",
        "browse": "Gözat...",
        "playlist": "Tüm oynatma listesini indir (link liste ise)",
        "download": "İndir",
        "cancel": "İptal",
        "update": "yt-dlp'yi güncelle",
        "lang": "Dil:",
        "need_url": "Önce bir link yapıştır.",
        "missing_tool": "{tool} bulunamadı. Programla aynı klasörde durmalı.",
        "starting": "İndirme başlıyor...",
        "done": "Bitti! Dosyalar şuraya kaydedildi: {folder}",
        "failed": "İndirme başarısız. Yukarıdaki kayda bak.",
        "cancelled": "İptal edildi.",
        "best": "En iyi",
        "legal": "Sadece sahibi olduğun veya indirme iznin olan içerikleri indir.",
    },
}

MP3_QUALITIES = ["128", "192", "256", "320"]
MP4_QUALITIES = ["best", "1080", "720", "480", "360"]


def base_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def find_tool(name):
    """Look next to the program first, then in PATH."""
    exe = name + (".exe" if os.name == "nt" else "")
    local = os.path.join(base_dir(), exe)
    if os.path.isfile(local):
        return local
    return shutil.which(name)


def build_command(ytdlp, ffmpeg, url, fmt, quality, folder, playlist):
    cmd = [ytdlp, "--newline", "--windows-filenames", "--embed-metadata"]
    if ffmpeg:
        cmd += ["--ffmpeg-location", ffmpeg]
    cmd += ["-P", folder, "-o", "%(title).150B.%(ext)s"]
    cmd += ["--yes-playlist"] if playlist else ["--no-playlist"]

    if fmt == "MP3":
        cmd += ["-x", "--audio-format", "mp3", "--audio-quality", f"{quality}K"]
    else:
        if quality == "best":
            sel = "bv*+ba/b"
        else:
            sel = f"bv*[height<={quality}]+ba/b[height<={quality}]"
        cmd += ["-f", sel, "-S", "vcodec:h264,res,acodec:m4a", "--merge-output-format", "mp4"]

    cmd.append(url)
    return cmd


def detect_language():
    try:
        import ctypes
        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
        if (lang_id & 0xFF) == 0x1F:  # Turkish
            return "tr"
    except Exception:
        pass
    return "en"


def main():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title(APP_NAME)
    root.geometry("720x560")
    root.minsize(640, 500)

    state = {"lang": detect_language(), "proc": None, "cancelled": False}

    url_var = tk.StringVar()
    fmt_var = tk.StringVar(value="MP3")
    quality_var = tk.StringVar(value="192")
    folder_var = tk.StringVar(value=os.path.join(os.path.expanduser("~"), "Downloads"))
    playlist_var = tk.BooleanVar(value=False)
    lang_var = tk.StringVar(value="Türkçe" if state["lang"] == "tr" else "English")
    status_var = tk.StringVar(value="")
    progress_var = tk.DoubleVar(value=0)

    def t(key, **kw):
        return TEXT[state["lang"]][key].format(**kw)

    pad = {"padx": 12, "pady": 4}
    frm = ttk.Frame(root)
    frm.pack(fill="both", expand=True, padx=6, pady=6)

    lbl_url = ttk.Label(frm)
    lbl_url.pack(anchor="w", **pad)
    ent_url = ttk.Entry(frm, textvariable=url_var)
    ent_url.pack(fill="x", **pad)

    row = ttk.Frame(frm)
    row.pack(fill="x", **pad)
    lbl_fmt = ttk.Label(row)
    lbl_fmt.pack(side="left")
    cmb_fmt = ttk.Combobox(row, textvariable=fmt_var, values=["MP3", "MP4"], width=7, state="readonly")
    cmb_fmt.pack(side="left", padx=(6, 18))
    lbl_q = ttk.Label(row)
    lbl_q.pack(side="left")
    cmb_q = ttk.Combobox(row, textvariable=quality_var, width=10, state="readonly")
    cmb_q.pack(side="left", padx=(6, 18))
    lbl_lang = ttk.Label(row)
    lbl_lang.pack(side="left")
    cmb_lang = ttk.Combobox(row, textvariable=lang_var, values=["English", "Türkçe"], width=10, state="readonly")
    cmb_lang.pack(side="left", padx=6)

    lbl_folder = ttk.Label(frm)
    lbl_folder.pack(anchor="w", **pad)
    frow = ttk.Frame(frm)
    frow.pack(fill="x", **pad)
    ttk.Entry(frow, textvariable=folder_var).pack(side="left", fill="x", expand=True)
    btn_browse = ttk.Button(frow)
    btn_browse.pack(side="left", padx=(6, 0))

    chk_playlist = ttk.Checkbutton(frm, variable=playlist_var)
    chk_playlist.pack(anchor="w", **pad)

    brow = ttk.Frame(frm)
    brow.pack(fill="x", **pad)
    btn_download = ttk.Button(brow)
    btn_download.pack(side="left")
    btn_cancel = ttk.Button(brow, state="disabled")
    btn_cancel.pack(side="left", padx=6)
    btn_update = ttk.Button(brow)
    btn_update.pack(side="right")

    bar = ttk.Progressbar(frm, variable=progress_var, maximum=100)
    bar.pack(fill="x", **pad)
    ttk.Label(frm, textvariable=status_var).pack(anchor="w", **pad)

    log_frame = ttk.Frame(frm)
    log_frame.pack(fill="both", expand=True, **pad)
    log = tk.Text(log_frame, height=10, wrap="word", state="disabled")
    sb = ttk.Scrollbar(log_frame, command=log.yview)
    log.configure(yscrollcommand=sb.set)
    log.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")

    lbl_legal = ttk.Label(frm, foreground="#888888")
    lbl_legal.pack(anchor="w", **pad)

    def write_log(line):
        log.configure(state="normal")
        log.insert("end", line.rstrip() + "\n")
        log.see("end")
        log.configure(state="disabled")

    def set_busy(busy):
        btn_download.configure(state="disabled" if busy else "normal")
        btn_update.configure(state="disabled" if busy else "normal")
        btn_cancel.configure(state="normal" if busy else "disabled")

    def refresh_quality(*_):
        values = MP3_QUALITIES if fmt_var.get() == "MP3" else MP4_QUALITIES
        cmb_q.configure(values=values)
        if quality_var.get() not in values:
            quality_var.set("192" if fmt_var.get() == "MP3" else "best")

    def apply_lang(*_):
        state["lang"] = "tr" if lang_var.get() == "Türkçe" else "en"
        lbl_url.configure(text=t("url"))
        lbl_fmt.configure(text=t("format"))
        lbl_q.configure(text=t("quality"))
        lbl_lang.configure(text=t("lang"))
        lbl_folder.configure(text=t("folder"))
        btn_browse.configure(text=t("browse"))
        chk_playlist.configure(text=t("playlist"))
        btn_download.configure(text=t("download"))
        btn_cancel.configure(text=t("cancel"))
        btn_update.configure(text=t("update"))
        lbl_legal.configure(text=t("legal"))

    def browse():
        d = filedialog.askdirectory(initialdir=folder_var.get())
        if d:
            folder_var.set(d)

    def run_process(cmd, on_finish, parse_progress=True):
        def worker():
            try:
                flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
                proc = subprocess.Popen(
                    cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    text=True, encoding="utf-8", errors="replace", creationflags=flags,
                )
                state["proc"] = proc
                for line in proc.stdout:
                    root.after(0, write_log, line)
                    if parse_progress:
                        m = re.search(r"\[download\]\s+(\d+(?:\.\d+)?)%", line)
                        if m:
                            root.after(0, progress_var.set, float(m.group(1)))
                proc.wait()
                code = proc.returncode
            except Exception as e:  # noqa: BLE001
                root.after(0, write_log, f"Error: {e}")
                code = -1
            state["proc"] = None
            root.after(0, on_finish, code)

        threading.Thread(target=worker, daemon=True).start()

    def start_download():
        url = url_var.get().strip()
        if not url:
            messagebox.showinfo(APP_NAME, t("need_url"))
            return
        ytdlp = find_tool("yt-dlp")
        if not ytdlp:
            messagebox.showerror(APP_NAME, t("missing_tool", tool="yt-dlp"))
            return
        ffmpeg = find_tool("ffmpeg")
        if not ffmpeg:
            messagebox.showerror(APP_NAME, t("missing_tool", tool="ffmpeg"))
            return

        folder = folder_var.get()
        os.makedirs(folder, exist_ok=True)
        cmd = build_command(ytdlp, ffmpeg, url, fmt_var.get(), quality_var.get(), folder, playlist_var.get())

        state["cancelled"] = False
        progress_var.set(0)
        status_var.set(t("starting"))
        set_busy(True)

        def finished(code):
            set_busy(False)
            if state["cancelled"]:
                status_var.set(t("cancelled"))
            elif code == 0:
                progress_var.set(100)
                status_var.set(t("done", folder=folder))
            else:
                status_var.set(t("failed"))

        run_process(cmd, finished)

    def cancel():
        state["cancelled"] = True
        if state["proc"]:
            state["proc"].terminate()

    def update_ytdlp():
        ytdlp = find_tool("yt-dlp")
        if not ytdlp:
            messagebox.showerror(APP_NAME, t("missing_tool", tool="yt-dlp"))
            return
        set_busy(True)
        status_var.set("yt-dlp -U ...")
        run_process([ytdlp, "-U"], lambda code: (set_busy(False), status_var.set("")), parse_progress=False)

    btn_browse.configure(command=browse)
    btn_download.configure(command=start_download)
    btn_cancel.configure(command=cancel)
    btn_update.configure(command=update_ytdlp)
    cmb_fmt.bind("<<ComboboxSelected>>", refresh_quality)
    cmb_lang.bind("<<ComboboxSelected>>", apply_lang)
    ent_url.bind("<Return>", lambda e: start_download())

    refresh_quality()
    apply_lang()
    root.mainloop()


if __name__ == "__main__":
    main()
