"""
Test script for chunking.
This tests splitting text into chunks with overlap.
"""
from rag.document_loader import load_pdf
from rag.chunking import chunk_text
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)

def test_chunking():
    """Test chunking a PDF"""
    print("=" * 60)
    print("Testing Text Chunking")
    print("=" * 60)
    
    # Load PDF
    print("\n1. Loading PDF...")
    text = load_pdf("data/documents/sample.pdf")
    
    if not text:
        print("✗ Failed to load PDF")
        return
    
    print(f"✓ Loaded PDF: {len(text):,} characters")
    
    # Chunk it
    print("\n2. Chunking text...")
    chunks = chunk_text(text, chunk_size=500, chunk_overlap=50)
    
    print(f"✓ Created {len(chunks)} chunks")
    
    # Show statistics
    print("\n3. Chunk Statistics:")
    print("-" * 60)
    chunk_sizes = [len(c) for c in chunks]
    print(f"   Total chunks: {len(chunks)}")
    print(f"   Average size: {sum(chunk_sizes) / len(chunk_sizes):.0f} characters")
    print(f"   Min size: {min(chunk_sizes)} characters")
    print(f"   Max size: {max(chunk_sizes)} characters")
    
    # Show first 3 chunks
    print("\n4. First 3 Chunks:")
    print("-" * 60)
    for i in range(min(3, len(chunks))):
        print(f"\n📄 Chunk {i+1} ({len(chunks[i])} chars):")
        print(chunks[i][:200] + "..." if len(chunks[i]) > 200 else chunks[i])
    
    # Show overlap
    if len(chunks) >= 2:
        print("\n5. Checking Overlap:")
        print("-" * 60)
        # Find common text between chunk 1 and 2
        chunk1_end = chunks[0][-100:]  # Last 100 chars of chunk 1
        chunk2_start = chunks[1][:100]  # First 100 chars of chunk 2
        
        # Find overlap
        overlap_found = False
        for i in range(len(chunk1_end)):
            if chunk2_start.startswith(chunk1_end[i:]):
                overlap_text = chunk1_end[i:]
                print(f"✓ Found {len(overlap_text)} character overlap:")
                print(f"   '{overlap_text[:50]}...'")
                overlap_found = True
                break
        
        if not overlap_found:
            print("⚠ No overlap detected (might be split on paragraph)")

if __name__ == "__main__":
    test_chunking()
