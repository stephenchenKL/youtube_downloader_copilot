"""
YouTube Downloader Application
A simple GUI application for downloading YouTube videos using yt-dlp
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import yt_dlp
import threading
import os
from pathlib import Path


class YouTubeDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader")
        self.root.geometry("600x500")
        
        # Variables
        self.download_path = tk.StringVar(value=str(Path.home() / "Downloads"))
        self.url_var = tk.StringVar()
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="Ready")
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # URL input
        ttk.Label(main_frame, text="YouTube URL:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        url_entry = ttk.Entry(main_frame, textvariable=self.url_var, width=60)
        url_entry.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Download path
        ttk.Label(main_frame, text="Download Path:").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        path_frame = ttk.Frame(main_frame)
        path_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Entry(path_frame, textvariable=self.download_path, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(path_frame, text="Browse", command=self.browse_folder).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Quality selection
        ttk.Label(main_frame, text="Quality:").grid(row=4, column=0, sticky=tk.W, pady=(0, 5))
        self.quality_var = tk.StringVar(value="best")
        quality_combo = ttk.Combobox(main_frame, textvariable=self.quality_var, width=20)
        quality_combo['values'] = ('best', 'worst', '720p', '480p', '360p', 'audio_only')
        quality_combo.grid(row=5, column=0, sticky=tk.W, pady=(0, 10))
        
        # Download button
        self.download_btn = ttk.Button(main_frame, text="Download", command=self.start_download)
        self.download_btn.grid(row=6, column=0, pady=(0, 10))
        
        # Progress bar
        ttk.Label(main_frame, text="Progress:").grid(row=7, column=0, sticky=tk.W, pady=(0, 5))
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=8, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Status label
        status_label = ttk.Label(main_frame, textvariable=self.status_var)
        status_label.grid(row=9, column=0, columnspan=2, sticky=tk.W)
        
        # Info text area
        ttk.Label(main_frame, text="Video Information:").grid(row=10, column=0, sticky=tk.W, pady=(10, 5))
        self.info_text = tk.Text(main_frame, height=8, width=70)
        self.info_text.grid(row=11, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Scrollbar for text area
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.info_text.yview)
        scrollbar.grid(row=11, column=2, sticky=(tk.N, tk.S))
        self.info_text.configure(yscrollcommand=scrollbar.set)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(11, weight=1)
        
    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.download_path.get())
        if folder:
            self.download_path.set(folder)
    
    def progress_hook(self, d):
        if d['status'] == 'downloading':
            try:
                percent = d.get('_percent_str', '0%').replace('%', '')
                self.progress_var.set(float(percent))
                speed = d.get('_speed_str', 'N/A')
                eta = d.get('_eta_str', 'N/A')
                self.status_var.set(f"Downloading... Speed: {speed}, ETA: {eta}")
            except (ValueError, TypeError):
                pass
        elif d['status'] == 'finished':
            self.progress_var.set(100)
            self.status_var.set("Download completed!")
            
    def get_video_info(self, url):
        try:
            ydl_opts = {'quiet': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return info
        except Exception as e:
            return None
    
    def display_video_info(self, info):
        if info:
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(tk.END, f"Title: {info.get('title', 'N/A')}\n")
            self.info_text.insert(tk.END, f"Uploader: {info.get('uploader', 'N/A')}\n")
            self.info_text.insert(tk.END, f"Duration: {info.get('duration_string', 'N/A')}\n")
            self.info_text.insert(tk.END, f"View Count: {info.get('view_count', 'N/A')}\n")
            self.info_text.insert(tk.END, f"Upload Date: {info.get('upload_date', 'N/A')}\n")
            self.info_text.insert(tk.END, f"Description: {info.get('description', 'N/A')[:200]}...\n")
    
    def download_video(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return
        
        try:
            # First get video info
            info = self.get_video_info(url)
            if info:
                self.root.after(0, lambda: self.display_video_info(info))
            
            # Setup download options
            quality = self.quality_var.get()
            
            if quality == "audio_only":
                format_selector = 'bestaudio/best'
                outtmpl = os.path.join(self.download_path.get(), '%(title)s.%(ext)s')
            else:
                if quality == "best":
                    format_selector = 'best'
                elif quality == "worst":
                    format_selector = 'worst'
                else:
                    # Extract height from quality (e.g., "720p" -> "720")
                    height = quality.replace('p', '')
                    format_selector = f'best[height<={height}]'
                
                outtmpl = os.path.join(self.download_path.get(), '%(title)s.%(ext)s')
            
            ydl_opts = {
                'format': format_selector,
                'outtmpl': outtmpl,
                'progress_hooks': [self.progress_hook],
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
                
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Download failed: {str(e)}"))
            self.root.after(0, lambda: self.status_var.set("Download failed"))
        finally:
            self.root.after(0, lambda: setattr(self.download_btn, 'state', 'normal'))
    
    def start_download(self):
        self.download_btn.config(state='disabled')
        self.progress_var.set(0)
        self.status_var.set("Starting download...")
        
        # Run download in separate thread
        thread = threading.Thread(target=self.download_video)
        thread.daemon = True
        thread.start()


def main():
    root = tk.Tk()
    app = YouTubeDownloader(root)
    root.mainloop()


if __name__ == "__main__":
    main()