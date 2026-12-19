"""Public, synthetic evidence. No Vera data or private receipts enter the worker."""
from .contracts import digest

FIXTURE_ID = "vera-rlm-001/eligible-records/v1"
RECORDS = (
    ("item-01", "eligible"), ("item-02", "ineligible"),
    ("item-03", "revoked"), ("item-04", "eligible"),
    ("item-05", "ineligible"), ("item-06", "eligible"),
    ("item-07", "eligible"), ("item-08", "ineligible"),
)


SOURCE_PIN = digest(RECORDS)
