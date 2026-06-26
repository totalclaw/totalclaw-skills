#!/usr/bin/env python3
"""Generate background music beats for Xiaohongshu videos.

Styles: energetic (128bpm), chill (90bpm), upbeat (110bpm), emotional (75bpm)

Usage:
    python3 generate_bgm.py --style energetic --duration 22 --output bgm.wav
    python3 generate_bgm.py --style chill --duration 30 --bpm 85 --output bgm.wav
"""

import argparse
import math
import random
import struct
import wave

SAMPLE_RATE = 44100

STYLE_PRESETS = {
    "energetic": {"bpm": 128, "kick_vol": 0.35, "bass_vol": 0.12, "hihat_vol": 0.08,
                  "bass_notes": [55, 55, 65.4, 73.4], "chord_freq": [220, 277, 330, 440]},
    "chill":     {"bpm": 90,  "kick_vol": 0.20, "bass_vol": 0.15, "hihat_vol": 0.05,
                  "bass_notes": [55, 49, 58.3, 65.4], "chord_freq": [196, 247, 294, 392]},
    "upbeat":    {"bpm": 110, "kick_vol": 0.30, "bass_vol": 0.12, "hihat_vol": 0.07,
                  "bass_notes": [65.4, 73.4, 82.4, 65.4], "chord_freq": [262, 330, 392, 523]},
    "emotional": {"bpm": 75,  "kick_vol": 0.15, "bass_vol": 0.18, "hihat_vol": 0.03,
                  "bass_notes": [49, 55, 58.3, 49], "chord_freq": [196, 233, 294, 392]},
}


def add_sine(buf, start, duration, freq, volume, decay=0.5):
    n = min(int(SAMPLE_RATE * duration), len(buf) - start)
    for i in range(n):
        t = i / SAMPLE_RATE
        env = max(0, 1 - t * decay) * volume
        buf[start + i] += math.sin(2 * math.pi * freq * t) * env


def add_noise(buf, start, duration, volume, decay=8.0):
    n = min(int(SAMPLE_RATE * duration), len(buf) - start)
    for i in range(n):
        t = i / SAMPLE_RATE
        env = max(0, 1 - t * decay) * volume
        buf[start + i] += (random.random() * 2 - 1) * env


def generate(style: str, duration: float, bpm: int = 0, output: str = "bgm.wav"):
    preset = STYLE_PRESETS.get(style, STYLE_PRESETS["energetic"])
    if bpm <= 0:
        bpm = preset["bpm"]

    num_samples = int(SAMPLE_RATE * duration)
    beat_samples = int(SAMPLE_RATE * 60 / bpm)
    samples = [0.0] * num_samples
    total_beats = int(duration / (60.0 / bpm))

    for b in range(total_beats):
        pos = int(b * beat_samples)
        if pos >= num_samples:
            break

        # Kick on 1, 3
        if b % 4 == 0 or b % 4 == 2:
            add_sine(samples, pos, 0.15, 55, preset["kick_vol"], decay=6)
            add_sine(samples, pos, 0.08, 110, preset["kick_vol"] * 0.6, decay=10)

        # Snare on 2, 4
        if b % 4 == 1 or b % 4 == 3:
            add_noise(samples, pos, 0.1, preset["kick_vol"] * 0.4, decay=10)
            add_sine(samples, pos, 0.05, 200, preset["kick_vol"] * 0.3, decay=15)

        # Hi-hat
        half = int(beat_samples / 2)
        add_noise(samples, pos, 0.03, preset["hihat_vol"], decay=30)
        if pos + half < num_samples:
            add_noise(samples, pos + half, 0.02, preset["hihat_vol"] * 0.6, decay=40)

        # Bass line
        bass_freq = preset["bass_notes"][b % len(preset["bass_notes"])]
        beat_dur = 60.0 / bpm
        add_sine(samples, pos, beat_dur * 0.8, bass_freq, preset["bass_vol"], decay=1.5)

        # Chord stabs every 4 bars
        if b % 16 == 0:
            for freq in preset["chord_freq"]:
                add_sine(samples, pos, 0.4, freq, 0.06, decay=2)

    # Fade in/out
    fade_in = int(SAMPLE_RATE * 1.0)
    fade_out = int(SAMPLE_RATE * 2.0)
    for i in range(min(fade_in, num_samples)):
        samples[i] *= i / fade_in
    for i in range(min(fade_out, num_samples)):
        samples[num_samples - 1 - i] *= i / fade_out

    # Normalize
    peak = max(abs(s) for s in samples) or 1
    samples = [s / peak * 0.7 for s in samples]

    # Write WAV
    with wave.open(output, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        for s in samples:
            v = max(-1, min(1, s))
            wf.writeframes(struct.pack('<h', int(v * 32767)))

    print(f"✅ BGM 已生成: {output} (style={style}, bpm={bpm}, duration={duration}s)")


def main():
    parser = argparse.ArgumentParser(description="Generate BGM for Xiaohongshu videos")
    parser.add_argument("--style", default="energetic",
                        choices=["energetic", "chill", "upbeat", "emotional"])
    parser.add_argument("--duration", type=float, required=True, help="Duration in seconds")
    parser.add_argument("--bpm", type=int, default=0, help="BPM (0 = use style default)")
    parser.add_argument("--output", default="bgm.wav")
    args = parser.parse_args()
    generate(args.style, args.duration, args.bpm, args.output)


if __name__ == "__main__":
    main()
