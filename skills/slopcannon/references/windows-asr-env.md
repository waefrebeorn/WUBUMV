# Running the ASR/gate tools on this Windows box

`asr37.py` / `gate_take.py` / `faster-whisper` die on this machine in two specific ways.
Both were paid for; neither is a missing package.

## 1. `ImportError: DLL load failed while importing _core: Access is denied` (PyAV)

The Hermes gateway exports `PYTHONPATH` pointing into its read-only MSIX payload
(`...\WindowsApps\NousResearchInc.HermesAgent_<ver>_...\app\resources\agent-payload\venv\Lib\site-packages`).
Every python started from a session therefore imports `av` (and `hf_xet`) from that
protected directory, and Windows refuses to load the extension DLL there.

Fix — clear the inherited path and use the staged runtime venv (it lives under
`%LOCALAPPDATA%\hermes\installs\<hash>\environments\<hash>\venv` and is writable):

```bash
PYV="C:/Users/eman5/AppData/Local/hermes/installs/<hash>/environments/<hash>/venv/Scripts/python.exe"
PYTHONPATH= "$PYV" work/asr37.py C:/.../scratch/take.wav
```

Same trap hit `hf_xet` during HF uploads — there the documented escape is
`HF_HUB_DISABLE_XET=1` (see the wubu-mv-c11 push reference).

## 2. Native tools do not understand MSYS paths

`ffmpeg`/`ffprobe` are native Windows binaries: `-i takes/x.mp4` is fine from the project
dir, but `/c/Users/.../out.wav` fails with *No such file or directory*. Always pass
`C:/Users/...` (forward slashes are fine) to native tools, and keep scratch output under
`%LOCALAPPDATA%\hermes\cache\scratch`.

## 3. A silent ASR failure looks like an empty bank

`> file.json 2>/dev/null` on a crashed run writes a **0-byte** json, and a bank matcher then
reports "no take covers this line" when in fact nothing was ever transcribed. Always check
`[ -s "$f" ]` after writing, and count non-empty word files before trusting coverage
numbers. Measured 2026-12-14: 116 word files existed, **115 were empty** — the entire
"bank cannot cover the song" reading was an artefact of this.
