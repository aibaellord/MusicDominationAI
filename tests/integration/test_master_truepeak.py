import os
import numpy as np
import soundfile as sf
from modules.mastersmith.service import master_audio


def test_master_audio_truepeak(tmp_path):
    sr = 48000
    t = np.linspace(0, 1, sr, endpoint=False)
    x = (0.9 * np.sin(2 * np.pi * 1000 * t)).astype(np.float32)
    input_path = os.path.join(tmp_path, "in.wav")
    sf.write(input_path, x, sr)
    out_path = master_audio(input_path, output_format="wav", target_lufs=-14.0, device_profile=None)
    assert os.path.exists(out_path)
    y, sr2 = sf.read(out_path, dtype="float32")
    if y.ndim > 1:
        y = y[:, 0]
    assert np.max(np.abs(y)) <= 1.0

