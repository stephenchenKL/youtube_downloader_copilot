# YouTube Downloader

A simple Python GUI application for downloading YouTube videos using yt-dlp library.

## Features

- Clean and intuitive tkinter-based GUI
- Download videos in various quality formats
- Audio-only download option
- Real-time download progress tracking
- Video information display
- Custom download location selection
- Cross-platform compatibility

## Requirements

- Python 3.7 or higher
- yt-dlp library
- tkinter (usually included with Python)

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. Enter a YouTube URL in the input field
3. Select your preferred video quality
4. Choose the download location (defaults to Downloads folder)
5. Click "Download" to start the download process

## Quality Options

- **best**: Best available quality
- **worst**: Lowest available quality
- **720p**: 720p resolution or lower
- **480p**: 480p resolution or lower
- **360p**: 360p resolution or lower
- **audio_only**: Audio track only

## Project Structure

```
youtube_downloader/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── .github/
    └── copilot-instructions.md
```

## Dependencies

- **yt-dlp**: Modern YouTube video downloader library
- **tkinter**: Python's standard GUI toolkit

## Notes

- Make sure you have sufficient disk space for downloads
- Some videos may not be available due to geographic restrictions
- The application respects YouTube's terms of service

## License

This project is for educational purposes. Please respect content creators' rights and YouTube's terms of service.