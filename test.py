from utils.audio_processor import process_input
from core.transcriber import transcribe_all_chunks
from core.summarize import get_summary
from core.extractor import extract_action_item , extract_key_decisions , extract_questions
from RAG.create_db import create_vector_db

source="https://www.youtube.com/watch?v=1bUy-1hGZpI&t=1s"

chunks=process_input(source)

transcribed_text=transcribe_all_chunks(chunks)

final_summary=get_summary(transcribed_text)

action_summary=extract_action_item(final_summary)
key_decisions_summary=extract_key_decisions(final_summary)
related_questions=extract_questions(final_summary)

final_transcript=action_summary+key_decisions_summary+related_questions


create_vector_db(final_transcript)

print("Vector DB created successfully")




