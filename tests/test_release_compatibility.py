from __future__ import annotations

import json
import unittest
from pathlib import Path

from release_v2 import resolve_account_id


class ReleaseCompatibilityTest(unittest.TestCase):
    def test_policy_required_legacy_customer_id_is_accepted(self) -> None:
        policy = json.loads(
            Path("release/compatibility.json").read_text(encoding="utf-8")
        )
        legacy_field = str(policy["legacy_field"])

        resolved = resolve_account_id({legacy_field: "customer-42"})

        self.assertEqual(
            resolved,
            "customer-42",
            msg=str(policy["invariant"]),
        )


if __name__ == "__main__":
    unittest.main()
