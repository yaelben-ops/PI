# Qodo (PR-Agent) configuration
# Place this file in the root of the repository's default branch.
#
# Note: Qodo has no "merge" setting. The closest capability is PR approval.
# To get an actual merge, pair this with the Git platform's own auto-merge
# (e.g. GitHub "Enable auto-merge" + a branch protection rule that requires
# an approving review), so Qodo's approval is what releases the merge.

[config]
# Lets a user approve a PR by commenting:  /review auto_approve
enable_comment_approval = true

# Master switch for criteria-based automatic approval
enable_auto_approval = true

# Approve automatically when estimated review effort is at or below this
# value (1-5). Lower = stricter. Remove the line to disable this criterion.
auto_approve_for_low_review_effort = 2

# Optional: also approve when the improve tool finds no code suggestions.
# auto_approve_for_no_suggestions = true

# Optional: block auto-approval unless the PR fully complies with its ticket.
# ensure_ticket_compliance = true
