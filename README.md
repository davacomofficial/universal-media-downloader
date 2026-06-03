# Universal Media Downloader

A modern social media downloader web application built with FastAPI and yt-dlp.

Supports:

* TikTok
* Instagram Reels
* YouTube Videos & Shorts

## Features

* Download videos from multiple social media platforms
* Thumbnail preview
* Platform detection
* Skeleton loading animation
* FastAPI backend
* Modern responsive UI
* Automatic MP4 download

## Tech Stack

* Python 3.11
* FastAPI
* yt-dlp
* Jinja2
* HTML/CSS/JavaScript

## Installation

Clone this repository:

```bash
git clone https://github.com/davacomofficial/universal-media-downloader.git
```

Open project folder:

```bash
cd universal-media-downloader
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install FFmpeg:
https://www.gyan.dev/ffmpeg/builds/

Add FFmpeg to system PATH.

Run the application:

```bash
python run.py
```

Open in browser:

```txt
http://127.0.0.1:8000
```

## API Endpoint

```txt
GET /api/download?url=VIDEO_URL
```

Example:

```txt
/api/download?url=https://vt.tiktok.com/xxxxx
```

## Project Structure

```txt
app/
├── core/
├── routes/
├── services/
├── static/
├── templates/
└── utils/
```

## Author

Developed by Davacomofficial
