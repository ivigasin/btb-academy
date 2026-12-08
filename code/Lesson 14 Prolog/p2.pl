step(requested, approved).
step(requested, rejected).
step(approved,  paid_out).
step(requested, paid_out).        % the bug

path(S, S, [S]).
path(S, T, [S|Rest]) :-
    step(S, Next),
    path(Next, T, Rest).

skips_approval(P) :-
    path(requested, paid_out, P),
    \+ member(approved, P).
