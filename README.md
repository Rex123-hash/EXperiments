# Reflow Release V2 proof fixture

This controlled canonical repository contains a reproducible compatibility defect before any
Reflow recovery action occurs. Release policy requires legacy `customerId` requests to remain
accepted through V2, while the candidate implementation accepts only `accountId`.

Reflow does not modify the package, policy, or test. Publishing a prerelease asks GitHub Actions
to install, compile, and independently validate this existing release-candidate state.
