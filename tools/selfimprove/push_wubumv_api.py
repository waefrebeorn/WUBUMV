"""push_wubumv_api.py — push WUBUMV docs/tooling commit via Git Data API.

Sibling of wubu/tools/push_via_api.py (that one hardcodes wubutv-network
musicvideo paths). git push hangs on this box, so blobs -> tree -> commit ->
ref update server-side, retrying if main moves. Token from ~/.git-credentials,
never printed. Usage: python push_wubumv_api.py
"""
import base64, json, pathlib, re, sys, time, urllib.request, urllib.error
API = "https://api.github.com"
OWNER_REPO = "waefrebeorn/WUBUMV"; BRANCH = "main"
SRC = pathlib.Path(r"C:/Users/eman5/wubu/repos/WUBUMV")
FILES = ["README.md",
 "docs/README.md", "docs/REFLEXION_25.md", "docs/architecture.md",
 "docs/failures-and-fixes.md", "docs/getting-started.md", "docs/mv36-state.md",
 "docs/operations.md",
 "tools/selfimprove/build_lib.py", "tools/selfimprove/fire_wrap.py",
 "tools/selfimprove/gate_take.py", "tools/selfimprove/reflexion_tools.py",
 "tools/selfimprove/search_bank.py"]
MSG = ("docs: learnable repo organization + Reflexion-25 fixes and tooling\n\n"
 "- docs/: README index (by-type model), architecture, getting-started,\n"
 "  operations runbooks, failures-and-fixes ledger, MV-36 live state\n"
 "- tools/selfimprove/: build_lib (canonical prompts, auto-fit, preflight),\n"
 "  fire_wrap (per-job token refresh, captcha retry, landed-skip, sweep),\n"
 "  gate_take (one-command gating), search_bank, reflexion_tools (audit/coverage)\n"
 "- Root README links the docs tree")

def token():
    c = (pathlib.Path.home() / ".git-credentials").read_text().strip()
    m = re.search(r"x-access-token:([^@]+)@", c)
    if not m: sys.exit("no token in ~/.git-credentials")
    return m.group(1)
TOK = token()

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Authorization", f"token {TOK}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "wubu2")
    if data: req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}

def main():
    present = [f for f in FILES if (SRC / f).exists()]
    print(f"pushing {len(present)} files to {OWNER_REPO}@{BRANCH}")
    for attempt in range(6):
        ref = call("GET", f"/repos/{OWNER_REPO}/git/ref/heads/{BRANCH}")
        head = ref["object"]["sha"]
        base_tree = call("GET", f"/repos/{OWNER_REPO}/git/commits/{head}")["tree"]["sha"]
        tree = []
        for f in present:
            blob = call("POST", f"/repos/{OWNER_REPO}/git/blobs",
                        {"content": base64.b64encode((SRC / f).read_bytes()).decode(), "encoding": "base64"})
            tree.append({"path": f, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        new_tree = call("POST", f"/repos/{OWNER_REPO}/git/trees", {"base_tree": base_tree, "tree": tree})
        commit = call("POST", f"/repos/{OWNER_REPO}/git/commits",
                      {"message": MSG, "tree": new_tree["sha"], "parents": [head]})
        try:
            call("PATCH", f"/repos/{OWNER_REPO}/git/refs/heads/{BRANCH}", {"sha": commit["sha"], "force": False})
            print("committed", commit["sha"], "on attempt", attempt + 1)
            return 0
        except urllib.error.HTTPError as e:
            print("ref moved, retrying:", e.code); time.sleep(3)
    return 1

if __name__ == "__main__": sys.exit(main())
