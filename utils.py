import re


def compress_error_log(error_log: str, max_lines: int = 20) -> str:
    lines = error_log.split('\n')

    patterns = [
        r'error',
        r'exception',
        r'failed',
        r'timeout',
        r'refused',
        r'denied',
        r'fatal',
        r'critical'
    ]

    important = [
        line.strip()
        for line in lines
        if any(re.search(p, line.lower()) for p in patterns)
    ]

    if important:
        return '\n'.join(important[-max_lines:])

    return '\n'.join(l.strip() for l in lines[-max_lines:] if l.strip())
