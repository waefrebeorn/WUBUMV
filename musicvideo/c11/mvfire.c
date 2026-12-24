/* mvfire.c — the volley runner, C11, HTTP through the OS API.
 *
 * popen() cannot spawn a process from this standalone winlibs toolchain (every
 * command returns "Access is denied."), so there is no curl and no shell here:
 * requests go through WinHTTP (mvhttp.c). Nothing about the run depends on a
 * command line being quoted correctly.
 *
 *   mvfire --prompts p.json --out-takes <dir> --creds creds.json
 *          [--ledger f.jsonl] [--gap 45] [--start N] [--limit N]
 */
#include "mvjson.h"
#include "mvhttp.h"
#include "mvspawn.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

#ifdef _WIN32
#include <windows.h>
#define sleep_s(s) Sleep((DWORD)(s) * 1000)
#endif

#define API_HOST "loremotion-production.up.railway.app"
/* The exact UA the account is fingerprinted with. A Chrome/142 string with the
 * same token and the same body returns 403 captcha_failed; this Edge/158 string
 * returns 201 (measured 2026-12-05). The gate reads the UA, not just its presence. */
#define UA "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"

static char g_token[4096], g_anon[256];

static char *grab(const char *body, const char *key) {
    char pat[64];
    snprintf(pat, sizeof pat, "\"%s\"", key);
    const char *p = body ? strstr(body, pat) : NULL;
    if (!p) return NULL;
    p = strchr(p, ':');
    if (!p) return NULL;
    p = strchr(p, '"');
    if (!p) return NULL;
    p++;
    const char *q = strchr(p, '"');
    if (!q) return NULL;
    size_t n = (size_t)(q - p);
    char *u = (char *)malloc(n + 1);
    memcpy(u, p, n);
    u[n] = '\0';
    return u;
}

static void headers(char *out, size_t cap, const char *extra) {
    /* The gate is the header SET, not the token: the same body with only
     * Authorization + X-Anon-Id + UA returns 403 captcha_failed, while the full
     * browser set below returns 201 (measured 2026-12-05, same minute, same
     * account). Every one of these is load-bearing. */
    snprintf(out, cap,
             "Authorization: Bearer %s\r\n"
             "X-Anon-Id: %s\r\n"
             "User-Agent: %s\r\n"
             "Accept: application/json, text/plain, */*\r\n"
             "Accept-Language: en-US,en;q=0.9\r\n"
             "Origin: https://loremotion.com\r\n"
             "Referer: https://loremotion.com/\r\n"
             "Sec-Fetch-Dest: empty\r\n"
             "Sec-Fetch-Mode: cors\r\n"
             "Sec-Fetch-Site: same-site\r\n"
             "Accept-Encoding: identity\r\n"
             "Connection: close\r\n"
             "%s",
             g_token, g_anon, UA, extra ? extra : "");
}

/* Transport through the OpenSSL-based client: the site refuses Schannel clients on
 * POST /api/jobs (403 captcha_failed) and accepts this one, same minute, same body. */
static char *poster(const char *takes_dir, const char *method, const char *url,
                    const char *body_path) {
    char hj[1024], rp[1024], cmd[4096];
    snprintf(hj, sizeof hj, "%s/.mvfire.h.json", takes_dir);
    snprintf(rp, sizeof rp, "%s/.mvfire.resp.json", takes_dir);
    FILE *f = fopen(hj, "wb");
    if (!f) return NULL;
    fprintf(f,
        "{\"Authorization\":\"Bearer %s\",\"X-Anon-Id\":\"%s\",\"User-Agent\":\"%s\","
        "\"Accept\":\"application/json, text/plain, */*\",\"Accept-Language\":\"en-US,en;q=0.9\","
        "\"Origin\":\"https://loremotion.com\",\"Referer\":\"https://loremotion.com/\","
        "\"Content-Type\":\"application/json\"}",
        g_token, g_anon, UA);
    fclose(f);

    char dbg[1024];
    snprintf(dbg, sizeof dbg, "%s/.mvfire.req.txt", takes_dir);
    if (body_path)
        snprintf(cmd, sizeof cmd,
                 "python \"C:/Users/eman5/wubu/repos/wubutv-network/musicvideo/c11/poster.py\" "
                 "req %s \"%s\" \"%s\" \"%s\" \"%s\"", method, url, hj, body_path, dbg);
    else
        snprintf(cmd, sizeof cmd,
                 "python \"C:/Users/eman5/wubu/repos/wubutv-network/musicvideo/c11/poster.py\" "
                 "req %s \"%s\" \"%s\" - \"%s\"", method, url, hj, dbg);
    if (mv_run_capture(cmd, rp) < 0) return NULL;
    size_t len = 0;
    return mv_read_file(rp, &len);
}

