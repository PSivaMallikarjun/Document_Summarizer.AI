import math
import re
from collections import Counter


_STOP_WORDS = frozenset(
    """
    a about above after again against all am an and any are as at be because been
    before being below between both but by can did do does doing down during each
    few for from further had has have having he her here hers herself him himself
    his how i if in into is it its itself just me more most my myself no nor not
    of off on once only or other our ours ourselves out over own same she should
    so some such than that the their theirs them themselves then there these they
    this those through to too under until up very was we were what when where which
    while who whom why will with would yet you your yours yourself yourselves
    """.split()
)
_WORD_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9'-]*")


def _sentences(text: str) -> list[str]:
    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", text.strip())
        if sentence.strip()
    ]


def summarize(text: str, summary_percent: int = 25) -> str:
    """Return a concise, extractive summary while preserving source sentence order."""
    if not 1 <= summary_percent <= 100:
        raise ValueError("summary_percent must be between 1 and 100")

    sentences = _sentences(text)
    if len(sentences) < 2:
        return text.strip()

    words_per_sentence = [
        [
            word.lower()
            for word in _WORD_PATTERN.findall(sentence)
            if word.lower() not in _STOP_WORDS
        ]
        for sentence in sentences
    ]
    frequencies = Counter(word for words in words_per_sentence for word in set(words))
    if not frequencies:
        return sentences[0]

    scores = []
    for index, words in enumerate(words_per_sentence):
        if not words:
            scores.append(0.0)
            continue
        relevance = sum(frequencies[word] for word in set(words)) / math.sqrt(len(words))
        position_bonus = 1.0 + 0.15 * (1 - index / len(sentences))
        scores.append(relevance * position_bonus)

    sentence_count = max(1, math.ceil(len(sentences) * summary_percent / 100))
    selected = sorted(range(len(sentences)), key=lambda index: scores[index], reverse=True)
    selected = sorted(selected[:sentence_count])
    return " ".join(sentences[index] for index in selected)
