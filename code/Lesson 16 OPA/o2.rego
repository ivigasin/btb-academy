package megaloans.tools

deny contains msg if {
    input.tool == "waive_fee"
    input.amount > data.limits.waive_fee
    msg := "fee waiver is over the limit"
}

deny contains msg if {
    input.tool == "waive_fee"
    not input.approved_by
    msg := "fee waiver needs an approver"
}
