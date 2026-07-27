"""
Test script for document loader.
This tests loading a PDF and extracting text.
"""
from rag.document_loader import load_pdf, load_multiple_pdfs
import logging

# Set up logging to see what's happening
logging.basicConfig(level=logging.INFO)

def test_single_pdf():
    """Test loading a single PDF"""
    print("=" * 60)
    print("Testing Single PDF Load")
    print("=" * 60)
    
    # Try to load a sample PDF
    pdf_path = "data/documents/sample.pdf"
    text = load_pdf(pdf_path)
    
    if text:
        print(f"✓ Successfully loaded PDF!")
        print(f"✓ Text length: {len(text):,} characters")
        print(f"✓ Estimated pages: ~{len(text) // 3000}")  # Rough estimate
        print(f"\n First 500 characters:\n")
        print("-" * 60)
        print(text[:500])
        print("-" * 60)
        print(f"\n Last 300 characters:\n")
        print("-" * 60)
        print(text[-300:])
        print("-" * 60)
    else:
        print("✗ Failed to load PDF")
        print("Make sure you have a PDF at: data/documents/sample.pdf")

if __name__ == "__main__":
    test_single_pdf()
