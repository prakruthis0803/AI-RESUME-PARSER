import PyPDF2

def text_from_pdf(pdf_file):
    text = ""
    try:
        # Streamlit's 'uploaded_file' acts like a file already opened in 'rb' mode
        reader = PyPDF2.PdfReader(pdf_file)
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content
        return text
    except Exception as e:
        return f"Error reading PDF: {e}"