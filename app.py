import whisper
from tqdm import tqdm  # Para a barra de progresso

# Nome do arquivo de áudio
audio_file = "audio.mp3"

# Carrega modelo (small é mais preciso)
model = whisper.load_model("small")

print("Iniciando transcrição...")

# Transcrição (gera segmentos)
result = model.transcribe(audio_file, language="en", verbose=False)

segments = result["segments"]

# --------------------------
# 1️⃣ Transcrição simples
# --------------------------
with open("transcription_ep7.txt", "w", encoding="utf-8") as f:
    for seg in tqdm(segments, desc="Transcrição simples", unit="segment"):
        f.write(seg["text"] + " ")

print("Transcrição simples salva em transcription_ep7.txt")

# --------------------------
# 2️⃣ Transcrição com timestamps
# --------------------------
with open("transcription_ep7_timestamps.txt", "w", encoding="utf-8") as f:
    for seg in tqdm(segments, desc="Transcrição c/ timestamps", unit="segment"):
        line = f"[{seg['start']:.2f}s - {seg['end']:.2f}s] {seg['text']}\n"
        f.write(line)

print("Transcrição com timestamps salva em transcription_ep7_timestamps.txt")

# --------------------------
# 3️⃣ Gerar legenda .srt
# --------------------------
def format_time(seconds):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")

with open("ep7.srt", "w", encoding="utf-8") as f:
    for i, seg in enumerate(tqdm(segments, desc="Gerando legenda", unit="segment"), 1):
        f.write(f"{i}\n")
        f.write(f"{format_time(seg['start'])} --> {format_time(seg['end'])}\n")
        f.write(f"{seg['text'].strip()}\n\n")

print("Legenda .srt salva em ep7.srt")
print("✅ Concluído!")
