import yt_dlp
import os
import ffmpeg
from pathlib import Path

DOWNLOAD_DIR='downloads'

os.makedirs(DOWNLOAD_DIR,exist_ok=True)

def download_youtube_audio(url:str)->str:
    output_path=os.path.join(DOWNLOAD_DIR,"%(title)s.%(ext)s")

    ydl_opts={
        "format":"bestaudio/best",
        "outtmpl":output_path,
        "postprocessors":[
            {
                "key": "FFmpegExtractAudio",  # THIS PERFORMS ACTUAL CONVERTING TO wav FILE INTERNALLY
                "preferredcodec": "mp3"
            }
        ],
        "quiet":True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
         info = ydl.extract_info(url, download=True)
         filename = ydl.prepare_filename(info)
         wav_file = os.path.splitext(filename)[0] + ".mp3"  # THIS JUST CHANGES THE EXTENSION 

         return wav_file
    

def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub."""

    output_path = str(Path(input_path).with_suffix(".wav"))

    (
        ffmpeg
        .input(input_path)
        .output(output_path)
        .run(overwrite_output=True)
    )

    return output_path


def chunk_audio(wav_path: str, chunk_minutes: int = 10) -> list:
    """
    Split a WAV file into chunks of `chunk_minutes`.
    Returns a list of chunk file paths.
    """

    chunk_dir = Path(DOWNLOAD_DIR) / "chunks"
    chunk_dir.mkdir(exist_ok=True)

    chunk_duration = chunk_minutes * 60  
    chunk_files = []

    probe = ffmpeg.probe(wav_path)
    duration = float(probe["format"]["duration"])

    for i, start in enumerate(range(0, int(duration), chunk_duration)):
        output_file = chunk_dir / f"chunk_{i + 1}.wav"

        (
            ffmpeg
            .input(wav_path, ss=start, t=chunk_duration)
            .output(str(output_file), acodec="pcm_s16le")
            .run(overwrite_output=True, quiet=True)
        )

        chunk_files.append(str(output_file))

    return chunk_files


def process_input(source:str)->str:
    if source.startswith("https://") or source.startswith("http://"):
        wav_path=download_youtube_audio(source)
    else:
        print("Detected local file . Converting to wav")
        wave_path=convert_to_wav(source)

    print("Chunking audio")
    chunks=chunk_audio(wav_path)
    print(f"Audio ready  . {len(chunks)} chunks are created")
    return chunks
     

    

# data=download_youtube_audio("https://www.youtube.com/watch?v=EDb37y_MhRw")
# data_converted=convert_to_wav(data)

# print(chunk_audio(data_converted))

# print(process_input("https://www.youtube.com/watch?v=EDb37y_MhRw"))