// e699ext.c -- exhaustive search for the i=3 case of Erdos #699 (d-form low-digit system).
//
// For n = 2^a * m (a >= 2, m odd), N_MIN <= n <= N, satisfying a candidate filter on
// A (= S-part of n), decide whether there is an even d with 0 <= d <= n-8 and
//     A | d,   q | d^2 - 1 for every S-prime-power q || n-1,   q | d(d^2-4) for every q || n-2.
// (d = k - j, j = (n-d)/2.)  This is the lowest-block Lucas/Kummer system of PROOF.md Lemma 1,
// rewritten in the d variable (claim (*), cross-checked by controls (a)-(c), see README.md).
// d = 0 is included (it can only occur when B = 1), so the search is a superset of (*).
//
// S = { p >= 5 : p | n(n-1)(n-2) } u { 3 if 9 divides one of n, n-1, n-2 }.   (-no3: 3 never in S.)
// Every low-digit solution is re-checked with the exact Kummer criterion v_p(C(n,j)) = 0 for all p in S.
//
// Arithmetic: n is held in unsigned __int128 for enumeration (N <= 2^100 enforced) and in GMP mpz
// for factoring / CRT.  Factoring: trial division + Pollard-Brent rho; every factorization is checked
// by multiplying back.  Primality: deterministic Miller-Rabin with the first 13 prime bases
// (correct for all x < 3317044064679887385961981 ~ 3.3e24, Sorenson-Webster 2015), cross-checked
// against GMP mpz_probab_prime_p (BPSW + MR); any disagreement aborts.  Above 3.3e24 we fall back
// to mpz_probab_prime_p(x,50) and count those calls in the summary ("nondet").
//
// Build: gcc -O2 -o e699ext e699ext.c -lgmp
// Usage: e699ext -N 1e24 [-nmin 8] [-filter new|old|none] [-no3 | -pmin P] [-shard i -nshards k] [-count] [-v]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include <gmp.h>

typedef unsigned __int128 u128;
typedef unsigned long long u64;

static int NO3 = 0; static unsigned long PMIN = 3; static int VERB = 0, COUNTONLY = 0;
enum { F_NEW, F_OLD, F_NONE };
static int FILT = F_NEW;

static void die(const char *s) { fprintf(stderr, "FATAL: %s\n", s); printf("FATAL: %s\n", s); exit(2); }

static u128 parse_u128(const char *s) {
  // accepts decimal digits, or forms like 1e24 / 3e20
  const char *e = strchr(s, 'e');
  if (e) {
    u128 mant = 0; for (const char *p = s; p < e; p++) { if (*p < '0' || *p > '9') die("bad number"); mant = mant * 10 + (*p - '0'); }
    int ex = atoi(e + 1); for (int i = 0; i < ex; i++) mant *= 10; return mant;
  }
  u128 r = 0; for (const char *p = s; *p; p++) { if (*p < '0' || *p > '9') die("bad number"); r = r * 10 + (*p - '0'); }
  return r;
}
static char *u128str(u128 x, char *buf) {
  char t[64]; int k = 0; if (!x) t[k++] = '0'; while (x) { t[k++] = '0' + (int)(x % 10); x /= 10; }
  for (int i = 0; i < k; i++) buf[i] = t[k - 1 - i];
  buf[k] = 0; return buf;
}
static void mpz_set_u128(mpz_t r, u128 x) {
  mpz_set_ui(r, (unsigned long)(x >> 64)); mpz_mul_2exp(r, r, 64); mpz_add_ui(r, r, (unsigned long)(u64)x);
}

