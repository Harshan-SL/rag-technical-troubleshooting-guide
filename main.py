<<<<<<< HEAD
"""
Command-line interface for IT Troubleshooting RAG System
"""

import argparse
=======
import io
import sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
from rag import ITTroubleshootingRAG


def main():
<<<<<<< HEAD
    parser = argparse.ArgumentParser(
        description="IT Troubleshooting Assistant - RAG System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "Database connection timeout"
  python main.py "API timeout" --log error.log
  python main.py --metrics
        """
    )
    
    parser.add_argument(
        "query",
        nargs="?",
        help="Error description or issue to troubleshoot"
    )
    
    parser.add_argument(
        "--log",
        "-l",
        help="Path to error log file"
    )
    
    parser.add_argument(
        "--top-k",
        "-k",
        type=int,
        default=3,
        help="Number of solutions to return (default: 3)"
    )
    
    parser.add_argument(
        "--metrics",
        "-m",
        action="store_true",
        help="Show metrics report"
    )
    
    args = parser.parse_args()
    
    # Initialize RAG
    rag = ITTroubleshootingRAG()
    
    # Show metrics if requested
    if args.metrics:
        print(rag.get_metrics_report())
        return
    
    # Require query if not showing metrics
    if not args.query:
        parser.print_help()
        return
    
    # Load error log if provided
    error_log = ""
    if args.log:
        try:
            with open(args.log, 'r') as f:
                error_log = f.read()
            print(f"📋 Loaded error log: {args.log} ({len(error_log)} chars)")
        except Exception as e:
            print(f"⚠️  Could not read log file: {e}")
    
    # Troubleshoot
    print(f"\n🔍 Troubleshooting: {args.query}\n")
    result = rag.troubleshoot(args.query, error_log)
    
    print(f"⏱️  Response Time: {result['response_time_ms']:.2f}ms\n")
    
    # Show compressed log if available
    if result['compressed_log']:
        original_len = len(error_log)
        compressed_len = len(result['compressed_log'])
        compression_pct = (1 - compressed_len / original_len) * 100
        print(f"🗜️  Log Compression: {compression_pct:.1f}% reduction")
        print("─" * 60)
        print(result['compressed_log'][:500])
        if len(result['compressed_log']) > 500:
            print(f"\n... ({len(result['compressed_log']) - 500} more chars)")
        print("─" * 60)
        print()
    
    # Show results
    if not result['results']:
        print("❌ No matching solutions found.")
        print("💡 Try rephrasing your query or adding more details.")
        return
    
    print(f"📊 Found {len(result['results'])} solutions:\n")
    
    for idx, res in enumerate(result['results'], 1):
        meta = res['metadata']
        score = res['similarity']
        
        # Confidence indicator
        if score >= 0.8:
            confidence = "🟢 HIGH"
        elif score >= 0.6:
            confidence = "🟡 MEDIUM"
        else:
            confidence = "🟠 LOW"
        
        print(f"{'=' * 70}")
        print(f"#{idx} {meta['title']}")
        print(f"{'=' * 70}")
        print(f"Confidence: {confidence} ({score:.1%})")
        print(f"Error Code: {meta['error_code'] or 'N/A'}")
        print(f"Symptoms: {meta['symptoms'] or 'N/A'}")
        print()
        print("SOLUTION:")
        print("─" * 70)
        # Extract just the solution part
        solution_lines = [
            line for line in res['document'].split('\n')
            if line.startswith('Solution:')
        ]
        if solution_lines:
            print(solution_lines[0].replace('Solution:', '').strip())
        else:
            print(res['document'][:500])
        print("─" * 70)
        print()
        
        if meta['related_errors']:
            print(f"🔗 Related Errors: {meta['related_errors']}")
            print()
=======
    rag = ITTroubleshootingRAG()

    result = rag.troubleshoot(
        "Application crashes with memory errors",
        """
        ERROR java.lang.OutOfMemoryError: Java heap space
        FATAL Application crashed
        """
    )

    for r in result["results"]:
        print("=" * 80)
        print(r["metadata"]["title"])
        print("Score:", round(r["similarity"], 3))
        print(r["document"])
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f


if __name__ == "__main__":
    main()
