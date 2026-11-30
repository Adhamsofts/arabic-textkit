from .normalize import normalize

# Small, hand-picked list of very frequent Modern Standard Arabic function words,
# plus a few Egyptian ones. Stored already normalized (alef/ya unified).
_RAW = """
في من الى على عن مع هذا هذه ذلك تلك هؤلاء الذي التي الذين اللذان اللتان
هو هي هم هن انا نحن انت انتم انتن هما
ان انه انها انهم كان كانت كانوا يكون تكون ليس ليست لم لن لا ما
او ثم لكن بل حتى اذا اذ قد كل بعض غير بين عند عندما حيث كما
ايضا فقط جدا هنا هناك الان بعد قبل خلال منذ لدى لذلك
هل كيف لماذا متى اين من ماذا
ده دي دا دول ايه ازاي ليه فين مش
"""
STOPWORDS = frozenset(normalize(_RAW).split())


def remove_stopwords(tokens, stopwords=STOPWORDS):
    """Drop tokens whose normalized form is a stopword. Order is preserved."""
    return [t for t in tokens if normalize(t) not in stopwords]
