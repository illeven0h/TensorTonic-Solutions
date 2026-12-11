def chunk_document(text, chunk_size, overlap):
    """
    Returns: normalized overlapping text chunks
    """
    words = text.split()
    count = len(words)
    if not words:
        return []
    print(words)
    chunks = []
    step = chunk_size-overlap
    
    for i in range(0, count, step):
        window = words[i:i+chunk_size]
        print(window)
        chunks.append(" ".join(window))
        if i + chunk_size >= len(words):
            break
            
    return chunks        
        