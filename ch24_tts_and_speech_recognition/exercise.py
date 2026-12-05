"""
Chapter 24: Text-to-Speech and Speech Recognition Engines
Section: pyttsx3, Whisper Speech Recognition & Subtitle Timestamps
Exercise: Format SRT timestamps and check pyttsx3/whisper availability.
"""

import importlib.util


def srt_timestamp(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def run_exercise() -> None:
    print("SRT timestamp:", srt_timestamp(5.64))
    print("pyttsx3:", importlib.util.find_spec("pyttsx3") is not None, "| whisper:", importlib.util.find_spec("whisper") is not None)


if __name__ == "__main__":
    run_exercise()
