from utils.audio_processor import process_input
from core.transcriber import transcribe_all_chunks
from core.summarize import get_summary
from core.extractor import extract_action_item , extract_key_decisions , extract_questions
from RAG.create_db import create_vector_db

source="https://www.youtube.com/watch?v=1bUy-1hGZpI&t=1s"

chunks=process_input(source)

transcribed_text=transcribe_all_chunks(chunks)

final_summary=get_summary(transcribed_text)

create_vector_db(final_summary)

print("Vector DB created successfully")




