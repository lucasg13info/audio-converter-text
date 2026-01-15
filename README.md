# Audio to Text Converter (Whisper)

This project converts an audio file into text using **OpenAI Whisper**, running **locally and offline** with Python.

It generates:
- A plain text transcription
- A transcription with timestamps
- Subtitles in `.srt` format

Ideal for **audiobooks, podcasts, interviews, and study material**.

---

## 🚀 Features

- Offline speech-to-text using Whisper
- Supports long audio files
- Progress bar in terminal
- Generates:
  - `.txt` transcription
  - `.txt` transcription with timestamps
  - `.srt` subtitle file
- Runs on CPU (no GPU required)

---

## 📁 Project Structure

audio-converter-text/
├── app.py
├── audio.mp3
├── transcription_ep7.txt
├── transcription_ep7_timestamps.txt
├── ep7.srt
└── venv/

yaml
Copy code

> The audio file must be placed in the **project root**.

---

## 🧩 Requirements

- Python **3.9+**
- `ffmpeg`
- macOS, Linux, or Windows

---

## 🔧 Installing ffmpeg

### macOS (Homebrew)
```bash
brew install ffmpeg
Ubuntu / Debian
bash
Copy code
sudo apt install ffmpeg
🐍 Running the project with Virtual Environment (venv)
1️⃣ Create the virtual environment
From the project root:

bash
Copy code
python3 -m venv venv
2️⃣ Activate the virtual environment
macOS / Linux

bash
Copy code
source venv/bin/activate
Windows

bash
Copy code
venv\Scripts\activate
You should now see (venv) in your terminal.

3️⃣ Install dependencies
bash
Copy code
pip install --upgrade pip
pip install openai-whisper ffmpeg-python tqdm
4️⃣ Add your audio file
Place your audio file in the project root and update the filename in app.py if needed:

python
Copy code
audio_file = "audio.mp3"
5️⃣ Run the application
bash
Copy code
python app.py



Convert AAX file imn MP#
https://audible-tools.kamsker.at/


