"""
Metrics tracking for IT Troubleshooting System
Tracks: Query response time, solution effectiveness, MTTR
"""

import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import config


class MetricsTracker:
    """Track troubleshooting queries and solution effectiveness"""
    
    def __init__(self, metrics_file: str = None):
        self.metrics_file = metrics_file or config.METRICS_FILE
        self.metrics_path = Path(self.metrics_file)
        
        # Initialize metrics file if it doesn't exist
        if not self.metrics_path.exists():
            self.metrics_path.write_text(json.dumps({"queries": [], "stats": {}}))
    
    def log_query(
        self,
        query: str,
        error_log: str,
        results: List[Dict],
        response_time: float,
        compressed_log_size: Optional[int] = None
    ):
        """Log a troubleshooting query with results and timing"""
        
        if not config.ENABLE_METRICS:
            return
        
        # Calculate compression ratio
        compression_ratio = None
        if compressed_log_size and error_log:
            original_size = len(error_log)
            compression_ratio = (1 - compressed_log_size / original_size) * 100 if original_size > 0 else 0
        
        # Build metrics entry
        metric_entry = {
            "timestamp": datetime.now().isoformat(),
            "query": query[:200],  # Truncate long queries
            "error_log_length": len(error_log) if error_log else 0,
            "compressed_log_length": compressed_log_size,
            "compression_ratio_pct": round(compression_ratio, 2) if compression_ratio else None,
            "num_results": len(results),
            "top_score": results[0]["similarity"] if results else 0.0,
            "response_time_ms": round(response_time * 1000, 2),
            "solution_found": len(results) > 0,
            "top_solution": results[0]["metadata"]["title"] if results else None,
            "feedback": None  # To be updated via record_feedback()
        }
        
        # Load existing metrics
        data = json.loads(self.metrics_path.read_text())
        data["queries"].append(metric_entry)
        
        # Update stats
        self._update_stats(data)
        
        # Save
        self.metrics_path.write_text(json.dumps(data, indent=2))
    
    def record_feedback(self, query_index: int, was_helpful: bool, resolution_time_minutes: Optional[int] = None):
        """Record user feedback on solution effectiveness"""
        
        data = json.loads(self.metrics_path.read_text())
        
        if 0 <= query_index < len(data["queries"]):
            data["queries"][query_index]["feedback"] = {
                "helpful": was_helpful,
                "resolution_time_minutes": resolution_time_minutes,
                "recorded_at": datetime.now().isoformat()
            }
            
            self._update_stats(data)
            self.metrics_path.write_text(json.dumps(data, indent=2))
    
    def _update_stats(self, data: Dict):
        """Update aggregate statistics"""
        
        queries = data["queries"]
        
        if not queries:
            data["stats"] = {}
            return
        
        # Basic stats
        total_queries = len(queries)
        queries_with_solutions = sum(1 for q in queries if q["solution_found"])
        
        # Response time stats
        response_times = [q["response_time_ms"] for q in queries]
        avg_response_time = sum(response_times) / len(response_times)
        
        # Compression stats
        compression_ratios = [
            q["compression_ratio_pct"] 
            for q in queries 
            if q["compression_ratio_pct"] is not None
        ]
        avg_compression = sum(compression_ratios) / len(compression_ratios) if compression_ratios else 0
        
        # Feedback stats
        queries_with_feedback = [q for q in queries if q.get("feedback")]
        helpful_count = sum(1 for q in queries_with_feedback if q["feedback"]["helpful"])
        effectiveness_rate = (helpful_count / len(queries_with_feedback) * 100) if queries_with_feedback else 0
        
        # MTTR stats
        resolution_times = [
            q["feedback"]["resolution_time_minutes"]
            for q in queries_with_feedback
            if q["feedback"].get("resolution_time_minutes")
        ]
        avg_mttr = sum(resolution_times) / len(resolution_times) if resolution_times else None
        
        data["stats"] = {
            "total_queries": total_queries,
            "success_rate_pct": round(queries_with_solutions / total_queries * 100, 2),
            "avg_response_time_ms": round(avg_response_time, 2),
            "avg_compression_ratio_pct": round(avg_compression, 2),
            "feedback_count": len(queries_with_feedback),
            "solution_effectiveness_pct": round(effectiveness_rate, 2),
            "avg_mttr_minutes": round(avg_mttr, 2) if avg_mttr else None,
            "mttr_vs_target": {
                "target": config.TARGET_MTTR_MINUTES,
                "actual": round(avg_mttr, 2) if avg_mttr else None,
                "improvement_pct": round((1 - avg_mttr / config.TARGET_MTTR_MINUTES) * 100, 2) if avg_mttr else None
            },
            "last_updated": datetime.now().isoformat()
        }
    
    def get_stats(self) -> Dict:
        """Get current statistics"""
        data = json.loads(self.metrics_path.read_text())
        return data.get("stats", {})
    
    def get_recent_queries(self, limit: int = 10) -> List[Dict]:
        """Get most recent queries"""
        data = json.loads(self.metrics_path.read_text())
        return data["queries"][-limit:]
    
    def reset_metrics(self):
        """Reset all metrics data"""
        self.metrics_path.write_text(json.dumps({"queries": [], "stats": {}}))
        print("✅ Metrics reset successfully")
    
    def generate_report(self) -> str:
        """Generate a text report of metrics"""
        stats = self.get_stats()
        
        if not stats:
            return "No metrics available yet."
        
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║          IT TROUBLESHOOTING SYSTEM - METRICS REPORT          ║
╚══════════════════════════════════════════════════════════════╝

📊 QUERY STATISTICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Total Queries:           {stats['total_queries']}
  Success Rate:            {stats['success_rate_pct']:.1f}%
  Avg Response Time:       {stats['avg_response_time_ms']:.2f} ms

🗜️  ERROR LOG COMPRESSION (ScaleDown)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Avg Compression:         {stats['avg_compression_ratio_pct']:.1f}%
  Target:                  85%+
  Status:                  {'✅ EXCEEDS TARGET' if stats['avg_compression_ratio_pct'] >= 85 else '🔄 IMPROVING'}

👍 SOLUTION EFFECTIVENESS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Feedback Collected:      {stats['feedback_count']}
  Helpful Rate:            {stats['solution_effectiveness_pct']:.1f}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Last Updated: {stats['last_updated']}
        """
        
        return report


class QueryTimer:
    """Context manager for timing queries"""
    
    def __init__(self):
        self.start_time = None
        self.elapsed = None
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, *args):
        self.elapsed = time.time() - self.start_time


# Example usage
if __name__ == "__main__":
    tracker = MetricsTracker()
    
    # Simulate a query
    with QueryTimer() as timer:
        # Simulate processing
        time.sleep(0.05)
    
    tracker.log_query(
        query="Database connection timeout",
        error_log="Error: psql connection refused" * 100,  # Simulate long log
        results=[
            {"metadata": {"title": "DB_TIMEOUT_001"}, "similarity": 0.89}
        ],
        response_time=timer.elapsed,
        compressed_log_size=50
    )
    
    # Simulate feedback
    tracker.record_feedback(query_index=0, was_helpful=True, resolution_time_minutes=8)
    
    # Print report
    print(tracker.generate_report())
