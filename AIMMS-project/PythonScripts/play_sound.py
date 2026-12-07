import os
import winsound


def play_wav(filename: str):
    """Plays a WAV file without waiting for it to finish."""
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"Sound file not found: {os.path.abspath(filename)}")
    winsound.PlaySound(filename, winsound.SND_FILENAME | winsound.SND_ASYNC)
