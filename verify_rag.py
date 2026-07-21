import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).resolve().parent))

from backend.app.rag_engine import add_document, get_relevant_chunks, list_documents

def test_rag():
    print("=" * 60)
    print("RUNNING RAG PIPELINE VERIFICATION")
    print("=" * 60)
    
    sample_file = Path("data/sample_medical_guide.txt")
    if not sample_file.exists():
        print(f"Error: Sample file not found at {sample_file}")
        sys.exit(1)
        
    print(f"1. Loading and embedding {sample_file}...")
    try:
        result = add_document(sample_file, sample_file.name)
        print(f"   Success! Indexed: {result['filename']}")
        print(f"   Chunks created: {result['chunk_count']}")
        print(f"   File size: {result['size_bytes']} bytes")
    except Exception as e:
        print(f"   Error indexing document: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
        
    print("\n2. Checking listed documents...")
    docs = list_documents()
    print(f"   Documents in DB: {[d['filename'] for d in docs]}")
    
    print("\n3. Testing similarity search retrieval...")
    query = "What is the mechanism of action of Metformin?"
    print(f"   Query: '{query}'")
    chunks = get_relevant_chunks(query, k=2)
    print(f"   Retrieved {len(chunks)} chunks:")
    for idx, chunk in enumerate(chunks):
        source = chunk.metadata.get("source")
        page = chunk.metadata.get("page")
        print(f"   [{idx + 1}] Source: {source} (Page {page})")
        print(f"       Content Snippet: {chunk.page_content[:150]}...")
        print("-" * 50)
        
    if len(chunks) > 0:
        print("\n[PASS] RAG verification successful!")
    else:
        print("\n[FAIL] Failed to retrieve chunks.")
        sys.exit(1)

if __name__ == "__main__":
    test_rag()
