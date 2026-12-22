# Symmetric prime-pair sums

a(n) = number of distinct sums p_i + p_{n+1-i} over the first n primes.
Terms n=1..20: 1,1,2,2,2,3,3,3,3,3,4,3,5,6,6,6,6,6,6,5; a(100)=27, a(200)=48 (verified by our computation).

Evaluation 23 Dec 2026 (threshold: user accepts only >=7/10):
ChatGPT overall 5.8, OEIS 8; Claude 4.5, OEIS 6; Qwen4-Max 4.5, OEIS 8.
Improvements proposed: parity result, upper bound ~0.2831n via PNT, gap identity s_{i+1}-s_i=g_i-g_{n-i}, conjecture a(n) ~ Cn, large computation.
Verdict: below threshold as a paper; OEIS-plausible after extension. Deferred.
