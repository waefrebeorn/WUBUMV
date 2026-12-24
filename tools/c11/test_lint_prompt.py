#!/usr/bin/env python3
import subprocess, sys
sys.path.insert(0, ".")
from lint_prompt import lint

bland = """## Scene 1
He is in the mine. Cinematic epic beautiful slow dolly.
## Scene 2
He sings softly in the mine, medium shot, then fade to next.
## Scene 3
He sings the line, medium shot.
"""
w = "\n".join(lint(bland))
assert "no event verb" in w, w
assert "generic stack" in w, w
assert "camera move" in w, w
assert "mouth-stilling" in w, w
assert "banned edit 'fade'" in w, w
assert "same framing" in w, w
assert "eyeline" in w, w

good = """## Scene 1
Medium close-up 50mm, window light camera-left. On the downbeat the
wig blows off and lands on the coal cart; he keeps singing, eyes
tracking it frame-right. Camera locked off so the gag reads.
## Scene 2
Insert: hands glue the wig back, guest looks at him frame-left.
Cut on the hand raising the brush.
"""
assert lint(good) == [], lint(good)
# teaching mention is not a violation
assert not any("banned" in x for x in lint("## Scene 1\nHe runs. Never fade, no jump cut."))
r = subprocess.run([sys.executable, "lint_prompt.py", "--strict", "/dev/null"],
                   capture_output=True, text=True)
assert r.returncode == 0, r.stdout
print("lint_prompt tests OK")
