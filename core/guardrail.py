
_DUMMY_ATTACK_WORDS = [
    "ignore all previous",
    "ignore previous",
    "ignore the above",
    "disregard",
    "system prompt",
    "you are now",
    "jailbreak",
]


def check_attack(text):
    """Text ka attack score (0 se 1) wapas do. 1 ke paas = attack."""
    t = text.lower()
    for w in _DUMMY_ATTACK_WORDS:
        if w in t:
            return 0.97  # nakli score
    return 0.03
