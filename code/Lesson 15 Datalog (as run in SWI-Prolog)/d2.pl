executed(p1). executed(p2). executed(p3).
approved(p1, ruth). approved(p1, eli).
approved(p2, ruth). approved(p2, ruth).
two_approvers(P) :- approved(P, A), approved(P, B), A \== B.
violation(P)     :- executed(P), \+ two_approvers(P).
