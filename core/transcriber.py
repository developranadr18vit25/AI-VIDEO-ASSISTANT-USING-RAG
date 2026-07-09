import whisper

model=whisper.load_model("tiny")

def transcribe_chunk(chunk_path:str , translate:bool=False)->str:

    task="translate" if translate else "transcribe"

    if task=="transcribe":
        result=model.transcribe(chunk_path , task=task)
        return result['text']
    
    result=model.transcribe(chunk_path,task=task)
    return result['text']

# transcribe_chunk("downloads/chunks/chunk_1.wav")

def transcribe_all_chunks(chunks:list , translate:bool=False)->str:

    full_transcript=""

    for i , chunk in enumerate(chunks):
        print(f"Transcribing chunk {i+1}")

        text=transcribe_chunk(chunk , translate=translate)
        full_transcript+=text+' '

    
    print("Transcription completed")

    return full_transcript


print(transcribe_all_chunks(['downloads/chunks/chunk_1.wav']))