/* ---------------- primality ---------------- */
static const unsigned long MRB[13] = {2,3,5,7,11,13,17,19,23,29,31,37,41};
static mpz_t SWB; static long long nondet = 0;
static int mr_det(const mpz_t x) {
  // assumes x odd, x > 41
  mpz_t d, y, xm1; mpz_inits(d, y, xm1, NULL);
  mpz_sub_ui(xm1, x, 1); unsigned long s = mpz_scan1(xm1, 0); mpz_tdiv_q_2exp(d, xm1, s);
  int ok = 1;
  for (int i = 0; i < 13 && ok; i++) {
    mpz_set_ui(y, MRB[i]); mpz_powm(y, y, d, x);
    if (mpz_cmp_ui(y, 1) == 0 || mpz_cmp(y, xm1) == 0) continue;
    int hit = 0;
    for (unsigned long r = 1; r < s; r++) { mpz_powm_ui(y, y, 2, x); if (mpz_cmp(y, xm1) == 0) { hit = 1; break; } }
    if (!hit) ok = 0;
  }
  mpz_clears(d, y, xm1, NULL); return ok;
}
static int is_prime(const mpz_t x) {
  if (mpz_cmp_ui(x, 2) < 0) return 0;
  for (int i = 0; i < 13; i++) if (mpz_divisible_ui_p(x, MRB[i])) return mpz_cmp_ui(x, MRB[i]) == 0;
  if (mpz_cmp_ui(x, 41 * 41) < 0) return 1;     // no prime factor <= 41
  int g = mpz_probab_prime_p(x, 25) > 0;
  if (mpz_cmp(x, SWB) < 0) {
    int r = mr_det(x);
    if (r != g) die("primality disagreement between deterministic MR and GMP");
    return r;
  }
  nondet++; return mpz_probab_prime_p(x, 50) > 0;
}

/* ---------------- factoring ---------------- */
typedef struct { mpz_t p; int e; } pfac;
#define MAXF 200
static pfac FL[MAXF]; static int nF = 0; static int FLinit = 0;
static void fl_reset(void) { if (!FLinit) { for (int i = 0; i < MAXF; i++) mpz_init(FL[i].p); FLinit = 1; } nF = 0; }
static void fl_add(const mpz_t p) {
  for (int i = 0; i < nF; i++) if (mpz_cmp(FL[i].p, p) == 0) { FL[i].e++; return; }
  if (nF >= MAXF) die("too many prime factors");
  mpz_set(FL[nF].p, p); FL[nF].e = 1; nF++;
}
static long long rho_iters = 0;
static void rho(mpz_t d, const mpz_t n) {
  mpz_t x, y, ys, q, t; mpz_inits(x, y, ys, q, t, NULL);
  for (unsigned long c = 1;; c++) {
    mpz_set_ui(y, 2 + c); mpz_set_ui(q, 1); mpz_set_ui(d, 1);
    unsigned long r = 1, m = 64;
    while (mpz_cmp_ui(d, 1) == 0) {
      mpz_set(x, y);
      for (unsigned long i = 0; i < r; i++) { mpz_mul(y, y, y); mpz_add_ui(y, y, c); mpz_mod(y, y, n); }
      unsigned long k = 0;
      while (k < r && mpz_cmp_ui(d, 1) == 0) {
        mpz_set(ys, y);
        unsigned long lim = (m < r - k) ? m : r - k;
        for (unsigned long i = 0; i < lim; i++) {
          mpz_mul(y, y, y); mpz_add_ui(y, y, c); mpz_mod(y, y, n);
          mpz_sub(t, x, y); mpz_mul(q, q, t); mpz_mod(q, q, n);
        }
        rho_iters += lim;
        mpz_gcd(d, q, n); k += m;
      }
      r <<= 1;
    }
    if (mpz_cmp(d, n) == 0) {
      do { mpz_mul(ys, ys, ys); mpz_add_ui(ys, ys, c); mpz_mod(ys, ys, n); mpz_sub(t, x, ys); mpz_gcd(d, t, n); }
      while (mpz_cmp_ui(d, 1) == 0);
    }
    if (mpz_cmp(d, n) != 0) break;
  }
  mpz_clears(x, y, ys, q, t, NULL);
}
static void factor_rec(const mpz_t x) {
  if (mpz_cmp_ui(x, 1) == 0) return;
  if (is_prime(x)) { fl_add(x); return; }
  mpz_t d, q; mpz_inits(d, q, NULL);
  if (mpz_perfect_square_p(x)) { mpz_sqrt(d, x); } else rho(d, x);
  mpz_divexact(q, x, d);
  factor_rec(d); factor_rec(q);
  mpz_clears(d, q, NULL);
}
static unsigned *SP; static int nSP;   // small primes for trial division
#define TDLIM 4096
static void factor_full(const mpz_t n0) {
  fl_reset();
  mpz_t x, p; mpz_inits(x, p, NULL); mpz_set(x, n0);
  for (int i = 0; i < nSP; i++) {
    unsigned pp = SP[i];
    if (mpz_divisible_ui_p(x, pp)) { mpz_set_ui(p, pp); do { fl_add(p); mpz_divexact_ui(x, x, pp); } while (mpz_divisible_ui_p(x, pp)); }
    if (mpz_cmp_ui(x, 1) == 0) break;
  }
  if (mpz_cmp_ui(x, 1) > 0) {
    if (mpz_cmp_ui(x, (unsigned long)TDLIM * TDLIM) < 0) { fl_add(x); }   // no factor < TDLIM  =>  prime
    else factor_rec(x);
  }
  // verify: product of prime powers == n0, every listed factor prime
  mpz_set_ui(x, 1);
  for (int i = 0; i < nF; i++) { if (!is_prime(FL[i].p)) die("non-prime factor"); mpz_pow_ui(p, FL[i].p, FL[i].e); mpz_mul(x, x, p); }
  if (mpz_cmp(x, n0) != 0) die("factorization does not multiply back");
  mpz_clears(x, p, NULL);
}

