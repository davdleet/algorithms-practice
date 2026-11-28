def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi].

    Raises ValueError if lo > hi.
    """
    if lo > hi:
        raise ValueError(f"lo ({lo}) must not be greater than hi ({hi})")
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
