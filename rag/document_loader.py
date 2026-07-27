from pypdf import PdfReader
from pathlib import Path
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


def load_pdf(file_path: str) -> Optional[str]:
    """
    Load a PDF file and extract text content.
    
    Args:
        file_path: Path to the PDF file
        
    Returns:
        Extracted text or None if error occurs
    """
    try:
        pdf_path = Path(file_path)
        
        # Check if file exists
        if not pdf_path.exists():
            logger.error(f"PDF file not found: {file_path}")
            return None
        
        # Read PDF
        reader = PdfReader(pdf_path)
        text_content = []
        
        # Extract text from each page
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text.strip():  # Only add non-empty pages
                text_content.append(text)
                logger.debug(f"Extracted text from page {page_num + 1}")
        
        # Join all pages
        full_text = "\n\n".join(text_content)
        logger.info(f"Successfully loaded PDF: {file_path} ({len(reader.pages)} pages)")
        
        return full_text
        
    except Exception as e:
        logger.error(f"Error loading PDF {file_path}: {str(e)}")
        return None


def load_multiple_pdfs(file_paths: List[str]) -> List[dict]:
    """
    Load multiple PDF files.
    
    Args:
        file_paths: List of PDF file paths
        
    Returns:
        List of dicts with filename and text content
    """
    documents = []
    
    for file_path in file_paths:
        text = load_pdf(file_path)
        if text:
            documents.append({
                "filename": Path(file_path).name,
                "filepath": file_path,
                "content": text
            })
    
    logger.info(f"Loaded {len(documents)} out of {len(file_paths)} PDFs")
    return documents
