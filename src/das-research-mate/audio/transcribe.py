import mlx_whisper
from pathlib import Path

AUDIO_FILE = Path(__file__).parent / "output.wav"
WHISPER_MODEL = "mlx-community/whisper-small-mlx"

def transcribe_audio(audio_file: Path = AUDIO_FILE, model_name: str = WHISPER_MODEL) -> str:
    """Transcribe audio using the specified Whisper model."""
    if not audio_file.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_file}")
    
    print(f"Transcribing audio from {audio_file} using model {model_name}...")
    
    result = mlx_whisper.transcribe(str(audio_file), path_or_hf_repo=model_name)
    return result["text"]

if __name__ == "__main__":
    transcription = transcribe_audio()
    print("Transcription Result:")
    print(transcription)