# MV-30 "Coal Mine Songs" — Audio Analysis (measured at intake)

Tool: house `analyze_tempo_energy.py` (spectral-flux onset envelope + autocorrelation, 60–200 BPM @ 0.5 steps; RMS energy 2s/5s windows) on `work/track_16k.wav` decoded from the delivered track. Log: `work/qc/tempo.log`. No prompt BPM claim was supplied — these are measurements only.

## Tempo
- **Measured tempo: 77.0 BPM** (top autocorrelation candidate 77.0, ac 0.577; 76.5/76.0 tied at 0.577 — a flat plateau, read as ~77 BPM half-time grid)
- **Beat period: 0.779 s** · **Beat phase: 0.720 s**
- IOI peaks: 0.76 s (48 hits), 0.78 s (44 hits) — confirms the 0.779 s period; secondary peak 0.38 s (39 hits) = the eighth-note subdivision (double-time feel at ~154 BPM for cuts/choreography hits)
- Practical grid for production: main beat 0.779 s @ phase 0.720 s; subdivision 0.390 s for pickaxe hits / shake accents

## Energy
- Loudest 2 s window: 170 s (−12.7 dB) — final chorus peak
- Quietest 2 s window: 192 s (−30.0 dB) — outro tail
- 5 s curve: intro/chorus ≈ −19 to −17 dB; verses climb −17 → −16 dB; choruses sit ≈ −16 to −15 dB; energy rises steadily through the back half (115–185 s ≈ −15 to −13.5 dB) — the track gets LOUDER toward the final chorus, no breakdown dip below −16.5 dB (breakdown ≈ 135 s at −16.5 dB is a local dip only)
- Shape: flat-high energy comedy track; section contrast comes from arrangement/chant density, not dynamics. Cuts can stay dense throughout; the outro (185–194.8 s) is the only true tail-off.
