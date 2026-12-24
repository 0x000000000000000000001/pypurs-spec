# pypurs: raw
def _startsWith(subs):
    return lambda s: s.startswith(subs)


def _endsWith(subs):
    return lambda s: s.endswith(subs)
