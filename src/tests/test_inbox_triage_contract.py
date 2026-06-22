# filepath: src/tests/test_inbox_triage_contract.py

"""The Inbox triage-composability contract (R2).

Pins the load-bearing IA boundary from
devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/inbox-ia-contract.md:
the three TYPED /admin/worklist/* rows are uniformly triage-composable — each
carries an age + subject + ref — so the client builds ONE oldest-first index
WITHOUT a merged endpoint. A schema change that breaks composability fails here.
"""

from datetime import datetime

from schemas.admin import ExtractionQueueRow, ReleaseQueueRow, VerdictQueueRow

# The triage projection: each typed worklist row -> the common index shape.
# age = the type-agnostic sort key; ref = the deep-link to the typed detail;
# subject = the human subject line. This is the reference the client mirrors
# (client-composed over the 3 typed fetches — there is NO merged endpoint).
TRIAGE_PROJECTION = {
    VerdictQueueRow:    {"kind": "verdict",    "age": "submitted_at",         "ref": "jump_id", "subject": "task_desc"},  # noqa: E501
    ReleaseQueueRow:    {"kind": "release",    "age": "verified_at",          "ref": "jump_id", "subject": "task_desc"},  # noqa: E501
    ExtractionQueueRow: {"kind": "extraction", "age": "earliest_uploaded_at", "ref": "user_id", "subject": "email"},      # noqa: E501
}


def _triage(row):
    """Reference client projection: any typed worklist row -> the common triage
    shape. The client does this over the 3 typed fetches — no merged endpoint."""
    p = TRIAGE_PROJECTION[type(row)]
    return {
        "kind": p["kind"],
        "ref": getattr(row, p["ref"]),
        "subject": getattr(row, p["subject"]),
        "parked_at": getattr(row, p["age"]),
    }


def test_every_worklist_row_carries_its_triage_fields():
    """Each typed row must expose its age/ref/subject projection field — else the
    client can't compose a uniform index (the exact gap a plain build hits)."""
    for schema, proj in TRIAGE_PROJECTION.items():
        fields = schema.model_fields
        for role in ("age", "ref", "subject"):
            assert proj[role] in fields, (
                f"{schema.__name__} lost its triage {role} field {proj[role]!r} — "
                "the Inbox triage-composability contract is broken"
            )


def test_typed_rows_compose_into_one_oldest_first_index():
    """The three typed rows merge + sort by the single type-agnostic key
    (parked_at, oldest-first) — client-composed, no merged endpoint."""
    verdict = VerdictQueueRow(
        jump_id=1, task_id=1, task_desc="record the thing", jumper_id=2,
        you_earn=10.0, submitted_at=datetime(2026, 1, 2, 9, 0),
        proof_id=None, proof_captured_at=None, proof_mime_type=None, proof_byte_size=None,
    )
    release = ReleaseQueueRow(
        jump_id=3, task_id=1, task_desc="record the thing", jumper_id=2,
        you_earn=10.0, verified_at=datetime(2026, 1, 1, 9, 0),  # oldest
    )
    extraction = ExtractionQueueRow(
        user_id=4, email="kyc@example.com", telegram_handle=None,
        pending_proofs=2, earliest_uploaded_at=datetime(2026, 1, 3, 9, 0),  # newest
    )

    index = sorted(
        (_triage(r) for r in (verdict, release, extraction)),
        key=lambda item: item["parked_at"],
    )

    # oldest-first, mixed types in ONE index
    assert [item["kind"] for item in index] == ["release", "verdict", "extraction"]
    # the index row points at the typed detail (ref), carrying only triage fields
    assert index[0]["ref"] == 3
    assert index[0]["subject"] == "record the thing"
