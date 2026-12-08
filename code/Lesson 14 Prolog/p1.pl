funded(avi,  loan1).
funded(noa,  loan1).
funded(dana, loan2).
borrower(loan1, dana).
borrower(loan2, omer).

exposed(Lender, Who) :-
    funded(Lender, Loan),
    borrower(Loan, Who).
