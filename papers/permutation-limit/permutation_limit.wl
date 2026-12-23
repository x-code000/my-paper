(* Stable permutation differences (tested) *)
Print[Table[Sort[(FromDigits[Reverse[Range[n]]] - FromDigits /@ Permutations[Range[n]])/9], {n, 1, 5}]]