/* ---------------- per-candidate search ---------------- */
typedef struct { mpz_t q; int type; int nres; mpz_t res[3]; double w; } comp;   // type 1 = B (n-1), 2 = C (n-2)
#define MAXC 128
static comp CS[MAXC]; static int nC;
static mpz_t Sprimes[3 * MAXF]; static int nS;
static long long nlow = 0, nfull = 0, ncand = 0, totcombos = 0, maxcombos = 0;

static void add_S(const mpz_t p) { for (int i = 0; i < nS; i++) if (mpz_cmp(Sprimes[i], p) == 0) return; mpz_set(Sprimes[nS++], p); }

// collect S-prime-powers of x (= n - r) ; return the S-part in out
static void collect(const mpz_t x, int r, mpz_t Spart) {
  factor_full(x);
  mpz_set_ui(Spart, 1);
  for (int i = 0; i < nF; i++) {
    int ins = (mpz_cmp_ui(FL[i].p, 5) >= 0 && mpz_cmp_ui(FL[i].p, PMIN) >= 0) || (!NO3 && mpz_cmp_ui(FL[i].p, 3) == 0 && FL[i].e >= 2);
    if (!ins) continue;
    add_S(FL[i].p);
    if (r == 0) { mpz_t t; mpz_init(t); mpz_pow_ui(t, FL[i].p, FL[i].e); mpz_mul(Spart, Spart, t); mpz_clear(t); continue; }
    if (nC >= MAXC) die("too many comps");
    comp *c = &CS[nC++];
    mpz_pow_ui(c->q, FL[i].p, FL[i].e); mpz_mul(Spart, Spart, c->q);
    c->type = r;
    if (r == 1) { c->nres = 2; mpz_set_ui(c->res[0], 1); mpz_sub_ui(c->res[1], c->q, 1); }
    else { c->nres = 3; mpz_set_ui(c->res[0], 0); mpz_set_ui(c->res[1], 2); mpz_sub_ui(c->res[2], c->q, 2); }
    c->w = mpz_sizeinbase(c->q, 2) / log2((double)c->nres);
  }
}

