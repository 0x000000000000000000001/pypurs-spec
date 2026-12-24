# pypurs: raw
import sys


def exit(code):
    def _eff():
        sys.exit(code)

    return _eff
