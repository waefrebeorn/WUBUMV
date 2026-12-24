/* mir_features.c — audio feature extraction (MFCC/chroma/centroid/rolloff/
 * contrast/per-beat loudness-RMS/tempogram) (C11). */
#include <math.h>
#include <stdlib.h>
#include <string.h>

#include "mir_const.h"
#include "mir_fft.h"
#include "mir_util.h"
#include "mir_wav.h"
#include "mir_stft.h"
#include "mir_features.h"

static const double LOUD_EDGES[6] = { 20.0, 150.0, 400.0, 3200.0, 7000.0, 22000.0 };

double *mir_rms_env(const MirWav *w, size_t nframes)
{
    int sr = mir_wav_sr(w);
    const int16_t *pcm = mir_wav_pcm(w);
    size_t n = mir_wav_n(w);
    double *rms = malloc(nframes * sizeof(double));
    if (!rms) mir_die("oom");
    for (size_t fi = 0; fi < nframes; fi++) {
        long centre = (long)fi * HOP;
        double ss = 0.0;
        for (int i = 0; i < FRAME; i++) {
            long s = centre - FRAME / 2 + i;
            double v = (s >= 0 && (size_t)s < n) ? pcm[s] / 32768.0 : 0.0;
            ss += v * v;
        }
        rms[fi] = sqrt(ss / FRAME);
    }
    (void)sr;
    return rms;
}

/* Slaney mel scale (librosa.filters.mel, htk=False). */
static double hz_to_mel_slaney(double f)
{
    const double logstep = log(6.4) / 27.0;
    if (f < 1000.0) return f / (200.0 / 3.0);
    return 15.0 + log(f / 1000.0) / logstep;
}
static double mel_to_hz_slaney(double m)
{
    const double logstep = log(6.4) / 27.0;
    if (m < 15.0) return m * (200.0 / 3.0);
    return 1000.0 * exp((m - 15.0) * logstep);
}

/* Sparse mel filterbank: filter m has bins [start, start+count), weights. */
typedef struct { int start; int count; double *w; } MelFilter;
typedef struct { MelFilter f[N_MELS]; } MelBank;

static MelBank mel_bank(double sr, double fmin, double fmax)
{
    MelBank bank;
    double mel_lo = hz_to_mel_slaney(fmin), mel_hi = hz_to_mel_slaney(fmax);
    double mel_f[N_MELS + 2];
    for (int i = 0; i < N_MELS + 2; i++)
        mel_f[i] = mel_to_hz_slaney(mel_lo + (mel_hi - mel_lo) * i / (N_MELS + 1));
    double bin_hz = sr / FRAME;
    for (int m = 0; m < N_MELS; m++) {
        double lo = mel_f[m], mid = mel_f[m + 1], hi = mel_f[m + 2];
        double fdiff_lo = mid - lo, fdiff_hi = hi - mid;
        double enorm = 2.0 / (hi - lo); /* Slaney norm */
        int start = -1, end = -1;
        double tmp[NBINS];
        for (int b = 0; b < NBINS; b++) {
            double f = b * bin_hz;
            double lower = (f - lo) / fdiff_lo;
            double upper = (hi - f) / fdiff_hi;
            double wgt = lower < upper ? lower : upper;
            if (wgt < 0.0) wgt = 0.0;
            wgt *= enorm;
            tmp[b] = wgt;
            if (wgt > 0.0) { if (start < 0) start = b; end = b; }
        }
        if (start < 0) { start = 0; end = -1; }
        bank.f[m].start = start;
        bank.f[m].count = (end >= start) ? end - start + 1 : 0;
        bank.f[m].w = malloc((size_t)(bank.f[m].count > 0 ? bank.f[m].count : 1) * sizeof(double));
        if (!bank.f[m].w) mir_die("oom");
        for (int i = 0; i < bank.f[m].count; i++) bank.f[m].w[i] = tmp[start + i];
    }
    return bank;
}

static void free_mel_bank(MelBank *bank)
{
    for (int m = 0; m < N_MELS; m++) free(bank->f[m].w);
}