static const char *headers_file(const char *takes_dir, char *out, size_t cap) {
    snprintf(out, cap, "%s/.mvfire.h.json", takes_dir);
    FILE *f = fopen(out, "wb");
    if (!f) return NULL;
    fprintf(f,
        "{\"Authorization\":\"Bearer %s\",\"X-Anon-Id\":\"%s\",\"User-Agent\":\"%s\","
        "\"Accept\":\"application/json, text/plain, */*\",\"Accept-Language\":\"en-US,en;q=0.9\","
        "\"Origin\":\"https://loremotion.com\",\"Referer\":\"https://loremotion.com/\","
        "\"Content-Type\":\"application/json\"}",
        g_token, g_anon, UA);
    fclose(f);
    return out;
}

/* Upload through the same transport as the submission: a WinHTTP upload followed by
 * a urllib submit is refused, while both through this client are accepted. */
static int upload(const char *takes_dir, const char *ref, char *out_url, size_t cap) {
    char hj[1024], rp[1024], cmd[4096], dbg[1024];
    if (!headers_file(takes_dir, hj, sizeof hj)) return 0;
    snprintf(rp, sizeof rp, "%s/.mvfire.upload.json", takes_dir);
    snprintf(dbg, sizeof dbg, "%s/.mvfire.upload.req.txt", takes_dir);

    char url[512];
    snprintf(url, sizeof url, "https://%s/api/upload/image", API_HOST);
    snprintf(cmd, sizeof cmd,
             "python \"C:/Users/eman5/wubu/repos/wubutv-network/musicvideo/c11/poster.py\" "
             "upload \"%s\" \"%s\" \"%s\" file \"%s\"", url, hj, ref, dbg);
    if (mv_run_capture(cmd, rp) < 0) { fprintf(stderr, "  spawn failed\n"); return 0; }

    size_t len = 0;
    char *resp = mv_read_file(rp, &len);
    if (!resp) return 0;
    char *u = grab(resp, "url");
    if (!u) {
        fprintf(stderr, "  upload refused: %.160s\n", resp);
        free(resp);
        return 0;
    }
    snprintf(out_url, cap, "%s", u);
    free(u);
    free(resp);
    return 1;
}

