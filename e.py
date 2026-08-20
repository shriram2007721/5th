from datetime import datetime


class InsuranceClaim:

    POLICY_COVERAGE = {
        "Health": 500000,
        "Vehicle": 300000,
        "Life": 1000000,
        "Travel": 200000
    }

    DEDUCTIBLE = {
        "Health": 10000,
        "Vehicle": 5000,
        "Life": 20000,
        "Travel": 3000
    }

    def __init__(self):

        self.policies = {
            "POL1001": {
                "customer_id": "C001",
                "type": "Health",
                "start": "2025-01-01"
            },

            "POL1002": {
                "customer_id": "C002",
                "type": "Vehicle",
                "start": "2025-06-01"
            },

            "POL1003": {
                "customer_id": "C003",
                "type": "Life",
                "start": "2024-01-01"
            },

            "POL1004": {
                "customer_id": "C004",
                "type": "Travel",
                "start": "2026-01-01"
            }
        }

    # Validate Date
    def valid_date(self, date):

        try:
            return datetime.strptime(
                date,
                "%Y-%m-%d"
            )

        except ValueError:
            return None

    # Check Policy
    def check_policy(self, policy_number):

        return policy_number in self.policies

    # Fraud Risk Score
    def fraud_score(
            self,
            claim_amount,
            coverage,
            incident_date,
            policy_start,
            previous_claims,
            documents):

        score = 0
        indicators = []

        # Multiple previous claims
        if previous_claims >= 3:
            score += 25
            indicators.append(
                "Multiple previous claims"
            )

        # High claim amount
        if claim_amount > coverage:
            score += 30
            indicators.append(
                "Claim exceeds policy coverage"
            )

        # Incident immediately after activation
        days = (
            incident_date - policy_start
        ).days

        if 0 <= days <= 7:
            score += 25
            indicators.append(
                "Incident immediately after activation"
            )

        # Missing documents
        if documents.lower() != "yes":
            score += 20
            indicators.append(
                "Missing documentation"
            )

        return score, indicators

    # Process Claim
    def process_claim(
            self,
            policy_number,
            customer_id,
            policy_type,
            claim_amount,
            policy_start_date,
            incident_date,
            previous_claim_count,
            customer_age,
            incident_type,
            supporting_documents):

        # Invalid policy
        if not self.check_policy(policy_number):
            return {
                "status": "REJECTED",
                "reason": "Invalid policy number"
            }

        policy = self.policies[policy_number]

        # Customer check
        if policy["customer_id"] != customer_id:
            return {
                "status": "REJECTED",
                "reason": "Customer ID does not match"
            }

        # Policy type check
        if policy["type"] != policy_type:
            return {
                "status": "REJECTED",
                "reason": "Invalid policy type"
            }

        policy_start = self.valid_date(
            policy_start_date
        )

        incident = self.valid_date(
            incident_date
        )

        # Invalid dates
        if policy_start is None:
            return {
                "status": "REJECTED",
                "reason": "Invalid policy start date"
            }

        if incident is None:
            return {
                "status": "REJECTED",
                "reason": "Invalid incident date"
            }

        # Incident before policy
        if incident < policy_start:
            return {
                "status": "REJECTED",
                "reason": "Claim before policy start"
            }

        # Policy expiry
        today = datetime.now()

        policy_age = (
            today - policy_start
        ).days

        if policy_age > 365:
            return {
                "status": "REJECTED",
                "reason": "Expired policy"
            }

        # Invalid claim
        if claim_amount <= 0:
            return {
                "status": "REJECTED",
                "reason": "Invalid claim amount"
            }

        coverage = self.POLICY_COVERAGE[
            policy_type
        ]

        deductible = self.DEDUCTIBLE[
            policy_type
        ]

        # Fraud detection
        score, indicators = self.fraud_score(
            claim_amount,
            coverage,
            incident,
            policy_start,
            previous_claim_count,
            supporting_documents
        )

        # Fraud suspected
        if score >= 50:

            return {
                "status": "FRAUD SUSPECTED",
                "fraud_score": score,
                "indicators": indicators
            }

        # Excessive claim
        if claim_amount > coverage:

            return {
                "status": "MANUAL REVIEW",
                "reason": "Claim exceeds policy coverage"
            }

        # Missing documents
        if supporting_documents.lower() != "yes":

            return {
                "status": "MANUAL REVIEW",
                "reason": "Missing documentation"
            }

        # Calculate payout
        payable = min(
            claim_amount,
            coverage
        )

        customer_contribution = min(
            deductible,
            payable
        )

        payout = payable - customer_contribution

        if payout < 0:
            payout = 0

        return {
            "status": "APPROVED",
            "maximum_payable": coverage,
            "deductible": deductible,
            "customer_contribution":
                customer_contribution,
            "insurance_payout": payout,
            "fraud_score": score,
            "indicators": indicators
        }


# Demo
if __name__ == "__main__":

    insurance = InsuranceClaim()

    result = insurance.process_claim(
        "POL1004",
        "C004",
        "Travel",
        50000,
        "2026-01-01",
        "2026-01-20",
        0,
        25,
        "Accident",
        "yes"
    )

    print(result)
