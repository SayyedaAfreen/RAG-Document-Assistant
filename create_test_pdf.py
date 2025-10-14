from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_sample_pdf():
    doc = SimpleDocTemplate("test_document.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title = Paragraph("Sample Document for RAG Testing", styles['Title'])
    story.append(title)
    story.append(Spacer(1, 12))
    
    # Read content from text file
    with open('test_document.txt', 'r') as f:
        content = f.read()
    
    # Split content into paragraphs
    paragraphs = content.split('\n\n')
    
    # Add each paragraph
    for para in paragraphs:
        if para.strip():
            p = Paragraph(para.replace('\n', '<br/>'), styles['Normal'])
            story.append(p)
            story.append(Spacer(1, 12))
    
    # Build the PDF
    doc.build(story)
    print("Sample PDF created successfully!")

if __name__ == "__main__":
    create_sample_pdf()