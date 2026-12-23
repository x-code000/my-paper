(* Peak of the partition distribution by number of parts *)
Table[Max[Length /@ Split[Sort[Length /@ IntegerPartitions[n]]]], {n, 1, 30}]
Table[With[{r = Length /@ Split[Sort[Length /@ IntegerPartitions[n]]]},
  First[Flatten[Position[r, Max[r]]]]], {n, 1, 30}]
