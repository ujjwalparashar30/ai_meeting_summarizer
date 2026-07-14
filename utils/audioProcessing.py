import yt_dlp
from pydub import AudioSegment
import os

DOWNLOAD_DIR = 'downloades'

os.makedirs(DOWNLOAD_DIR, exist_ok= True)

def download_youtube_audio(url:str) -> str:
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "192",
            }
        ],
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        template_fileName = ydl.prepare_filename(info)
        filename, _ = os.path.splitext(template_fileName)
        final_wav_filename = f"{filename}.wav"

    return final_wav_filename    

def convert_to_wav(input : str) -> str:
    outputPath = os.path.splitext(input)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input)
    audio = audio.set_channels(1).set_frame_rate(16000)
    audio.export(outputPath, format="wav")
    return outputPath

def chunk_audio(wavPath : str, chunkMinutes : int = 10) -> list:
    audio = AudioSegment.from_wav(wavPath)
    chunkMs = chunkMinutes * 60 * 1000 # because audio path accepts milli seconds

    chunks = []

    for i, start in enumerate(range(0, len(audio), chunkMs)):
        chunk = audio[start : start + chunkMs]
        chunkPath = f"{wavPath}_chunk_{i}.wav"
        chunk.export(chunkPath, format = "wav")
        chunks.append(chunkPath)
    return chunks
 
def process_input(source:str) -> list:
    if(source.startswith("http://") or source.startswith("https://")):
        print(" Detected Yt url. Downloading audio...")
        wavePath = download_youtube_audio(source)
    else :
        print(" Detected local file. Converting to wav ...")
        wavePath = convert_to_wav(wavePath)
    print("Chunking audio ...")
    chunks = chunk_audio(wavePath)
    print(f"Audio ready - {len(chunks)} chunk(s) created")
    return chunks


