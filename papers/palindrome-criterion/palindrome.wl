(* Palindrome criterion - Wolfram Language check
   Status 2026-12-27: TESTED locally with Wolfram Engine 15.0.
   Result: {"", "BAbbbaBB"} *)

flip[w_] := StringReplace[w, {"A" -> "a", "a" -> "A", "B" -> "b", "b" -> "B"}]
red[w_] := FixedPoint[StringReplace[#, {"Aa" -> "", "aA" -> "", "Bb" -> "", "bB" -> ""}] &, w]
{red["ABAaba"], red["BAbbbaBB"]}
