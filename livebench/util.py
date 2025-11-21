"""
Lightweight utility helpers for LiveBench.

Upstream callers expect ``livebench.util.update_model_answer_with_reference_answer``,
but the function was missing from the repository. We provide a minimal implementation
to keep judge-only/reprocess flows working; it leaves model answers unchanged unless
reference answers are provided.
"""

from __future__ import annotations

from typing import Iterable, List, Mapping


def update_model_answer_with_reference_answer(
    model_answers: Iterable[Mapping],
    reference_answers: Iterable[Mapping] | None = None,
) -> List[Mapping]:
    """
    Merge reference answers into the model answer records when present.

    The current LiveBench pipeline consumes this function for its side-effect of
    existing; if no reference answers are supplied, the input model answers are
    returned unchanged.
    """
    if not reference_answers:
        return list(model_answers)

    ref_by_qid = {ref.get("question_id"): ref for ref in reference_answers}
    merged = []
    for ans in model_answers:
        qid = ans.get("question_id")
        ref = ref_by_qid.get(qid)
        if ref is not None:
            combined = {**ans, "reference_answer": ref}
        else:
            combined = dict(ans)
        merged.append(combined)
    return merged
