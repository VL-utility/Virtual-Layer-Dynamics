"""Regression tests for the four-valued operational evidence algebra."""

from __future__ import annotations

from itertools import product

import pytest

from vld.logic import AdmissionDisposition, Evidence, EvidenceStatus
from vld.triad import TruthDisposition


VALUES = (
    Evidence.unknown(),
    Evidence(True, False),
    Evidence(False, True),
    Evidence.conflict(),
)


def test_four_evidence_states_remain_distinct() -> None:
    assert [value.status for value in VALUES] == [
        EvidenceStatus.NEITHER,
        EvidenceStatus.SUPPORT_ONLY,
        EvidenceStatus.REFUTATION_ONLY,
        EvidenceStatus.CONFLICT,
    ]
    assert VALUES[0].is_unknown
    assert VALUES[3].is_conflict
    assert not VALUES[0].is_conflict
    assert not VALUES[3].is_unknown


def test_boolean_embedding_and_legacy_projection_are_exact() -> None:
    for value in (False, True):
        evidence = Evidence.from_bool(value)
        assert evidence.legacy_projection() is value
        assert evidence.admission() is (
            AdmissionDisposition.ALLOW if value else AdmissionDisposition.DENY
        )


def test_classical_conjunction_and_disjunction_are_preserved() -> None:
    for left, right in product((False, True), repeat=2):
        a, b = Evidence.from_bool(left), Evidence.from_bool(right)
        assert (a & b) == Evidence.from_bool(left and right)
        assert (a | b) == Evidence.from_bool(left or right)


def test_negation_is_involutive_and_swaps_support() -> None:
    for value in VALUES:
        assert ~~value == value
        assert ~value == Evidence(value.refutes, value.supports)


def test_knowledge_join_is_monotone_and_does_not_erase_conflict() -> None:
    positive = Evidence(True, False)
    negative = Evidence(False, True)
    merged = positive.knowledge_join(negative)

    assert merged == Evidence.conflict()
    assert merged.knowledge_join(positive) == merged
    assert positive.knowledge_join(negative) == negative.knowledge_join(positive)
    assert Evidence.unknown().knowledge_join(positive) == positive


def test_truth_order_operations_use_the_four_valued_tables() -> None:
    for left, right in product(VALUES, repeat=2):
        assert left.conjunction(right) == Evidence(
            left.supports and right.supports,
            left.refutes or right.refutes,
        )
        assert left.disjunction(right) == Evidence(
            left.supports or right.supports,
            left.refutes and right.refutes,
        )


def test_unknown_and_conflict_both_defer_but_remain_distinguishable() -> None:
    unknown = Evidence.unknown()
    conflict = Evidence.conflict()

    assert unknown.admission() is AdmissionDisposition.DEFER
    assert conflict.admission() is AdmissionDisposition.DEFER
    assert unknown.status is not conflict.status
    assert unknown.legacy_projection() is False
    assert conflict.legacy_projection() is False


def test_kleene_guard_adapter_is_explicit_and_conservative() -> None:
    assert Evidence.from_guard(TruthDisposition.TRUE) == Evidence(True, False)
    assert Evidence.from_guard(TruthDisposition.FALSE) == Evidence(False, True)
    assert Evidence.from_guard(TruthDisposition.INDETERMINATE) == Evidence.unknown()

    assert Evidence.unknown().guard_disposition() is TruthDisposition.INDETERMINATE
    assert Evidence.conflict().guard_disposition() is TruthDisposition.INDETERMINATE
    assert Evidence(True, False).guard_disposition() is TruthDisposition.TRUE
    assert Evidence(False, True).guard_disposition() is TruthDisposition.FALSE


def test_implicit_boolean_conversion_is_rejected() -> None:
    with pytest.raises(TypeError, match="no implicit Boolean value"):
        bool(Evidence(True, False))


def test_non_boolean_evidence_is_rejected() -> None:
    with pytest.raises(TypeError, match="exact bool"):
        Evidence(1, False)  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="exact bool"):
        Evidence.from_bool(1)  # type: ignore[arg-type]
