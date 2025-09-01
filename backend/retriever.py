import os

def chunk_document(text, chunk_size=400):
    """
    Split document text into chunks of approximately chunk_size characters.
    Returns a list of strings (chunks).
    """

    chunks = []
    current = 0
    
    text_length = len(text)

    while current < text_length:
        next_chunk = text[current:chunk_size]
        chunks.append(next_chunk)
        current += chunk_size
    
    return chunks

def simple_retrieve(question, chunks):
    """
    Find the chunk most relevant to the question using naive keyword matching.
    Returns the chunk with the most keyword overlaps.
    """

    question_keywords = set(question.lower().split())

    best_score = 0
    best_chunk = ""

    for chunk in chunks:
        chunk_keywords = set(chunk.lower().split())
        score = len(question_keywords & chunk_keywords)

        if score > best_score:
            best_score = score
            best_chunk = chunk
        
        if best_chunk:
            return best_chunk
        else: 
            return chunks[0] if chunks else ""