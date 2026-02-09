import spacy
import re

nlp = spacy.load("en_core_web_sm")

def parse_resume(raw_text):
    doc = nlp(raw_text)
    data = {"Name": "Not Found", "Email": "Not Found", "Skills": []}
    
    # IMPROVED NAME EXTRACTION
    # Rule: Usually, the name is in the first 3 lines of a resume.
    lines = [line.strip() for line in raw_text.split('\n') if line.strip()]
    header_text = " ".join(lines[:3]) # Look at the top 3 lines
    
    # Fallback 1: Try NLP on the header only
    header_doc = nlp(header_text)
    for ent in header_doc.ents:
        if ent.label_ == "PERSON":
            data["Name"] = ent.text
            break
            
    # Fallback 2: Simple Regex for Title Case names (e.g., "Prakruthi S")
    if data["Name"] == "Not Found" or data["Name"] == "Jupyter Notebook":
        name_match = re.search(r'^([A-Z][a-z]+(?:\s[A-Z][a-z.]*)+)', header_text)
        if name_match:
            data["Name"] = name_match.group(1)

    # EMAIL & SKILLS (Keep your existing logic here)
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_search = re.search(email_pattern, raw_text)
    if email_search: data["Email"] = email_search.group()
    
    skill_bank = ["Python", "Java", "Machine Learning", "SQL", "C", "HTML", "CSS", "PHP"]
    data["Skills"] = [s for s in skill_bank if s.lower() in raw_text.lower()]
            
    return data