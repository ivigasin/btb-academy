package megaloans.tools

test_big_waiver_has_two_reasons if {
    count(deny) == 2 with input as {"tool": "waive_fee", "amount": 80}
        with data.limits as {"waive_fee": 50}
}

test_postpone_allowed if {
    allow with input as {"tool": "postpone_repayment", "days": 14}
}

test_unknown_tool_denied if {
    not allow with input as {"tool": "delete_loan"}
}
