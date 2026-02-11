import re
from typing import List, Dict
from tfidf import SimpleTFIDF
from utils import compress_error_log
<<<<<<< HEAD
from metrics import MetricsTracker, QueryTimer
import config
=======
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f


class ITTroubleshootingRAG:
    def __init__(self, knowledge_base_path: str = "knowledge_base.txt"):
        print("🚀 Initializing IT Troubleshooting RAG (Standalone)")
        self.kb_path = knowledge_base_path
        self.tfidf = SimpleTFIDF()
        self.documents = []
        self.metadata = []
<<<<<<< HEAD
        self.metrics = MetricsTracker() if config.ENABLE_METRICS else None
=======
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f

        self.load_knowledge_base()
        print("✅ System ready")

    def parse_knowledge_base(self, content: str) -> List[Dict]:
        documents = []
        sections = re.split(r'\n## Error:', content)

        for section in sections[1:]:
            lines = section.strip().split('\n')
            title = lines[0].strip()

            error_code = symptoms = solution = related = ""
            current = None
            solution_lines = []

            for line in lines[1:]:
                if line.startswith("**Error Code:**"):
                    error_code = line.replace("**Error Code:**", "").strip()
                elif line.startswith("**Symptoms:**"):
                    symptoms = line.replace("**Symptoms:**", "").strip()
                elif line.startswith("**Solution:**"):
                    current = "solution"
                elif line.startswith("**Related Errors:**"):
                    related = line.replace("**Related Errors:**", "").strip()
                    current = None
                elif current == "solution" and line.strip():
                    solution_lines.append(line.strip())

            solution = "\n".join(solution_lines)

            documents.append({
                "title": title,
                "error_code": error_code,
                "symptoms": symptoms,
                "related_errors": related,
                "full_text": (
                    f"Error: {title}\n"
                    f"Code: {error_code}\n"
                    f"Symptoms: {symptoms}\n"
                    f"Solution: {solution}\n"
                    f"Related: {related}"
                )
            })

        return documents

    def load_knowledge_base(self):
        with open(self.kb_path, encoding="utf-8") as f:
            content = f.read()

        parsed = self.parse_knowledge_base(content)
        self.documents = [d["full_text"] for d in parsed]
        self.metadata = [
            {
                "title": d["title"],
                "error_code": d["error_code"],
                "symptoms": d["symptoms"],
                "related_errors": d["related_errors"]
            }
            for d in parsed
        ]

        self.tfidf.fit(self.documents)

    def search(self, query: str, top_k: int = 3):
        hits = self.tfidf.search(query, top_k)
        return [
            {
                "document": self.documents[i],
                "metadata": self.metadata[i],
                "similarity": score
            }
            for i, score in hits
        ]

    def troubleshoot(self, description: str, error_log: str = ""):
<<<<<<< HEAD
        # Time the query
        with QueryTimer() as timer:
            query = description
            compressed = None
            compressed_size = None

            if error_log:
                compressed = compress_error_log(error_log)
                compressed_size = len(compressed) if compressed else 0
                query += f"\n{compressed}"

            results = self.search(query)
        
        # Log metrics
        if self.metrics:
            self.metrics.log_query(
                query=description,
                error_log=error_log,
                results=results,
                response_time=timer.elapsed,
                compressed_log_size=compressed_size
            )
=======
        query = description
        compressed = None

        if error_log:
            compressed = compress_error_log(error_log)
            query += f"\n{compressed}"
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f

        return {
            "query": description,
            "compressed_log": compressed,
<<<<<<< HEAD
            "results": results,
            "response_time_ms": round(timer.elapsed * 1000, 2)
        }
    
    def get_metrics_report(self) -> str:
        """Get metrics report"""
        if self.metrics:
            return self.metrics.generate_report()
        return "Metrics tracking is disabled."
=======
            "results": self.search(query)
        }
>>>>>>> a1c9ec703a4fc20888176539c293f7be2117563f
