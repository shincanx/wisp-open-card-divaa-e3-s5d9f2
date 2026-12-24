(for n 2..99 (if (all (fn d (!= (% n d) 0)) 2..(sqrt n)) (print n)))
