# pypurs: raw
import sys


def write(s):
    def _eff():
        sys.stdout.write(s)
        sys.stdout.flush()

    return _eff
