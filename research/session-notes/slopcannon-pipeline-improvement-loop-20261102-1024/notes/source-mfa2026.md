# MFA 2026 — index/open, 2026-11-02
URL: https://arxiv.org/html/2606.18466
- MFA 3.0 speech benchmarks (NOT singing): mean phone boundary error <15 ms claimed; TIMIT/Buckeye word results: MFA ARPA 3.0 mean 19.93/21.75 ms, 91.6%/91.35% within 50 ms; WhisperX word mean 110.04/110.90 ms in this evaluation, only 15.55%/13.48% within 50 ms.
- Caveat in paper: neural aligners leave gaps between units, no interpolation, and evaluation used beginning timestamps; numbers differ from earlier WhisperX-focused evaluations. Do not quote 110 ms as a universal WhisperX error.
- MFA needs acoustic model + pronunciation dictionary; singing is out-of-distribution for speech models.
- Adaptation within-language had negligible effect on TIMIT/Buckeye; cross-language adaptation helped a lot — relevant: adapting a speech model to singing is not guaranteed to help without singing data.
