# Pigeonhole + numbers: prime-pair sum collision excess
Definition: a(n)= number of unordered prime pairs p<q<2n minus number of distinct sums p+q.
Terms n=2..21: 0,0,0,0,0,2,2,4,7,7,11,11,11,16,20,20,20,27,27,33 (verified by direct computation).
Cross-check 22-23 Dec 2026 (ChatGPT, Claude, DeepSeek, Qwen4-Max) with detailed 1-10 scoring:
overall ChatGPT 6.4, Claude 4.2, DeepSeek 3.4, Qwen 3.3. Verdict: do not submit to OEIS in this form;
it is a direct transform related to A049880. Promising refinement: D(n), even integers not representable
as p+q with distinct odd primes below 2n. Benefit outside mathematics: none proven.

Refinement D(n) (Qwen proposal): even integers in [8,P+Q] not representable as p+q, distinct odd primes p<q<2n.
Terms n=2..21: 0,0,0,0,0,1,1,1,1,1,1,1,1,3,2,2,2,3,3,3 verified by our computation.
Evaluation: ChatGPT overall 4.3/10, OEIS suitability 7/10; Claude overall 3/10, OEIS 4/10.
Improvements: start n=3, re-index by number of odd primes, study missing set, extend terms, compare A334810.