// exact Kummer check: v_p(C(n,j)) == 0 for every p in S
static int kummer_ok(const mpz_t n, const mpz_t j) {
  mpz_t a, b, k; mpz_inits(a, b, k, NULL); mpz_sub(k, n, j);
  int ok = 1;
  for (int i = 0; i < nS && ok; i++) {
    // no carry when adding j and k base p
    mpz_set(a, j); mpz_set(b, k); mpz_t ra, rb; mpz_inits(ra, rb, NULL);
    while (mpz_sgn(a) || mpz_sgn(b)) {
      mpz_fdiv_qr(a, ra, a, Sprimes[i]); mpz_fdiv_qr(b, rb, b, Sprimes[i]);
      mpz_add(ra, ra, rb); if (mpz_cmp(ra, Sprimes[i]) >= 0) { ok = 0; break; }
    }
    mpz_clears(ra, rb, NULL);
  }
  mpz_clears(a, b, k, NULL); return ok;
}

static int cmpw(const void *x, const void *y) { double a = ((const comp *)x)->w, b = ((const comp *)y)->w; return (a < b) - (a > b); }

static void report(const mpz_t n, const mpz_t d) {
  mpz_t j; mpz_init(j); mpz_sub(j, n, d); mpz_tdiv_q_2exp(j, j, 1);
  nlow++;
  int full = kummer_ok(n, j);
  if (full) nfull++;
  gmp_printf("LOWDIGIT n=%Zd j=%Zd d=%Zd kummer_full=%d\n", n, j, d, full);
  if (full) gmp_printf("*** FULL COUNTEREXAMPLE CANDIDATE n=%Zd j=%Zd (verify with verify.py) ***\n", n, j);
  fflush(stdout); mpz_clear(j);
}

