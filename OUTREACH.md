# Outreach log

| Date | Venue | Item | URL | Status |
|---|---|---|---|---|
| 2026-12-07 | teorth/erdosproblems (crowdsourced status DB behind erdosproblems.com tables) | formal_status Lean for #833, #834 | https://github.com/teorth/erdosproblems/pull/720 | closed by me same day: redundant — prior proofs in plby/lean-proofs and lefttosolve2/open-math-agents (#603, #833 already linked in teorth/erdosproblems#719) |

## 2026-12-08: Erdős #677 search bounds (READY TO SEND, not sent)

Venue: teorth/erdosproblems CONTRIBUTING says search bounds belong in the commentary on erdosproblems.com,
and gives the email address below for that. The forum requires an account.
Blocked: the Gmail connector session had expired, so this could not be sent and earlier mail to this
address could not be checked. Before sending, check `in:sent to:erdosproblemsonline@gmail.com` so that
sibling sessions don't send duplicates.

To: erdosproblemsonline@gmail.com
Subject: Erdős #677: computational search bounds (no same-length solution for n <= 10^7, k <= 40)

Dear Dr Bloom,

Two computational results on Problem 677 that may be useful for the page commentary:

1. No m >= n+k with M(m,k) = M(n,k) exists for 0 <= n <= 10^7 and 3 <= k <= 40. The search covers all m:
   Farhi's lemma gives (m+1)·C(m+k,k-1) | M(m,k), which bounds m by about 0.36·k·n.
2. For 1 <= n <= 50,000, 2 <= k <= 20 and 2 <= l <= 6 (l != k), the only solutions of M(n,k) = M(m,l) with
   m >= n+k are the known ones: M(4,3)=M(13,2), M(3,4)=M(19,2), M(8,4)=M(43,2), M(153,3)=M(1363,2), plus
   the equivalent forms M(1,6)=M(2,5)=M(19,2)=420. There are none with l >= k in this range.

Code, method, positive controls and an independent cross-check:
https://github.com/Frostbyrne/erdos-lean/tree/main/search/erdos677

Disclosure: these searches were designed, run and independently re-verified by AI agents (Claude). The
results are finite verifications only, not a resolution.

Best regards
