import re


def calculate_ats_score(resume_text, job_description):
    job_keywords = re.findall(r'\b\w+\b', job_description.lower())
    resume_keywords = re.findall(r'\b\w+\b', resume_text.lower())
    
    matched_keywords = set(job_keywords) & set(resume_keywords)
    missing_keywords = set(job_keywords) - set(resume_keywords)
    
    score = min(100, int((len(matched_keywords) / len(job_keywords)) * 100))
    
    return {
        'score': score,
        'matched_keywords': len(matched_keywords),
        'missing_keywords': len(missing_keywords)
    }