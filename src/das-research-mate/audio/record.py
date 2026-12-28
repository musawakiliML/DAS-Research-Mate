import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wavfile
from pathlib import Path

SAMPLE_RATE = 16000 # Sample rate in Hz
DURATION = 5 # Duration of recording in seconds
OUTPUT_FILE = Path(__file__).with_name("output.wav")

def record(duration: float, sample_rate: int = SAMPLE_RATE) -> np.ndarray:
    """Record audio from the microphone."""
    print(f"Recording for {duration} seconds...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
    sd.wait()  # Wait until recording is finished
    print("Recording finished.")
    return recording.squeeze()

def save_recording(recording: np.ndarray, sample_rate: int = SAMPLE_RATE, output_file: Path = OUTPUT_FILE) -> None:
    """Save the recorded audio to a WAV file."""
    audio_int16 = (recording * 32767).astype(np.int16)  # Convert to int16 for WAV format
    wavfile.write(output_file, sample_rate, audio_int16)  # Convert to int16 for WAV format
    print(f"Recording saved to {output_file}")
    

if __name__ == "__main__":
    recording = record(DURATION)
    save_recording(recording)