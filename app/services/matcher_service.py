import json
from typing import Dict
from app.models.response import ContextOutput

# Load in-memory data
with open("app/data/detail_library.json", "r") as file:
    DETAIL_LIBRARY = json.load(file)


# Define weights for each field (more important fields get higher weight)
FIELD_WEIGHTS = {
    "host_element": 0.5,
    "adjacent_element": 0.3,
    "exposure": 0.2
}


def calculate_confidence(input_ctx: Dict, detail: Dict) -> float:
    """
    Calculate a realistic confidence score based on weighted matching.
    """
    confidence = 0.0
    for field, weight in FIELD_WEIGHTS.items():
        if input_ctx.get(field) == detail.get(field):
            confidence += weight
    return round(confidence, 2)


def find_best_detail(input_ctx: Dict) -> ContextOutput:
    """
    Find the best matching detail from the library with confidence.
    """
    best_detail = None
    best_confidence = -1.0
    best_matched_fields = []

    for detail in DETAIL_LIBRARY:
        confidence = calculate_confidence(input_ctx, detail)
        print("confidence {}", confidence)
        matched_fields = [
            field for field in FIELD_WEIGHTS
            if input_ctx.get(field) == detail.get(field)
        ]

        if confidence > best_confidence:
            best_confidence = confidence
            best_detail = detail
            best_matched_fields = matched_fields

    # Generate reason string
    if best_confidence == 1.0:
        reason = "Exact match on all fields"
    else:
        reason = "Partial match on: " + ", ".join(best_matched_fields) \
                 if best_matched_fields else "No matching fields"

    return ContextOutput(
        suggested_detail=best_detail["detail_name"],
        confidence=best_confidence,
        reason=reason
    )