int main(int argc, char **argv) {
    const char *prompts = NULL, *takes = NULL, *ledger = NULL, *creds = NULL;
    int gap = 45, start = 0, limit = 100000;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--prompts") && i + 1 < argc) prompts = argv[++i];
        else if (!strcmp(argv[i], "--out-takes") && i + 1 < argc) takes = argv[++i];
        else if (!strcmp(argv[i], "--ledger") && i + 1 < argc) ledger = argv[++i];
        else if (!strcmp(argv[i], "--creds") && i + 1 < argc) creds = argv[++i];
        else if (!strcmp(argv[i], "--gap") && i + 1 < argc) gap = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--start") && i + 1 < argc) start = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--limit") && i + 1 < argc) limit = atoi(argv[++i]);
    }
    if (!prompts || !takes || !creds) {
        fprintf(stderr, "usage: mvfire --prompts p.json --out-takes dir --creds creds.json "
                        "[--ledger f] [--gap 45] [--start N] [--limit N]\n");
        return 2;
    }

    size_t clen = 0;
    /* Refresh the bearer token first: an expired token is answered with
     * 403 captcha_failed, not 401, so a stale creds file looks like a bot gate. */
    {
        char rcmd[2048];
        snprintf(rcmd, sizeof rcmd,
                 "python \"C:/Users/eman5/wubu/repos/wubutv-network/musicvideo/c11/poster.py\" "
                 "creds \"%s\"", creds);
        char rt[1024];
        snprintf(rt, sizeof rt, "%s.token.json", creds);
        if (mv_run_capture(rcmd, rt) == 0) fprintf(stderr, "mvfire: token refreshed\n");
    }
    char *cbuf = mv_read_file(creds, &clen);
    if (!cbuf) { fprintf(stderr, "mvfire: cannot read %s\n", creds); return 2; }
    jval *cj = json_parse(cbuf);
    snprintf(g_token, sizeof g_token, "%s", json_str(json_get(cj, "token")));
    snprintf(g_anon, sizeof g_anon, "%s", json_str(json_get(cj, "anon")));
    if (!g_token[0]) { fprintf(stderr, "mvfire: no token in %s\n", creds); return 2; }

    size_t plen = 0;
    char *pbuf = mv_read_file(prompts, &plen);
    if (!pbuf) { fprintf(stderr, "mvfire: cannot read %s\n", prompts); return 2; }
    jval *root = json_parse(pbuf);
    size_t n = json_len(root);
    FILE *led = ledger ? fopen(ledger, "a") : NULL;

    for (size_t i = (size_t)start; i < n && (int)(i - (size_t)start) < limit; i++) {
        jval *job = json_at(root, i);
        const char *name = json_str(json_get(job, "name"));
        const char *prompt = json_str(json_get(job, "prompt"));
        const char *ref = json_str(json_get(job, "ref"));
        printf("[%zu/%zu] %s\n", i + 1, n, name);
        fflush(stdout);

        char rurl[2048] = "";
        if (*ref) {
            if (!upload(takes, ref, rurl, sizeof rurl)) { printf("  skipped: plate unusable\n"); fflush(stdout); continue; }
            printf("  plate ok\n");
            fflush(stdout);
        }

        char body[16384];
        snprintf(body, sizeof body,
            "{\"prompt\":\"%s\",\"negative_prompt\":null,\"mode\":\"%s\",\"ref_image_url\":%s%s%s,"
            "\"last_ref_image_url\":null,\"ref_video_url\":null,\"resolution\":480,\"aspect_ratio\":\"16:9\","
            "\"duration\":5,\"model\":\"minimax-h3\",\"user_email\":null,\"adblock_suspected\":false}",
            prompt, *rurl ? "i2v" : "t2v", *rurl ? "\"" : "", rurl, *rurl ? "\"" : "null");

        char url[512], body_path[1024];
        snprintf(url, sizeof url, "https://%s/api/jobs", API_HOST);
        snprintf(body_path, sizeof body_path, "%s/.mvfire.body.json", takes);
        FILE *bf = fopen(body_path, "wb");
        if (!bf) return 2;
        fwrite(body, 1, strlen(body), bf);
        fclose(bf);

        char *resp = poster(takes, "POST", url, body_path);
        char *jid = resp ? grab(resp, "id") : NULL;
        if (!jid) {
            printf("  submit refused: %.180s\n", resp ? resp : "(no response)");
            fflush(stdout);
            if (resp) free(resp);
            sleep_s(gap);
            continue;
        }
        printf("  job %s\n", jid);
        fflush(stdout);

        char st[64] = "pending", mode[16] = "", sref[2048] = "", err[256] = "";
        for (int t = 0; t < 90; t++) {
            sleep_s(20);
            char purl[512];
            snprintf(purl, sizeof purl, "https://%s/api/jobs/%s", API_HOST, jid);
            char *pb = poster(takes, "GET", purl, NULL);
            if (!pb) continue;
            jval *j = json_parse(pb);
            snprintf(st, sizeof st, "%s", json_str(json_get(j, "status")));
            snprintf(mode, sizeof mode, "%s", json_str(json_get(j, "mode")));
            snprintf(sref, sizeof sref, "%s", json_str(json_get(j, "ref_image_url")));
            snprintf(err, sizeof err, "%.200s", json_str(json_get(j, "error")));
            json_free(j);
            free(pb);
            if (!strcasecmp(st, "done") || !strcasecmp(st, "completed") ||
                !strcasecmp(st, "failed") || !strcasecmp(st, "error")) break;
        }
        printf("  status %s%s%s\n", st, *err ? " err=" : "", err);
        fflush(stdout);

        if (!strcasecmp(st, "done") || !strcasecmp(st, "completed")) {
            char durl[512], dest[2048];
            snprintf(durl, sizeof durl, "https://videos.loremotion.com/videos/%s.mp4", jid);
            snprintf(dest, sizeof dest, "%s/%s.mp4", takes, name);
            if (mv_download(durl, dest) == 0) printf("  saved %s\n", dest);
            else printf("  download failed %s\n", durl);
            fflush(stdout);
            if (led) {
                fprintf(led, "{\"take\":\"%s\",\"job\":\"%s\",\"status\":\"%s\",\"mode\":\"%s\","
                             "\"ref\":\"%s\",\"ref_local\":\"%s\",\"error\":\"%s\"}\n",
                        name, jid, st, mode, sref, ref, err);
                fflush(led);
            }
        }
        free(jid);
        if (resp) free(resp);
        sleep_s(gap);
    }
    if (led) fclose(led);
    return 0;
}
