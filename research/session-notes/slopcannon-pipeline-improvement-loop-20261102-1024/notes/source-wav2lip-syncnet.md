# Wav2Lip / SyncNet — index/open, 2026-11-02
URL: https://ar5iv.labs.arxiv.org/html/2008.10010
- LSE-D lower = better match; LSE-C higher = better confidence; low LSE-C = portions completely out of sync.
- ReSyncED: Wav2Lip LSE-D ~6.84, LSE-C ~7.27 vs unsynced orig 12.63 / 0.896; untranslated real videos 7.767 / 7.047. These are speech benchmarks, not singing thresholds.
- Viewer can recognise out-of-sync segment as small as ~0.05-0.1 s (citing Chung & Zisserman).
- SyncNet needs audio+video; it is not a frames-only phoneme reader.