/* MFCC (librosa.feature.mfcc, n_mfcc=13, DCT-II ortho). */
double *mir_mfcc_feat(const MirMag *mg, double sr)
{
    size_t nframes = mir_mag_frames(mg);
    const double *mag = mir_mag_data(mg);
    double *powspec = mir_power_spec(mg);
    MelBank bank = mel_bank(sr, 0.0, sr / 2.0);
    double *mel = malloc((size_t)N_MELS * nframes * sizeof(double));
    if (!mel) mir_die("oom");
    for (size_t t = 0; t < nframes; t++) {
        const double *p = powspec + t * NBINS;
        for (int m = 0; m < N_MELS; m++) {
            double s = 0.0;
            MelFilter *flt = &bank.f[m];
            for (int i = 0; i < flt->count; i++)
                s += flt->w[i] * p[flt->start + i];
            mel[(size_t)m * nframes + t] = s;
        }
    }
    double *logmel = malloc((size_t)N_MELS * nframes * sizeof(double));
    if (!logmel) mir_die("oom");
    double mx = -1e100;
    for (size_t i = 0; i < (size_t)N_MELS * nframes; i++) {
        logmel[i] = 10.0 * log10(fmax(mel[i], 1e-10)); /* ref = 1.0 */
        if (logmel[i] > mx) mx = logmel[i];
    }
    double floor_db = mx - 80.0;
    for (size_t i = 0; i < (size_t)N_MELS * nframes; i++)
        if (logmel[i] < floor_db) logmel[i] = floor_db;
    free(mel);
    /* DCT-II ortho, first N_MFCC rows */
    static double dct_cos[N_MFCC][N_MELS];
    static int dct_init = 0;
    if (!dct_init) {
        for (int k = 0; k < N_MFCC; k++)
            for (int n = 0; n < N_MELS; n++)
                dct_cos[k][n] = cos(M_PI * k * (2 * n + 1) / (2.0 * N_MELS));
        dct_init = 1;
    }
    double *out = malloc((size_t)N_MFCC * nframes * sizeof(double));
    if (!out) mir_die("oom");
    for (int k = 0; k < N_MFCC; k++) {
        double scale = (k == 0) ? sqrt(1.0 / N_MELS) : sqrt(2.0 / N_MELS);
        for (size_t t = 0; t < nframes; t++) {
            double s = 0.0;
            for (int n = 0; n < N_MELS; n++)
                s += logmel[(size_t)n * nframes + t] * dct_cos[k][n];
            out[(size_t)k * nframes + t] = s * scale;
        }
    }
    free(logmel);
    free_mel_bank(&bank);
    free(powspec);
    (void)mag;
    return out;
}

/* Chroma filterbank (librosa.filters.chroma, tuning=0). */
static double *chroma_bank(double sr)
{
    double *fb = calloc((size_t)N_CHROMA * NBINS, sizeof(double));
    if (!fb) mir_die("oom");
    double frqbins[FRAME];
    double bin_hz = sr / FRAME;
    frqbins[0] = (double)N_CHROMA * log2(bin_hz / 27.5) - 1.5 * N_CHROMA;
    for (int c = 1; c < FRAME; c++)
        frqbins[c] = (double)N_CHROMA * log2(c * bin_hz / 27.5);
    double binwidth[FRAME];
    for (int c = 0; c < FRAME - 1; c++) {
        double d = frqbins[c + 1] - frqbins[c];
        binwidth[c] = d > 1.0 ? d : 1.0;
    }
    binwidth[FRAME - 1] = 1.0;
    double wts[N_CHROMA][FRAME];
    for (int j = 0; j < N_CHROMA; j++) {
        for (int c = 0; c < FRAME; c++) {
            double x = frqbins[c] - j + (double)N_CHROMA / 2 + 10.0 * N_CHROMA;
            double d = fmod(x, (double)N_CHROMA) - (double)N_CHROMA / 2;
            double g = 2.0 * d / binwidth[c];
            wts[j][c] = exp(-0.5 * g * g);
        }
    }
    for (int c = 0; c < FRAME; c++) {
        double nrm = 0.0;
        for (int j = 0; j < N_CHROMA; j++) nrm += wts[j][c] * wts[j][c];
        nrm = sqrt(nrm);
        if (nrm > 0.0)
            for (int j = 0; j < N_CHROMA; j++) wts[j][c] /= nrm;
        double oct = exp(-0.5 * pow((frqbins[c] / N_CHROMA - 5.0) / 2.0, 2.0));
        for (int j = 0; j < N_CHROMA; j++) wts[j][c] *= oct;
    }
    for (int j = 0; j < N_CHROMA; j++)
        for (int b = 0; b < NBINS; b++)
            fb[(size_t)j * NBINS + b] = wts[(j + 3) % N_CHROMA][b]; /* roll -3 */
    return fb;
}