static void check(u128 n128) {
  static int init = 0; static mpz_t n, x, A, B, C, M, Q, T, r, dd, lim, Ni, e;
  static mpz_t term[MAXC][3], part[MAXC + 1];
  if (!init) {
    mpz_inits(n, x, A, B, C, M, Q, T, r, dd, lim, Ni, e, NULL);
    for (int i = 0; i < MAXC; i++) { mpz_init(CS[i].q); for (int t = 0; t < 3; t++) { mpz_init(CS[i].res[t]); mpz_init(term[i][t]); } }
    for (int i = 0; i <= MAXC; i++) mpz_init(part[i]);
    for (int i = 0; i < 3 * MAXF; i++) mpz_init(Sprimes[i]);
    init = 1;
  }
  mpz_set_u128(n, n128); nC = 0; nS = 0;
  // A: S-part of n
  mpz_set(x, n); mpz_tdiv_q_2exp(x, x, mpz_scan1(x, 0));
  collect(x, 0, A);
  mpz_sub_ui(x, n, 1); collect(x, 1, B);
  int nb = nC;
  mpz_sub_ui(x, n, 2); collect(x, 2, C);
  // consistency checks on T0,T1,T2 (true-S mode): T1 in {1,3}, T2 in {2,6}, 3 | T0 T1 T2 at most once
  if (!NO3) {
    mpz_sub_ui(x, n, 1); mpz_divexact(T, x, B); unsigned long t1 = mpz_get_ui(T);
    if (mpz_cmp_ui(T, 3) > 0 || (t1 != 1 && t1 != 3)) die("T1 not in {1,3}");
    mpz_sub_ui(x, n, 2); mpz_divexact(T, x, C); unsigned long t2 = mpz_get_ui(T);
    if (mpz_cmp_ui(T, 6) > 0 || (t2 != 2 && t2 != 6)) die("T2 not in {2,6}");
    if (t1 == 3 && t2 == 6) die("3 divides both T1 and T2");
  }
  (void)nb;
  if (VERB) gmp_printf("PARTS n=%Zd A=%Zd B=%Zd C=%Zd ncomp=%d\n", n, A, B, C, nC);
  // greedy selection: enumerate comps with best log(q)/log(#res) until A*Q > n
  qsort(CS, nC, sizeof(comp), cmpw);
  mpz_set(M, A); int ns = 0; long long combos = 1;
  while (ns < nC && mpz_cmp(M, n) <= 0) { mpz_mul(M, M, CS[ns].q); combos *= CS[ns].nres; ns++; }
  totcombos += combos; if (combos > maxcombos) maxcombos = combos;
  // CRT idempotents: residue 0 mod A, res mod q_i
  for (int i = 0; i < ns; i++) {
    mpz_divexact(Ni, M, CS[i].q);
    mpz_mod(e, Ni, CS[i].q); if (!mpz_invert(e, e, CS[i].q)) die("CRT invert");
    mpz_mul(e, e, Ni);   // e == 1 mod q_i, 0 mod others
    for (int t = 0; t < CS[i].nres; t++) { mpz_mul(term[i][t], e, CS[i].res[t]); mpz_mod(term[i][t], term[i][t], M); }
  }
  mpz_sub_ui(lim, n, 8);   // d <= n-8
  int idx[MAXC]; for (int i = 0; i < ns; i++) idx[i] = 0;
  mpz_set_ui(part[0], 0);
  int from = 0;
  for (;;) {
    for (int i = from; i < ns; i++) { mpz_add(part[i + 1], part[i], term[i][idx[i]]); if (mpz_cmp(part[i + 1], M) >= 0) mpz_sub(part[i + 1], part[i + 1], M); }
    // residue r = part[ns] mod M (M odd); smallest even representative, then step 2M
    mpz_set(dd, part[ns]); if (mpz_odd_p(dd)) mpz_add(dd, dd, M);
    while (mpz_cmp(dd, lim) <= 0) {
      int ok = 1;
      for (int i = ns; i < nC && ok; i++) {
        mpz_mod(r, dd, CS[i].q); int hit = 0;
        for (int t = 0; t < CS[i].nres; t++) if (mpz_cmp(r, CS[i].res[t]) == 0) { hit = 1; break; }
        ok = hit;
      }
      if (ok) report(n, dd);
      mpz_addmul_ui(dd, M, 2);
    }
    // odometer
    int i = ns - 1;
    while (i >= 0 && idx[i] == CS[i].nres - 1) { idx[i] = 0; i--; }
    if (i < 0) break;
    idx[i]++; from = i;
  }
}

/* ---------------- enumeration ---------------- */
static u128 A_of_m(u128 m) {
  if (NO3) { while (m % 3 == 0) m /= 3; return m; }
  if (m % 3 == 0 && (m / 3) % 3 != 0) return m / 3;
  return m;
}
// filter test, exact integer arithmetic (floor forms avoid overflow):
//   new:  A^4 <= 2n      <=>  A^3 <= floor(2n/A)
//   old:  A^3 <= 2.4n    <=>  5A^3 <= 12n  <=>  5A^2 <= floor(12n/A)
static int filt_ok(u128 A, u128 n) {
  if (FILT == F_NONE) return 1;
  if (FILT == F_NEW) { u128 q = (2 * n) / A; if (A > ((u128)1 << 40)) return 0; return A * A * A <= q; }
  u128 q = (12 * n) / A; if (A > ((u128)1 << 60)) return 0; return 5 * A * A <= q;
}
// m-loop break: A >= m/3 (A >= m if no3 or 3 does not divide m exactly once... use the weakest, A >= m/3)
//   new: (m/3)^4 > 2*2^a*m  <=  m^3 > 162*2^a  => all larger m fail
//   old: 5(m/3)^3 > 12*2^a*m <= 5 m^2 > 324*2^a
static int m_break(u128 m, u128 pa) {
  if (FILT == F_NONE || NO3) return 0;   // with -no3, A can be << m/3
  if (FILT == F_NEW) return m * m * m > 162 * pa;
  return 5 * m * m > 324 * pa;
}

