"""
Demo script for IT Troubleshooting RAG System
Shows example queries and expected results
"""

from rag import ITTroubleshootingRAG
import time

def print_divider():
    print("=" * 80)

def demo_troubleshoot(rag, description, error_log=""):
    """Run a demo troubleshooting query"""
    print_divider()
    print(f"🔍 QUERY: {description}")
    if error_log:
        print(f"📋 ERROR LOG: {error_log[:100]}...")
    print()
    
    result = rag.troubleshoot(description, error_log)
    
    print(f"⏱️  Response Time: {result['response_time_ms']:.2f}ms")
    print()
    
    if result['compressed_log']:
        original_len = len(error_log)
        compressed_len = len(result['compressed_log'])
        compression_pct = (1 - compressed_len / original_len) * 100
        print(f"🗜️  Log Compression: {original_len} → {compressed_len} chars ({compression_pct:.1f}% reduction)")
        print()
    
    print(f"📊 Found {len(result['results'])} solutions:")
    print()
    
    for idx, res in enumerate(result['results'], 1):
        meta = res['metadata']
        score = res['similarity']
        
        print(f"#{idx} {meta['title']}")
        print(f"   Error Code: {meta['error_code']}")
        print(f"   Confidence: {score:.1%}")
        print(f"   Symptoms: {meta['symptoms'][:80]}...")
        print()

def main():
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                 IT TROUBLESHOOTING SYSTEM - DEMO                         ║
║                  RAG + TF-IDF + Error Log Compression                     ║
╚══════════════════════════════════════════════════════════════════════════╝
    """)
    
    print("🚀 Initializing RAG system...")
    rag = ITTroubleshootingRAG()
    print("✅ System ready!\n")
    
    # Demo 1: Database connection issue
    demo_troubleshoot(
        rag,
        "Database connection timeout",
        error_log="""
        [ERROR] 2024-02-08 10:23:45 - Connection timeout
        [ERROR] Could not connect to database server at localhost:5432
        [ERROR] Connection refused
        [DEBUG] Retrying connection... (attempt 1/3)
        [ERROR] Connection timeout after 30 seconds
        """
    )
    
    time.sleep(1)
    
    # Demo 2: Memory issue
    demo_troubleshoot(
        rag,
        "Java application keeps crashing with memory errors",
        error_log="""
        Exception in thread "main" java.lang.OutOfMemoryError: Java heap space
        	at java.util.Arrays.copyOf(Arrays.java:3332)
        	at java.lang.AbstractStringBuilder.ensureCapacityInternal(AbstractStringBuilder.java:124)
        java.lang.OutOfMemoryError: GC overhead limit exceeded
        """
    )
    
    time.sleep(1)
    
    # Demo 3: API timeout
    demo_troubleshoot(
        rag,
        "API requests timing out after 30 seconds",
        error_log="""
        [2024-02-08 11:15:30] ERROR: Request to https://api.example.com/data timed out
        [2024-02-08 11:15:30] ERROR: requests.exceptions.Timeout: HTTPSConnectionPool
        [2024-02-08 11:15:30] ERROR: 504 Gateway Timeout
        """
    )
    
    time.sleep(1)
    
    # Demo 4: Compressed log example (long log)
    long_error_log = "\n".join([
        "[INFO] System startup" if i % 5 != 0 else f"[ERROR] Connection failed: attempt {i}"
        for i in range(500)
    ])
    
    demo_troubleshoot(
        rag,
        "SSH connection refused",
        error_log=long_error_log
    )
    
    print_divider()
    print("\n📊 METRICS SUMMARY")
    print_divider()
    print(rag.get_metrics_report())
    
    print("\n✨ Demo complete!")
    print("💡 Try running: streamlit run app.py")

if __name__ == "__main__":
    main()
