/* mvhttp.c — HTTPS via WinHTTP (Windows), plain sockets on other platforms are not
 * needed here: this toolchain is Windows-only by contract. */
#include "mvhttp.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef _WIN32
#include <windows.h>
#include <winhttp.h>

static wchar_t *widen(const char *s) {
    int n = MultiByteToWideChar(CP_UTF8, 0, s, -1, NULL, 0);
    wchar_t *w = (wchar_t *)malloc((size_t)n * sizeof(wchar_t));
    MultiByteToWideChar(CP_UTF8, 0, s, -1, w, n);
    return w;
}

int mv_http(const char *url, const char *method, const char *headers,
            const char *body, size_t body_len, char **out, size_t *out_len, int *status) {
    if (out) *out = NULL;
    if (out_len) *out_len = 0;
    if (status) *status = 0;

    wchar_t *wurl = widen(url);
    URL_COMPONENTS uc;
    ZeroMemory(&uc, sizeof uc);
    uc.dwStructSize = sizeof uc;
    wchar_t host[256] = {0}, path[2048] = {0};
    uc.lpszHostName = host; uc.dwHostNameLength = 255;
    uc.lpszUrlPath = path;  uc.dwUrlPathLength = 2047;

    int ok = 0;
    if (!WinHttpCrackUrl(wurl, 0, 0, &uc)) { free(wurl); return -1; }

    HINTERNET hS = WinHttpOpen(L"wubu-mv/1.0",
                               WINHTTP_ACCESS_TYPE_DEFAULT_PROXY,
                               WINHTTP_NO_PROXY_NAME, WINHTTP_NO_PROXY_BYPASS, 0);
    if (!hS) { free(wurl); return -1; }
    WinHttpSetTimeouts(hS, 15000, 15000, 30000, 30000);

    HINTERNET hC = WinHttpConnect(hS, host, uc.nPort, 0);
    if (hC) {
        /* `path` is already wide: WinHttpCrackUrl wrote into the wchar_t buffer above */
        DWORD flags = (uc.nScheme == INTERNET_SCHEME_HTTPS) ? WINHTTP_FLAG_SECURE : 0;
        wchar_t *wm = widen(method);
        HINTERNET hR = WinHttpOpenRequest(hC, wm, path, NULL, WINHTTP_NO_REFERER,
                                          WINHTTP_DEFAULT_ACCEPT_TYPES, flags);
        if (hR) {
            if (headers && *headers) {
                wchar_t *wh = widen(headers);
                WinHttpAddRequestHeaders(hR, wh, (DWORD)-1, WINHTTP_ADDREQ_FLAG_ADD);
                free(wh);
            }
            BOOL sent = WinHttpSendRequest(hR, WINHTTP_NO_ADDITIONAL_HEADERS, 0,
                                           body ? (LPVOID)body : WINHTTP_NO_REQUEST_DATA,
                                           (DWORD)body_len, (DWORD)body_len, 0);
            if (sent && WinHttpReceiveResponse(hR, NULL)) {
                DWORD code = 0, sz = sizeof code;
                WinHttpQueryHeaders(hR, WINHTTP_QUERY_STATUS_CODE | WINHTTP_QUERY_FLAG_NUMBER,
                                    WINHTTP_HEADER_NAME_BY_INDEX, &code, &sz, WINHTTP_NO_HEADER_INDEX);
                if (status) *status = (int)code;
                size_t cap = 65536, n = 0;
                char *buf = (char *)malloc(cap);
                for (;;) {
                    DWORD got = 0;
                    if (!WinHttpReadData(hR, buf + n, (DWORD)(cap - n - 1), &got)) break;
                    if (got == 0) break;
                    n += got;
                    if (n + 1 >= cap) { cap *= 2; buf = (char *)realloc(buf, cap); }
                }
                buf[n] = '\0';
                if (out) *out = buf; else free(buf);
                if (out_len) *out_len = n;
                ok = 1;
            }
            WinHttpCloseHandle(hR);
        }
        free(wm);
        WinHttpCloseHandle(hC);
    }
    WinHttpCloseHandle(hS);
    free(wurl);
    return ok ? 0 : -1;
}

int mv_download(const char *url, const char *path) {
    char *body = NULL;
    size_t len = 0;
    int st = 0;
    if (mv_http(url, "GET", NULL, NULL, 0, &body, &len, &st) != 0) return -1;
    FILE *f = fopen(path, "wb");
    if (!f) { free(body); return -1; }
    fwrite(body, 1, len, f);
    fclose(f);
    free(body);
    return len > 0 ? 0 : -1;
}

char *mv_read_file(const char *path, size_t *len) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *b = (char *)malloc((size_t)sz + 1);
    size_t g = fread(b, 1, (size_t)sz, f);
    b[g] = '\0';
    fclose(f);
    if (len) *len = g;
    return b;
}

char *mv_multipart(const char *field, const char *filename, const char *file_data,
                   size_t file_len, const char *boundary, size_t *out_len) {
    char head[512];
    int hn = snprintf(head, sizeof head,
        "--%s\r\nContent-Disposition: form-data; name=\"%s\"; filename=\"%s\"\r\n"
        "Content-Type: image/png\r\n\r\n",
        boundary, field, filename);
    char tail[64];
    int tn = snprintf(tail, sizeof tail, "\r\n--%s--\r\n", boundary);
    size_t total = (size_t)hn + file_len + (size_t)tn;
    char *b = (char *)malloc(total + 1);
    memcpy(b, head, (size_t)hn);
    memcpy(b + hn, file_data, file_len);
    memcpy(b + hn + file_len, tail, (size_t)tn);
    b[total] = '\0';
    if (out_len) *out_len = total;
    return b;
}

#else
#error "mvhttp is Windows-only (WinHTTP)"
#endif
