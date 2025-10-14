from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_sample_pdf():
    doc = SimpleDocTemplate("sample_document.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title = Paragraph("Sample Document for RAG Testing", styles['Title'])
    story.append(title)
    story.append(Spacer(1, 12))
    
    # Introduction
    intro = Paragraph(
        "This is a sample document created for testing the RAG Document Assistant application. "
        "The application allows users to upload PDF documents, ask questions about their content, "
        "and receive AI-generated answers with source references.",
        styles['Normal']
    )
    story.append(intro)
    story.append(Spacer(1, 12))
    
    # Section 1
    heading1 = Paragraph("How the RAG System Works", styles['Heading1'])
    story.append(heading1)
    
    content1 = Paragraph(
        "The Retrieval-Augmented Generation (RAG) system combines information retrieval with "
        "language generation to provide accurate answers based on document content. The process "
        "involves several steps:",
        styles['Normal']
    )
    story.append(content1)
    story.append(Spacer(1, 12))
    
    # Bullet points
    points = [
        "Document ingestion and text extraction",
        "Text chunking for optimal processing",
        "Embedding generation using transformer models",
        "Vector storage in ChromaDB",
        "Query processing and similarity search",
        "Context retrieval from relevant documents",
        "Answer generation using DeepSeek LLM"
    ]
    
    for point in points:
        p = Paragraph(f"• {point}", styles['Normal'])
        story.append(p)
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    
    # Section 2
    heading2 = Paragraph("Key Features", styles['Heading1'])
    story.append(heading2)
    
    features = [
        "PDF document upload and processing",
        "Semantic search using vector embeddings",
        "Natural language question answering",
        "Source attribution with page numbers",
        "Responsive web interface",
        "Local LLM processing with Ollama"
    ]
    
    for feature in features:
        p = Paragraph(f"• {feature}", styles['Normal'])
        story.append(p)
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    
    # Conclusion
    conclusion = Paragraph(
        "This sample document demonstrates the type of content that can be processed by the "
        "RAG Document Assistant. Users can ask questions like 'How does the RAG system work?' "
        "or 'What are the key features?' and receive context-aware answers with references "
        "to specific parts of the document.",
        styles['Normal']
    )
    story.append(conclusion)
    
    # Build the PDF
    doc.build(story)
    print("Sample PDF created successfully!")

if __name__ == "__main__":
    create_sample_pdf()