int main(int argc, char **argv) {
  u128 N = 0, nmin = 8; long shard = 0, nshards = 1;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "-N")) N = parse_u128(argv[++i]);
    else if (!strcmp(argv[i], "-nmin")) nmin = parse_u128(argv[++i]);
    else if (!strcmp(argv[i], "-shard")) shard = atol(argv[++i]);
    else if (!strcmp(argv[i], "-nshards")) nshards = atol(argv[++i]);
    else if (!strcmp(argv[i], "-no3")) NO3 = 1;
    else if (!strcmp(argv[i], "-pmin")) { PMIN = strtoul(argv[++i], 0, 10); NO3 = 1; }   // relaxed control: S = primes >= PMIN (>=5)
    else if (!strcmp(argv[i], "-count")) COUNTONLY = 1;
    else if (!strcmp(argv[i], "-v")) VERB = 1;
    else if (!strcmp(argv[i], "-filter")) { i++; FILT = !strcmp(argv[i], "new") ? F_NEW : !strcmp(argv[i], "old") ? F_OLD : !strcmp(argv[i], "none") ? F_NONE : -1; if (FILT < 0) die("bad filter"); }
    else die("unknown arg");
  }
  if (N == 0) die("need -N");
  if (NO3 && FILT != F_NONE) die("-no3/-pmin are control modes and require -filter none");
  if (N > ((u128)1 << 100)) die("N too large");
  if (nmin < 8) nmin = 8;
  if (shard < 0 || shard >= nshards) die("bad shard");
  mpz_init_set_str(SWB, "3317044064679887385961981", 10);
  // small primes
  { static char comp_[TDLIM]; SP = malloc(sizeof(unsigned) * TDLIM); nSP = 0;
    for (unsigned p = 2; p < TDLIM; p++) if (!comp_[p]) { SP[nSP++] = p; for (unsigned q = p * p; q < TDLIM; q += p) comp_[q] = 1; } }
  clock_t t0 = clock();
  long long gidx = 0; u64 cx = 0, cs = 0;
  char b1[64], b2[64];
  for (int a = 2; a < 127; a++) {
    u128 pa = (u128)1 << a; if (pa > N) break;
    u128 mmax = N / pa;
    for (u128 m = 1; m <= mmax; m += 2) {
      if (m_break(m, pa)) break;
      u128 n = pa * m; if (n < nmin) continue;
      u128 A = A_of_m(m);
      if (!filt_ok(A, n)) continue;
      long long my = gidx++;
      if (my % nshards != shard) continue;
      ncand++; cx ^= (u64)n * 0x9E3779B97F4A7C15ULL; cs += (u64)n + (u64)(n >> 64);
      if (VERB) printf("CAND n=%s A=%s\n", u128str(n, b1), u128str(A, b2));
      if (!COUNTONLY) check(n);
      if (!COUNTONLY && (ncand & 0xffff) == 0) { fprintf(stderr, "progress cand=%lld a=%d t=%.1fs\n", ncand, a, (double)(clock() - t0) / CLOCKS_PER_SEC); }
    }
  }
  double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
  printf("SUMMARY N=%s nmin=%s filter=%s no3=%d pmin=%lu shard=%ld/%ld global_candidates=%lld candidates=%lld lowdigit_solutions=%lld full_solutions=%lld combos=%lld maxcombos=%lld rho_iters=%lld nondet_primality=%lld xorhash=%016llx sumhash=%016llx cpu=%.2fs\n",
         u128str(N, b1), u128str(nmin, b2), FILT == F_NEW ? "new" : FILT == F_OLD ? "old" : "none", NO3, PMIN, shard, nshards,
         gidx, ncand, nlow, nfull, totcombos, maxcombos, rho_iters, nondet, cx, cs, el);
  return 0;
}
