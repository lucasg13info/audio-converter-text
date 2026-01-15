import whisper
from tqdm import tqdm  # Progress bar

# Audio file name
audio_file = "audio.mp3"

# Load model (small is more accurate)
model = whisper.load_model("small")

print("Starting transcription...")

# Transcription (generates segments)
result = model.transcribe(audio_file, language="en", verbose=False)

segments = result["segments"]

# --------------------------
# 1️⃣ Simple transcription
# --------------------------
with open("transcription_ep7.txt", "w", encoding="utf-8") as f:
    for seg in tqdm(segments, desc="Simple transcription", unit="segment"):
        f.write(seg["text"] + " ")

print("Simple transcription saved to transcription_ep7.txt")

# --------------------------
# 2️⃣ Transcription with timestamps
# --------------------------
with open("transcription_ep7_timestamps.txt", "w", encoding="utf-8") as f:
    for seg in tqdm(segments, desc="Transcription with timestamps", unit="segment"):
        line = f"[{seg['start']:.2f}s - {seg['end']:.2f}s] {seg['text']}\n"
        f.write(line)

print("Timestamped transcription saved to transcription_ep7_timestamps.txt")

# --------------------------
# 3️⃣ Generate .srt subtitles
# --------------------------
def format_time(seconds):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")

with open("ep7.srt", "w", encoding="utf-8") as f:
    for i, seg in enumerate(tqdm(segments, desc="Generating subtitles", unit="segment"), 1):
        f.write(f"{i}\n")
        f.write(f"{format_time(seg['start'])} --> {format_time(seg['end'])}\n")
        f.write(f"{seg['text'].strip()}\n\n")

print("Subtitles saved to ep7.srt")
print("✅ Done!")
