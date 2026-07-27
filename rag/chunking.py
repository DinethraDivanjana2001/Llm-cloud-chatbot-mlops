from langchain.text_splitter import RecursiveCharacterTextSplitter
from typing import List
import logging

logger = logging.getLogger(__name__)


def chunk_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> List[str]:
    """
    Split text into chunks using RecursiveCharacterTextSplitter.
    
    Args:
        text: Input text to chunk
        chunk_size: Maximum size of each chunk
        chunk_overlap: Number of characters to overlap between chunks
        
    Returns:
        List of text chunks
    """
    # Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,  # Use character count
        separators=["\n\n", "\n", ". ", " ", ""]  # Try these in order
    )
    
    # Split text
    chunks = text_splitter.split_text(text)
    
    logger.info(f"Split text into {len(chunks)} chunks")
    logger.info(f"Average chunk size: {sum(len(c) for c in chunks) / len(chunks):.0f} characters")
    
    return chunks


def chunk_documents(documents: List[dict]) -> List[dict]:
    """
    Chunk multiple documents and preserve metadata.
    
    Args:
        documents: List of dicts with 'content' and metadata
        
    Returns:
        List of dicts with chunks and metadata
    """
    all_chunks = []
    
    for doc in documents:
        chunks = chunk_text(doc['content'])
        
        # Add metadata to each chunk
        for i, chunk in enumerate(chunks):
            all_chunks.append({
                'text': chunk,
                'source': doc.get('filename', 'unknown'),
                'chunk_id': i,
                'total_chunks': len(chunks)
            })
    
    logger.info(f"Created {len(all_chunks)} chunks from {len(documents)} documents")
    return all_chunks
