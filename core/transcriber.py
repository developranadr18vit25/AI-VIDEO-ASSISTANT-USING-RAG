import whisper
import os 
from dotenv import load_dotenv
load_dotenv()
from sarvamai import SarvamAI
model=whisper.load_model("tiny")



sarvam_key=os.getenv("SARVAM_API_KEY")

client=SarvamAI(api_subscription_key=sarvam_key)


def transcribe_hindi_chunks(chunk:str)->str:

    print("Sending to Sarvam...")

    response=client.speech_to_text.transcribe(
        file=open(chunk , "rb"),
        model="saaras:v3",
        mode="transcribe"
    )

    print("Received response!")

    return response.transcript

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

        print("Before Whisper")
        result = model.transcribe(chunk)
        print("After Whisper")

        language = result["language"]
        print(language)


        if language == "hi":
            print("Calling Sarvam...")
            text = transcribe_hindi_chunks(chunk)
            print("Sarvam finished")

        else:
            text=transcribe_chunk(chunk , translate=translate)

        full_transcript+=text+' '

    
    print("Transcription completed")

    return full_transcript


# print(transcribe_all_chunks(['downloads/chunks/chunk_1.wav']))







