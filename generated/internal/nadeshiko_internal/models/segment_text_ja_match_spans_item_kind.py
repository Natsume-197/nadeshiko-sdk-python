from typing import Literal

SegmentTextJaMatchSpansItemKind = Literal["grammar", "word"]

SEGMENT_TEXT_JA_MATCH_SPANS_ITEM_KIND_VALUES: set[SegmentTextJaMatchSpansItemKind] = {
    "grammar",
    "word",
}


def check_segment_text_ja_match_spans_item_kind(value: str) -> SegmentTextJaMatchSpansItemKind:
    if value in SEGMENT_TEXT_JA_MATCH_SPANS_ITEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEGMENT_TEXT_JA_MATCH_SPANS_ITEM_KIND_VALUES!r}"
    )
