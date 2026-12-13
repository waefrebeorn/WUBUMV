# MV-31 "GTA6 Happened" — Audio Analysis (measured at intake)

Tool: house `analyze_tempo_energy.py` (spectral-flux onset envelope + autocorrelation, 60–200 BPM @ 0.5 steps; RMS energy 2s/5s windows) on `work/track_16k.wav` decoded from the delivered track. Log: `work/qc/tempo.log`; raw values: `analysis/tempo_energy_raw.json`.

## Tempo — claim vs measured
- **Suno tag claim: 76 BPM.** **Measured: 75.5 BPM** (top autocorrelation candidate 75.5, ac 0.552; 75.0 and 74.5 tied at 0.552 — a flat plateau, read as ~75.5 BPM). The claim is essentially right this time (within 0.5 BPM) — but the measured grid below is the production authority, per standing law.
- **Beat period: 0.795 s** · **Beat phase: 0.500 s**
- IOI peaks: 0.78 s (35 hits), 0.76 s (34 hits) — confirms the ~0.79 s period; secondary peak 0.38 s (24 hits) = the eighth-note subdivision (~151 BPM double-time feel for cuts/choreography hits)
- Practical grid for production: main beat 0.795 s @ phase 0.500 s; subdivision 0.397 s for pickaxe hits / shake accents
- Sibling comparison: MV-30 measured 77.0 BPM — the two coal-mine tracks sit on near-identical slow-burn grids (75.5 vs 77.0); do NOT reuse MV-30's grid numbers, each track keeps its own measured grid.

## Energy
- Loudest 2 s window: 170 s (−12.2 dB) — final chorus peak
- Quietest 2 s window: 188 s (−28.1 dB) — outro tail (shellac crackle dying out)
- 5 s curve: hushed intro 0–15 s ≈ −22 to −20 dB (the 1940s-shellac quiet start); verses/choruses through the middle ≈ −19 to −16 dB; a lift at 65–95 s (≈ −16 to −15.4 dB); peak plateau 110–125 s (≈ −13 to −15 dB, chorus 3); a marked dip at ~130 s (−21.3 dB) as the breakdown enters hushed, recovering through the breakdown; final chorus 150–175 s back up to ≈ −13.3 dB; outro falls away 180–190.8 s (−18.5 → −21 dB).
- Shape: slow-burn blues arc — quiet head, steady communal-chant body, loudest at the final chorus, long crackly tail. Section contrast is stronger than MV-30's flat-high curve: the intro hush and the 130 s breakdown dip are real dynamic events the edit can lean on.
