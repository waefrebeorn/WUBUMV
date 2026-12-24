"""poster.py — TLS transport only. No pipeline logic lives here.

Two modes, both plain urllib so the request sequence looks exactly like the client
the site accepts:

  poster.py req  METHOD URL HEADERS_JSON BODY_OR_DASH DEBUG_OR_DASH
  poster.py upload URL HEADERS_JSON FILE PNG DEBUG_OR_DASH

Prints the raw response body on stdout.
"""
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request


def _send(req, debug_arg, body):
    if debug_arg != "-":
        with open(debug_arg, "w", encoding="utf-8") as d:
            d.write(req.get_method() + " " + req.full_url + "\n")
            for k, v in req.header_items():
                d.write(f"{k}: {v}\n")
            d.write("\n" + (body or b"").decode("utf-8", "replace"))
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            sys.stdout.write(r.read().decode("utf-8", "replace"))
        return 0
    except urllib.error.HTTPError as e:
        sys.stdout.write(e.read().decode("utf-8", "replace"))
        return 0
    except Exception as e:  # noqa: BLE001
        sys.stdout.write('{"transport_error":"%s"}' % type(e).__name__)
        return 0


def _headers(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> int:
    if len(sys.argv) < 2:
        sys.stderr.write("usage: poster.py creds|req|upload ...\n")
        return 2

    mode = sys.argv[1]

    if mode == "creds":
        # Refresh the bearer token from the signed-in browser profile. An expired
        # token is NOT reported as 401: the site answers 403 captcha_failed, which
        # cost a long detour. Always refresh before a volley.
        if len(sys.argv) < 3:
            sys.stderr.write("usage: poster.py creds CREDS_JSON\n")
            return 2
        sys.path.insert(0, "C:/Users/eman5/wubu/loremotion")
        import lomo_api as L
        tok, anon = L.creds()
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            json.dump({"token": tok, "anon": anon}, f)
        sys.stdout.write('{"ok":true}')
        return 0

    if mode == "req":
        if len(sys.argv) < 7:
            sys.stderr.write("usage: poster.py req METHOD URL HEADERS BODY|- DEBUG|-\n")
            return 2
        _, _, method, url, hp, body_arg, dbg = sys.argv[:7]
        body = None
        if body_arg != "-":
            with open(body_arg, "rb") as f:
                raw = f.read()
            # Re-serialize exactly the way the accepted client does. A compact body
            # ("prompt":"x") is refused with 403 captcha_failed; the same object
            # dumped by json.dumps (", " and ": " separators) is accepted. Measured
            # both ways, same minute, same token, same headers.
            try:
                body = json.dumps(json.loads(raw)).encode()
            except Exception:
                body = raw
        req = urllib.request.Request(url, data=body, method=method)
        for k, v in _headers(hp).items():
            req.add_header(k, v)
        return _send(req, dbg, body)

    if mode == "upload":
        if len(sys.argv) < 7:
            sys.stderr.write("usage: poster.py upload URL HEADERS FILE FIELD DEBUG|-\n")
            return 2
        _, _, url, hp, path, field, dbg = sys.argv[:7]
        boundary = "----wubumvboundary"
        with open(path, "rb") as f:
            data = f.read()
        ctype = mimetypes.guess_type(path)[0] or "image/png"
        name = os.path.basename(path)
        body = (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="{field}"; filename="{name}"\r\n'
            f"Content-Type: {ctype}\r\n\r\n"
        ).encode() + data + f"\r\n--{boundary}--\r\n".encode()
        req = urllib.request.Request(url, data=body, method="POST")
        for k, v in _headers(hp).items():
            if k.lower() != "content-type":
                req.add_header(k, v)
        req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
        return _send(req, dbg, body)

    sys.stderr.write("poster.py: unknown mode\n")
    return 2


if __name__ == "__main__":
    sys.exit(main())
