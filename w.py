import unittest
from datetime import datetime


class InsuranceSystem:

    def __init__(self):

        self.policies = {
            "POL1001": {
                "customer": "C001",
                "type": "Health",
                "start": "2026-01-01",
                "coverage": 500000,
                "deductible": 10000
            },

            "POL1002": {
                "customer": "C002",
                "type": "Vehicle",
                "start": "2026-01-01",
                "coverage": 300000,
                "deductible": 5000
            }
        }

    def date(self, value):

        try:
            return datetime.strptime(
                value,
                "%Y-%m-%d"
            )

        except ValueError:
            return None

    def claim(
            self,
            policy,
            customer,
            policy_type,
            amount,
            policy_start,
            incident_date,
            previous_claims,
            documents):

        # Invalid policy
        if policy not in self.policies:
            return "Invalid policy number"

        data = self.policies[policy]

        # Customer validation
        if customer != data["customer"]:
            return "Invalid customer"

        # Policy type validation
        if policy_type != data["type"]:
            return "Invalid policy type"

        start = self.date(policy_start)
        incident = self.date(incident_date)

        # Invalid incident date
        if incident is None:
            return "Invalid incident date"

        # Claim before policy
        if incident < start:
            return "Claim before policy start"

        # Expired policy
        today = datetime.now()

        if (today - start).days > 365:
            return "Expired policy"

        # Invalid claim
        if amount <= 0:
            return "Invalid claim amount"

        coverage = data["coverage"]

        # Fraud indicators
        fraud_score = 0

        if previous_claims >= 3:
            fraud_score += 25

        if amount > coverage:
            fraud_score += 30

        days = (incident - start).days

        if 0 <= days <= 7:
            fraud_score += 25

        if documents.lower() != "yes":
            fraud_score += 20

        # Fraud suspected
        if fraud_score >= 50:
            return "FRAUD SUSPECTED"

        # Excessive amount
        if amount > coverage:
            return "MANUAL REVIEW"

        # Missing documents
        if documents.lower() != "yes":
            return "MANUAL REVIEW"

        return "APPROVED"


class InsuranceClaimQA(unittest.TestCase):

    def setUp(self):

        self.insurance = InsuranceSystem()

    # 1. Expired Policy
    def test_expired_policy(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            50000,
            "2024-01-01",
            "2025-01-10",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "Expired policy"
        )

    # 2. Claim Before Policy Start
    def test_claim_before_policy_start(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            50000,
            "2026-01-01",
            "2025-12-20",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "Claim before policy start"
        )

    # 3. Excessive Claim Amount
    def test_excessive_claim_amount(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            600000,
            "2026-01-01",
            "2026-02-01",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "MANUAL REVIEW"
        )

    # 4. Missing Documents
    def test_missing_documents(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            50000,
            "2026-01-01",
            "2026-02-01",
            0,
            "no"
        )

        self.assertEqual(
            result,
            "MANUAL REVIEW"
        )

    # 5. Multiple Previous Claims
    def test_multiple_previous_claims(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            50000,
            "2026-01-01",
            "2026-02-01",
            3,
            "yes"
        )

        self.assertEqual(
            result,
            "APPROVED"
        )

    # 6. Fraud Scenario
    def test_fraud_scenario(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            600000,
            "2026-01-01",
            "2026-01-03",
            5,
            "no"
        )

        self.assertEqual(
            result,
            "FRAUD SUSPECTED"
        )

    # 7. Boundary Claim Amount
    def test_boundary_claim_amount(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            500000,
            "2026-01-01",
            "2026-02-01",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "APPROVED"
        )

    # 8. Invalid Policy Number
    def test_invalid_policy_number(self):

        result = self.insurance.claim(
            "INVALID",
            "C001",
            "Health",
            50000,
            "2026-01-01",
            "2026-02-01",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "Invalid policy number"
        )

    # 9. Invalid Incident Date
    def test_invalid_incident_date(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            50000,
            "2026-01-01",
            "wrong-date",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "Invalid incident date"
        )

    # 10. Valid Claim
    def test_valid_claim(self):

        result = self.insurance.claim(
            "POL1001",
            "C001",
            "Health",
            50000,
            "2026-01-01",
            "2026-02-01",
            0,
            "yes"
        )

        self.assertEqual(
            result,
            "APPROVED"
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)
