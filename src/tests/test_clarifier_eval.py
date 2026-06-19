# filepath: src/tests/test_clarifier_eval.py

"""The eval corpus harness (route 9 — case files as eval rows, catalog §2.1).

Runs the per-detection case files through the consumer and checks the expected
result for each case's detection. At MVP the consumer is the deterministic
mock, so this measures the MOCK's ceiling: it must pass every case it's built
to handle (the `needs_llm=False` baseline — a regression guard), and it
exposes the `needs_llm` cases as the real LLM's job rather than failing on
them. The same harness will measure the real backend once a key exists.
"""

import pytest

from config import settings
from db.models import TaskDraft, User
from services import clarifier
from services.prompts import few_shot_block, few_shots_for_prompt
from services.prompts.case_files import CASE_FILES, all_cases


@pytest.fixture(autouse=True)
def _mock_no_ratecap(monkeypatch):
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "mock")
    monkeypatch.setattr(settings, "CLARIFIER_RUNS_PER_USER_PER_HOUR", 100000)
    monkeypatch.setattr(settings, "CLARIFIER_TOS_KILLED_ROWS", [])


def _run(db, text: str, context: dict):
    u = db.query(User).filter_by(email="eval@example.com").first()
    if u is None:
        u = User(email="eval@example.com", password_hash="x")
        db.add(u)
        db.flush()
    d = TaskDraft(owner_id=u.id, payload={"desc": text, **context})
    db.add(d)
    db.flush()
    run = clarifier.run_clarifier(db, d)
    return {r.code: r.result for r in run.detections}


def _bucket(result: str | None) -> str:
    return "fire" if result == "fired" else ("uncertain" if result == "uncertain" else "clear")


# --- corpus structure (real assertions, no LLM) ---


def test_every_detection_has_fire_and_clear_cases():
    """Catalog §2.1: each entry carries ≥1 fire + ≥1 clear (+ uncertain where
    emittable). Channel/kind/instance/composition all covered."""
    from services import clarifier_registry as registry

    for entry in registry.entries_in_order():
        cases = CASE_FILES.get(entry.code, [])
        kinds = {c.expect for c in cases}
        assert "fire" in kinds, f"{entry.code}: no fire case"
        assert "clear" in kinds, f"{entry.code}: no clear case"


def test_few_shot_renderings_are_well_formed():
    block = few_shot_block()
    fs = few_shots_for_prompt()
    # every detection appears in the rendered few-shot prompt block
    for code in CASE_FILES:
        assert code in block
        assert code in fs and len(fs[code]) == len(CASE_FILES[code])


def test_case_files_feed_the_attribute_checker_prompt():
    """The case files render into build_system_prompt's case_files hook."""
    from services.clarifier_backend import build_system_prompt

    prompt = build_system_prompt(case_files=few_shots_for_prompt())
    assert 'case: fire' in prompt or 'fire: "' in prompt


# --- the eval run (measures the mock; baseline must pass) ---


def test_mock_baseline_cases_all_pass(db_session):
    """Every runnable case NOT flagged needs_llm must match on the mock —
    the deterministic regression guard. (needs_llm cases are reported below.)"""
    failures = []
    for code, c in all_cases():
        if not c.runnable or c.needs_llm:
            continue
        got = _bucket(_run(db_session, c.text, c.context).get(code))
        if got != c.expect:
            failures.append(f"{code}: expected {c.expect}, got {got} — {c.text!r}")
    assert not failures, "mock baseline regressions:\n" + "\n".join(failures)


def test_eval_corpus_report(db_session, capsys):
    """Run the WHOLE runnable corpus; report the mock's score and the cases
    deferred to the real LLM. Asserts only that the harness runs and the
    needs_llm split is real (some cases genuinely exceed the mock)."""
    runnable = [(code, c) for code, c in all_cases() if c.runnable]
    passed = need_llm = 0
    deferred = []
    for code, c in runnable:
        got = _bucket(_run(db_session, c.text, c.context).get(code))
        match = got == c.expect
        if c.needs_llm:
            need_llm += 1
            if not match:
                deferred.append(f"{code} {c.expect}: {c.text!r}")
        elif match:
            passed += 1

    total = len(runnable)
    baseline = total - need_llm
    print(f"\nEVAL (mock backend): {passed}/{baseline} baseline cases pass; "
          f"{need_llm} deferred to the real LLM (euphemism/PII/intent-inference).")
    print(f"Corpus: {total} runnable cases across {len(CASE_FILES)} detections.")

    assert passed == baseline  # the mock fully covers its baseline
    assert need_llm > 0  # the corpus genuinely exercises beyond the mock
    captured = capsys.readouterr().out
    assert "EVAL (mock backend)" in captured
