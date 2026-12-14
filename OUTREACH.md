# Outreach log

| Date | Venue | Item | URL | Status |
|---|---|---|---|---|
| 2026-12-07 | teorth/erdosproblems (crowdsourced status DB behind erdosproblems.com tables) | formal_status Lean for #833, #834 | https://github.com/teorth/erdosproblems/pull/720 | closed by me same day: redundant — prior proofs in plby/lean-proofs and lefttosolve2/open-math-agents (#603, #833 already linked in teorth/erdosproblems#719) |

## 2026-12-08 (updated 2026-12-10 for p <= 41): Erdős #677 and #475 results (READY TO SEND, Gmail blocked: monitor to send)

Venue: teorth/erdosproblems CONTRIBUTING says search bounds belong in the commentary on erdosproblems.com,
and gives the email address below for that. The forum requires an account.
SENT 2026-12-08 by monitor (checked sent mail first: none). Previously blocked: the Gmail connector session had expired, so this could not be sent and earlier mail to this
address could not be checked. Before sending, check `in:sent to:erdosproblemsonline@gmail.com` so that
sibling sessions don't send duplicates.

To: erdosproblemsonline@gmail.com
Subject: Computational results on Erdős #677 and #475

Dear Dr Bloom,

Some computational results on Problems 677 and 475 that may be useful for the page commentary:

1. No m >= n+k with M(m,k) = M(n,k) exists for 0 <= n <= 10^7 and 3 <= k <= 40. The search covers all m:
   Farhi's lemma gives (m+1)·C(m+k,k-1) | M(m,k), which bounds m by about 0.36·k·n.
2. For 1 <= n <= 50,000, 2 <= k <= 20 and 2 <= l <= 6 (l != k), the only solutions of M(n,k) = M(m,l) with
   m >= n+k are the known ones: M(4,3)=M(13,2), M(3,4)=M(19,2), M(8,4)=M(43,2), M(153,3)=M(1363,2), plus
   the equivalent forms M(1,6)=M(2,5)=M(19,2)=420. There are none with l >= k in this range.

Code, method, positive controls and an independent cross-check:
https://github.com/Frostbyrne/erdos-lean/tree/main/search/erdos677

3. Problem 475 (Graham's rearrangement conjecture): I checked every A in F_p\{0} with 13 <= |A| <= p-4, one
   set per unit-scaling orbit, for every prime p <= 41 (27,259,817,918 classes at p = 41). Each has an ordering
   with distinct partial sums. Combined with the known |A| <= 12 and |A| >= p-3 cases, the conjecture holds for
   all p <= 41 (27,259,817,918 classes at p = 41; independently audited). Every count matches the exact Burnside number, and the run includes a
   negative control: https://github.com/Frostbyrne/erdos-lean/tree/main/search/erdos475

Disclosure: these searches were designed, run and independently re-verified by AI agents (Claude). The
results are finite verifications only, not a resolution.

Best regards

| 2026-12-10 | erdosproblemsonline@gmail.com | SHORT follow-up in the 2026-12-08 thread: #475 verified for p <= 41 (27,259,817,918 classes); the full draft note superseded; DOI linked | sent by monitor |

## 2026-12-12: literature sweep, blocked step (for the monitor)
- **What was blocked:** a permission check stopped this session from fetching erdosproblems.com problem and discussion pages. The site's robots.txt disallows AI crawlers, and the block was not retried or worked around.
- **Checks completed:** surviving candidates were checked against the fc reference lists, teorth/erdosproblems issues and PRs, and Tao's wiki (frozen 2026-06-30).
- **What a human must do:** read each problem's discussion thread (https://www.erdosproblems.com/forum/discuss/N) for every entry in search/LITERATURE.md marked "site thread unchecked" before submitting.
- **Why this matters:** in the first 7 candidates checked by hand, 5 were already reported in those threads.
| 2026-12-14 | erdosproblemsonline@gmail.com | Final short follow-up in the 2026-12-08 thread: #475 verified for p <= 43 (104,300,983,649 classes, audited by the monitor); says no more updates unless something changes | sent by monitor |

## 2026-12-14: Erdős #699, case i = 3 (READY TO SEND, Gmail blocked: monitor to send as a short reply in the existing thread)

The forum has suspended new comments, so per teorth/erdosproblems CONTRIBUTING this goes to the maintainer's email.

Subject: Erdős #699: the case i = 3

Dear Dr Bloom,

A short note on Problem 699, case i = 3 (whether gcd(C(n,3), C(n,j)) can be a power of 2 for 4 <= j <= n/2).

Applying Kummer's theorem to the lowest digits of n, n-1 and n-2 gives the following. Any such counterexample
needs 4 | n, and the odd part A of n (with one factor of 3 removed) must satisfy A^3 <= n^3/(2√3(n-1)(n-2)),
which is O(n^{1/3}). So no counterexample exists for odd n or for n ≡ 2 mod 4. An exhaustive search of the
remaining candidates finds none with n <= 10^18. The previous computational range was 10^7.

Proof, code and an independent verification:
https://github.com/Frostbyrne/erdos-lean/tree/main/search/erdos699

Disclosure: this was derived and checked by AI agents (Claude), with a separate agent verifying the proof
and the computation. It is a partial result only.

Best regards
