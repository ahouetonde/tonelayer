"""Optional language-agnostic acoustic F0 layer for TTS dataset tone QA.

Extracts speaker-normalized fundamental frequency (F0) in semitones relative
to the speaker median over aligned word/syllable intervals, then delegates
surface tone classification to the active language adapter.

Optional dependencies (only required when --audio is used):
  - praat-parselmouth (recommended: pip install 'tonelayer[audio]')
  - librosa           (alternative: pip install 'tonelayer[audio-librosa]')
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Callable

from tonelayer.models import AudioToneMeasurement


def _extract_f0_track(
    audio_path: Path,
    fmin: float = 70.0,
    fmax: float = 450.0,
) -> tuple[list[float], list[float | None]]:
    """Extract (times_s, f0_hz) using praat-parselmouth or librosa."""
    try:
        import parselmouth  # type: ignore

        sound = parselmouth.Sound(str(audio_path))
        pitch = sound.to_pitch(time_step=0.005, pitch_floor=fmin, pitch_ceiling=fmax)
        times = list(pitch.xs())
        values = [
            float(v) if (v is not None and v > 0 and not math.isnan(v)) else None
            for v in pitch.selected_array["frequency"]
        ]
        return times, values
    except ImportError:
        pass

    try:
        import librosa  # type: ignore
        import numpy as np  # type: ignore

        y, sr = librosa.load(str(audio_path), sr=None)
        hop = max(1, int(sr * 0.005))
        f0, _, _ = librosa.pyin(y, fmin=fmin, fmax=fmax, sr=sr, hop_length=hop)
        times = list(librosa.times_like(f0, sr=sr, hop_length=hop))
        values = [
            float(v) if (v is not None and not np.isnan(v) and v > 0) else None
            for v in f0
        ]
        return times, values
    except ImportError as exc:
        raise RuntimeError(
            "Acoustic F0 analysis requires 'praat-parselmouth' (recommended) or 'librosa'.\n"
            "Install the optional extra: pip install 'tonelayer[audio]'"
        ) from exc


def _median(vals: list[float]) -> float:
    s = sorted(vals)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 == 1 else 0.5 * (s[mid - 1] + s[mid])


def default_classify_f0(
    f0_median_st: float,
    slope_st: float,
    *,
    high_thresh: float = 1.5,
    low_thresh: float = -1.5,
    contour_thresh: float = 2.0,
) -> str:
    """Default 5-way surface tone classifier (H, M, L, LH, HL) from relative semitones."""
    if slope_st >= contour_thresh:
        return "LH"
    if slope_st <= -contour_thresh:
        return "HL"
    if f0_median_st >= high_thresh:
        return "H"
    if f0_median_st <= low_thresh:
        return "L"
    return "M"


def load_alignments(path: Path) -> list[dict[str, Any]]:
    """Load word-level timestamp alignments from JSON (WhisperX, MFA, or plain list)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        if "words" in data and isinstance(data["words"], list):
            return data["words"]
        if "segments" in data and isinstance(data["segments"], list):
            words: list[dict[str, Any]] = []
            for seg in data["segments"]:
                if isinstance(seg, dict) and isinstance(seg.get("words"), list):
                    words.extend(seg["words"])
            return words
    raise ValueError(f"Unrecognized alignment JSON format in {path}")


class AudioToneAnalyzer:
    """Speaker-normalized F0 analyzer over an audio recording."""

    def __init__(
        self,
        audio_path: Path | None = None,
        *,
        fmin: float = 70.0,
        fmax: float = 450.0,
        times: list[float] | None = None,
        f0_hz: list[float | None] | None = None,
    ) -> None:
        self.audio_path = audio_path
        if times is not None and f0_hz is not None:
            self.times = times
            self.f0_hz = f0_hz
        elif audio_path is not None:
            self.times, self.f0_hz = _extract_f0_track(audio_path, fmin=fmin, fmax=fmax)
        else:
            raise ValueError("Provide either audio_path or (times, f0_hz).")

        voiced = [v for v in self.f0_hz if v is not None and v > 0]
        if not voiced:
            raise ValueError(f"No voiced F0 frames detected ({audio_path or 'F0 track'}).")
        self.speaker_median_hz = _median(voiced)

    def measure_interval(
        self,
        start_s: float,
        end_s: float,
        classifier: Callable[[float, float], str] = default_classify_f0,
    ) -> AudioToneMeasurement:
        """Measure semitone-normalized F0 over the central 60% of a syllable interval."""
        dur = max(0.0, end_s - start_s)
        core_start = start_s + 0.20 * dur
        core_end = end_s - 0.20 * dur
        if core_end <= core_start:
            core_start, core_end = start_s, end_s

        st_vals = [
            12.0 * math.log2(f0 / self.speaker_median_hz)
            for t, f0 in zip(self.times, self.f0_hz)
            if core_start <= t <= core_end and f0 is not None and f0 > 0
        ]

        if not st_vals:
            return AudioToneMeasurement(
                audio_tone=None,
                f0_median_st=None,
                slope_st=None,
                start_s=start_s,
                end_s=end_s,
                voiced=False,
            )

        med_st = _median(st_vals)
        if len(st_vals) >= 4:
            q = max(1, len(st_vals) // 3)
            slope_st = _median(st_vals[-q:]) - _median(st_vals[:q])
        else:
            slope_st = st_vals[-1] - st_vals[0]

        return AudioToneMeasurement(
            audio_tone=classifier(med_st, slope_st),
            f0_median_st=med_st,
            slope_st=slope_st,
            start_s=start_s,
            end_s=end_s,
            voiced=True,
        )

    def measure_word_syllables(
        self,
        start_s: float,
        end_s: float,
        n_syllables: int,
        classifier: Callable[[float, float], str] = default_classify_f0,
    ) -> list[AudioToneMeasurement]:
        """Split a word interval into n equal syllable slices and measure F0 on each."""
        if n_syllables <= 0:
            return []
        dur = max(0.0, end_s - start_s)
        step = dur / n_syllables
        return [
            self.measure_interval(
                start_s + i * step,
                start_s + (i + 1) * step,
                classifier=classifier,
            )
            for i in range(n_syllables)
        ]
