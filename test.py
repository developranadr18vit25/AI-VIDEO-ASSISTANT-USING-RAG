from utils.audio_processor import process_input
from core.transcriber import transcribe_all_chunks

source="https://www.youtube.com/watch?v=1bUy-1hGZpI&t=1s"

chunks=process_input(source)

print(transcribe_all_chunks(chunks))