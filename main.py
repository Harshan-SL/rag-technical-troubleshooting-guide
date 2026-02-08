import io
import sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from rag import ITTroubleshootingRAG


def main():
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


if __name__ == "__main__":
    main()