double *mir_chroma_feat(const MirMag *mg, double sr)
{
    size_t nframes = mir_mag_frames(mg);
    const double *mag = mir_mag_data(mg);
    double *fb = chroma_bank(sr);
    double *out = malloc((size_t)N_CHROMA * nframes * sizeof(double));
    if (!out) mir_die("oom");
    for (size_t t = 0; t < nframes; t++) {
        const double *mrow = mag + t * NBINS;
        double mx = 0.0;
        for (int j = 0; j < N_CHROMA; j++) {
            double s = 0.0;
            const double *row = fb + (size_t)j * NBINS;
            for (int b = 0; b < NBINS; b++) s += row[b] * mrow[b];
            out[(size_t)j * nframes + t] = s;
            if (fabs(s) > mx) mx = fabs(s);
        }
        if (mx > 0.0)
            for (int j = 0; j < N_CHROMA; j++) out[(size_t)j * nframes + t] /= mx;
    }
    free(fb);
    (void)mag;
    return out;
}

void mir_centroid_rolloff(const MirMag *mg, double sr, double *cent, double *roll)
{
    size_t nframes = mir_mag_frames(mg);
    const double *mag = mir_mag_data(mg);
    double bin_hz = sr / FRAME;
    for (size_t t = 0; t < nframes; t++) {
        const double *mrow = mag + t * NBINS;
        double tot = 0.0, wsum = 0.0;
        for (int b = 0; b < NBINS; b++) { tot += mrow[b]; wsum += b * bin_hz * mrow[b]; }
        cent[t] = (tot > 0.0) ? wsum / tot : 0.0;
        double thr = 0.85 * tot, cum = 0.0, r = 0.0;
        for (int b = 0; b < NBINS; b++) {
            cum += mrow[b];
            if (cum >= thr) { r = b * bin_hz; break; }
        }
        roll[t] = r;
    }
}

double *mir_contrast_feat(const MirMag *mg, double sr)
{
    size_t nframes = mir_mag_frames(mg);
    const double *mag = mir_mag_data(mg);
    double bin_hz = sr / FRAME;
    double octa[N_CONTRAST_BANDS + 2];
    octa[0] = 0.0;
    for (int k = 1; k <= N_CONTRAST_BANDS + 1; k++) octa[k] = 200.0 * pow(2.0, k - 1);
    double *out = malloc((size_t)(N_CONTRAST_BANDS + 1) * nframes * sizeof(double));
    if (!out) mir_die("oom");
    int band_bins[N_CONTRAST_BANDS + 1][NBINS];
    int band_cnt[N_CONTRAST_BANDS + 1];
    int band_idx[N_CONTRAST_BANDS + 1];
    for (int k = 0; k <= N_CONTRAST_BANDS; k++) {
        double f_lo = octa[k], f_hi = octa[k + 1];
        int cnt = 0;
        for (int b = 0; b < NBINS; b++) {
            double f = b * bin_hz;
            if (f >= f_lo && f <= f_hi) band_bins[k][cnt++] = b;
        }
        if (k > 0 && cnt > 0) {
            memmove(band_bins[k] + 1, band_bins[k], (size_t)cnt * sizeof(int));
            band_bins[k][0] = band_bins[k][1] - 1;
            cnt++;
        }
        if (k == N_CONTRAST_BANDS) {
            for (int b = band_bins[k][cnt - 1] + 1; b < NBINS; b++) band_bins[k][cnt++] = b;
        }
        band_cnt[k] = cnt;
        int idx = (int)rint(0.02 * cnt);
        if (idx < 1) idx = 1;
        band_idx[k] = idx;
    }
    double *peak_db = malloc((size_t)(N_CONTRAST_BANDS + 1) * nframes * sizeof(double));
    double *valley_db = malloc((size_t)(N_CONTRAST_BANDS + 1) * nframes * sizeof(double));
    if (!peak_db || !valley_db) mir_die("oom");
    double scratch[NBINS];
    for (int k = 0; k <= N_CONTRAST_BANDS; k++) {
        int sub = (k < N_CONTRAST_BANDS) ? band_cnt[k] - 1 : band_cnt[k];
        int idx = band_idx[k];
        for (size_t t = 0; t < nframes; t++) {
            const double *mrow = mag + t * NBINS;
            for (int i = 0; i < sub; i++) scratch[i] = mrow[band_bins[k][i]];
            qsort(scratch, (size_t)sub, sizeof(double), mir_cmp_double);
            double valley = 0.0, peak = 0.0;
            for (int i = 0; i < idx; i++) valley += scratch[i];
            for (int i = 0; i < idx; i++) peak += scratch[sub - 1 - i];
            valley /= idx; peak /= idx;
            peak_db[(size_t)k * nframes + t] = 10.0 * log10(fmax(peak, 1e-10));
            valley_db[(size_t)k * nframes + t] = 10.0 * log10(fmax(valley, 1e-10));
        }
    }
    double mxp = -1e100, mxv = -1e100;
    for (size_t i = 0; i < (size_t)(N_CONTRAST_BANDS + 1) * nframes; i++) {
        if (peak_db[i] > mxp) mxp = peak_db[i];
        if (valley_db[i] > mxv) mxv = valley_db[i];
    }
    for (size_t i = 0; i < (size_t)(N_CONTRAST_BANDS + 1) * nframes; i++) {
        double p = peak_db[i], v = valley_db[i];
        if (p < mxp - 80.0) p = mxp - 80.0;
        if (v < mxv - 80.0) v = mxv - 80.0;
        out[i] = p - v;
    }
    free(peak_db); free(valley_db);
    return out;
}

