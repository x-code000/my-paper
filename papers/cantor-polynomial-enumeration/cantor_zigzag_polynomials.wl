zigzag[a_] := If[a >= 0, 2 a, -2 a - 1];
unzigzag[b_] := If[EvenQ[b], b/2, -(b + 1)/2];
zigzagNonzero[a_] := If[a > 0, 2 a - 2, -2 a - 1];
unzigzagNonzero[b_] := If[EvenQ[b], b/2 + 1, -(b + 1)/2];
interleave[seq_] := Module[{k = Length[seq]},
  Sum[If[BitGet[seq[[i]], j] == 1, 2^(j k + i - 1), 0],
    {i, k}, {j, 0, Max[IntegerLength[#, 2] & /@ seq]}]];
deinterleave[t_, k_] :=
  Table[Sum[If[BitGet[t, j k + i - 1] == 1, 2^j, 0],
    {j, 0, IntegerLength[t, 2]}], {i, k}];
encode[c_List] := Module[{cc = c, d, seq},
  While[Length[cc] > 1 && Last[cc] == 0, cc = Most[cc]];
  If[cc == {0}, 1,
    d = Length[cc] - 1;
    seq = Join[zigzag /@ Most[cc], {zigzagNonzero[Last[cc]]}];
    2^d (2 interleave[seq] + 1) + 1]];
decode[n_] := If[n == 1, {0},
  Module[{d = IntegerExponent[n - 1, 2], t, seq},
    t = ((n - 1)/2^d - 1)/2;
    seq = deinterleave[t, d + 1];
    Join[unzigzag /@ Most[seq], {unzigzagNonzero[Last[seq]]}]]];
{Table[decode[n], {n, 1, 20}],
 encode /@ {{0}, {1}, {-1}, {1, 1}, {-3, 2, -1}, {0, 0, 0, 0, 6}},
 decode /@ {100, 10^6},
 And @@ Table[encode[decode[n]] == n, {n, 1, 5000}]}
