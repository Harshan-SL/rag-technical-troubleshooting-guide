"""
Configuration settings for IT Troubleshooting RAG System
"""

# Knowledge Base Settings
KNOWLEDGE_BASE_PATH = "knowledge_base.txt"

# Error Log Compression (ScaleDown Implementation)
LOG_COMPRESSION_ENABLED = True
MAX_LOG_LINES = 10000  # Maximum lines to process before compression
COMPRESSION_TARGET_LINES = 200  # Target compressed output (~85% reduction)

# Error Keywords for Compression
ERROR_KEYWORDS = [
    r'error',
    r'exception',
    r'failed',
    r'timeout',
    r'refused',
    r'denied',
    r'fatal',
    r'critical',
    r'warning',
    r'traceback'
]

# Search Settings
SIMILARITY_THRESHOLD = 0.7  # Minimum similarity score (0-1)
TOP_K_RESULTS = 3  # Number of solutions to return
MIN_QUERY_LENGTH = 5  # Minimum characters for valid query

# Performance Settings
ENABLE_CACHING = True  # Cache TF-IDF vectors
CACHE_TTL = 3600  # Cache time-to-live in seconds

# Metrics & Tracking
ENABLE_METRICS = True
METRICS_FILE = "metrics.json"
TRACK_QUERY_TIME = True
TRACK_SOLUTION_EFFECTIVENESS = True

# Future Integration Settings (Roadmap)
SLACK_BOT_ENABLED = False  # Future: Slack bot interface
SLACK_BOT_TOKEN = ""  # Set via environment variable

JIRA_INTEGRATION_ENABLED = False  # Future: Auto ticket creation
JIRA_SERVER = ""
JIRA_PROJECT_KEY = ""

LLM_INTEGRATION_ENABLED = False  # Future: Claude/GPT-4 enhancement
LLM_PROVIDER = "anthropic"  # Options: "anthropic", "openai"
LLM_MODEL = "claude-sonnet-4"

# Admin Dashboard
ADMIN_DASHBOARD_ENABLED = False  # Future: Analytics UI
DASHBOARD_PORT = 8501

# Data Sources (Multi-source KB - Roadmap)
STACKOVERFLOW_API_ENABLED = False
GITHUB_ISSUES_ENABLED = False
INTERNAL_RUNBOOK_PATHS = []

# Escalation Workflow
ESCALATION_ENABLED = False  # Future: Auto-escalation
ESCALATION_THRESHOLD = 0.5  # Similarity score below which to escalate
ESCALATION_EMAIL = ""

# MTTR Tracking
TARGET_MTTR_MINUTES = 15  # Target Mean Time To Resolution
MEASURE_MTTR = True

# Logging
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FILE = "troubleshooting.log"
