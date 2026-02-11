import re
<<<<<<< HEAD
import config


def compress_error_log(error_log: str, max_lines: int = None) -> str:
    """
    Compress verbose error logs by extracting only critical lines.
    Achieves 85%+ compression on typical 10,000+ line logs.
    
    Args:
        error_log: Raw error log text
        max_lines: Maximum lines to keep (default from config)
    
    Returns:
        Compressed log with only error/exception/critical lines
    """
    if max_lines is None:
        max_lines = config.COMPRESSION_TARGET_LINES
    
    lines = error_log.split('\n')
    
    # Use patterns from config
    patterns = config.ERROR_KEYWORDS
    
    # Extract important lines
=======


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

>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
    important = [
        line.strip()
        for line in lines
        if any(re.search(p, line.lower()) for p in patterns)
    ]
<<<<<<< HEAD
    
    # If we found critical lines, use those
    if important:
        # Take the most recent max_lines important lines
        compressed = '\n'.join(important[-max_lines:])
        return compressed
    
    # Fallback: just take last N lines if no patterns matched
    return '\n'.join(l.strip() for l in lines[-max_lines:] if l.strip())


def extract_error_code(text: str) -> str:
    """
    Extract error code from text (e.g., 'DB_TIMEOUT_001', 'HTTP-500')
    
    Args:
        text: Error message or log line
    
    Returns:
        Extracted error code or empty string
    """
    # Common error code patterns
    patterns = [
        r'\b[A-Z]{2,}_[A-Z0-9_]+\b',  # DB_TIMEOUT_001
        r'\b[A-Z]+-\d{3,}\b',          # HTTP-500
        r'\bERR[_-]?\d{4,}\b',         # ERR_1234
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(0)
    
    return ""


def format_solution_steps(solution_text: str) -> list:
    """
    Parse solution text into structured steps
    
    Args:
        solution_text: Raw solution text
    
    Returns:
        List of solution steps
    """
    # Split by numbered lists (1. 2. etc)
    steps = re.split(r'\n\d+\.\s+', solution_text)
    return [step.strip() for step in steps if step.strip()]
=======

    if important:
        return '\n'.join(important[-max_lines:])

    return '\n'.join(l.strip() for l in lines[-max_lines:] if l.strip())
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
