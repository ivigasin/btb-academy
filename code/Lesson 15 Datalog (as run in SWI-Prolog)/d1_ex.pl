:- table reaches/2.
:- dynamic exposed/2.
exposed(avi, dana).  exposed(dana, omer).
exposed(omer, avi).  exposed(noa, dana).
reaches(A, B) :- exposed(A, B).
reaches(A, C) :- reaches(A, B), exposed(B, C).
circular(A)   :- reaches(A, A).
mutual(A, B)  :- reaches(A, B), reaches(B, A), A @< B.
