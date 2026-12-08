package megaloans.tools

default allow := false

allow if {
    input.tool == "postpone_repayment"
    input.days <= 30
}

allow if {
    input.tool == "waive_fee"
    input.amount <= data.limits.waive_fee
    input.approved_by != input.requested_by
}
