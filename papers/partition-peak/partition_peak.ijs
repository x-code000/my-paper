NB. Peak value of partitions of n by number of parts (tested)
tri=: 3 : 0
 N=. y
 p=. ((>:N),>:N) $ 0
 p=. 1 (<0 0)} p
 for_part. >:i.N do.
  for_s. part + i. >:N-part do.
   for_k. >:i.N do.
    v=. ((<s,k){p) + (<(s-part),k-1){p
    p=. v (<s,k)} p
   end.
  end.
 end.
 p
)
p=. tri 30
echo }. >./"1 p
exit 0
