# Constant Deviation in a Signed L-System

## Definition
Free group F(A,B), substitution A->B, B->aBBB, a->b, b->bbbA. L(k) is reduced length of k-th iterate of A: 1,1,4,13,39,108,289,763,2004,...

## Theorem
For k>=2, L(k)=Lambda(2k-1)+2 Lambda(2k-4)-4, Lambda Lucas numbers. Hence L(k)-3L(k-1)+L(k-2)=4 for k>=4 (values 2,2 at k=2,3).

## Proof sketch
Put x=aB, y=B, a free basis. Substitution becomes conjugation by y of positive substitution x->xy, y->yxy. Iterating, word is conjugate of a sign-coherent core (only a,B) by a positive conjugator; junctions do not cancel. Core length Lambda(2k-1); conjugator length Lambda(2k-4)-2 by telescoping odd Lucas sum. Total as stated. Constant -4 gives deviation 4.

## Verification
Python code deviation.py recomputes lengths by free reduction and matches formula for k=2..12.