void mir_per_beat_features(const MirMag *mg, const double *powspec,
                           const double *rms, const double *beats,
                           size_t nbeats, double hop_s, double sr,
                           double *loud, double *beat_rms)
{
    size_t nframes = mir_mag_frames(mg);
    double bin_hz = sr / FRAME;
    for (size_t i = 0; i < nbeats; i++) {
        size_t f0 = (size_t)llround(beats[i] / hop_s);
        size_t f1 = (i + 1 < nbeats) ? (size_t)llround(beats[i + 1] / hop_s) : nframes;
        if (f0 > nframes) f0 = nframes;
        if (f1 > nframes) f1 = nframes;
        if (f1 <= f0) f1 = f0 + 1 > nframes ? nframes : f0 + 1;
        double seg_rms2 = 0.0;
        double sums[N_LOUD_BANDS];
        for (int b = 0; b < N_LOUD_BANDS; b++) sums[b] = 0.0;
        for (size_t t = f0; t < f1; t++) {
            seg_rms2 += rms[t] * rms[t];
            const double *p = powspec + t * NBINS;
            for (int b = 0; b < NBINS; b++) {
                double v = p[b];
                sums[0] += v;
                double f = b * bin_hz;
                for (int band = 0; band < N_LOUD_BANDS - 1; band++)
                    if (f >= LOUD_EDGES[band] && f < LOUD_EDGES[band + 1])
                        sums[band + 1] += v;
            }
        }
        for (int b = 0; b < N_LOUD_BANDS; b++)
            loud[(size_t)b * nbeats + i] = 10.0 * log10(fmax(sums[b], 1e-12));
        beat_rms[i] = sqrt(seg_rms2 / (double)(f1 - f0));
    }
}

double *mir_tempogram_feat(const double *flux, size_t nframes)
{
    int pad = TEMP_WIN / 2;
    size_t plen = nframes + TEMP_WIN;
    double *padded = malloc(plen * sizeof(double));
    if (!padded) mir_die("oom");
    for (int i = 0; i < pad; i++) padded[i] = flux[0] * (i + 1) / (double)pad;
    memcpy(padded + pad, flux, nframes * sizeof(double));
    for (int j = 0; j < pad; j++)
        padded[pad + nframes + j] = flux[nframes - 1] * (pad - 1 - j) / (double)pad;
    double win[TEMP_WIN];
    for (int i = 0; i < TEMP_WIN; i++)
        win[i] = 0.5 * (1.0 - cos(2.0 * M_PI * i / TEMP_WIN));
    double *out = malloc((size_t)TEMP_WIN * nframes * sizeof(double));
    if (!out) mir_die("oom");
    double complex spec[TEMP_NFFT];
    for (size_t t = 0; t < nframes; t++) {
        for (int i = 0; i < TEMP_NFFT; i++) spec[i] = 0.0;
        for (int k = 0; k < TEMP_WIN; k++)
            spec[k] = padded[t + k] * win[k];
        mir_fft(spec, TEMP_NFFT);
        for (int i = 0; i < TEMP_NFFT; i++)
            spec[i] = creal(spec[i]) * creal(spec[i]) + cimag(spec[i]) * cimag(spec[i]);
        mir_ifft(spec, TEMP_NFFT);
        double mx = 0.0;
        for (int lag = 0; lag < TEMP_WIN; lag++) {
            double v = creal(spec[lag]);
            out[(size_t)lag * nframes + t] = v;
            if (fabs(v) > mx) mx = fabs(v);
        }
        if (mx > 0.0)
            for (int lag = 0; lag < TEMP_WIN; lag++) out[(size_t)lag * nframes + t] /= mx;
    }
    free(padded);
    return out;
}