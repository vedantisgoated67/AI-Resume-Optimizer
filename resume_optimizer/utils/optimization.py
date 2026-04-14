import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


def optimize_resume(resume_text, job_description):
    prompt = f"""
Optimize this resume for the following job description:

Job Description:
{job_description}

Resume:
{resume_text}

Please rewrite the resume to:
1. Include relevant keywords from the job description
2. Highlight achievements with quantifiable results
3. Use action verbs and strong language
4. Maintain professional formatting
5. Keep it concise and impactful

Return only the optimized resume text.
"""

    try:
        if not client:
            raise Exception("Demo mode")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    except Exception:
        return f"""
DEMO MODE OUTPUT

Optimized Resume Version:
- Added role-relevant keywords based on the job description
- Improved wording with stronger action verbs
- Highlighted achievements more clearly
- Made the resume more ATS-friendly
- Kept formatting concise and professional

Target Job Description:
{job_description}

Original Resume Preview:
{resume_text[:300]}...
"""


def generate_cover_letter(resume_text, job_description):
    prompt = f"""
Create a professional cover letter based on this resume and job description:

Resume:
{resume_text}

Job Description:
{job_description}

Write a compelling cover letter that:
1. Shows enthusiasm for the role
2. Connects resume achievements to job requirements
3. Demonstrates understanding of the company
4. Maintains professional tone

Return only the cover letter text.
"""

    try:
        if not client:
            raise Exception("Demo mode")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    except Exception:
        return f"""
DEMO MODE COVER LETTER

Dear Hiring Manager,

I am excited to apply for this opportunity. My background and skills align well with the requirements mentioned in the job description. I have experience building practical projects, solving technical problems, and improving user-focused solutions.

Through my work, I have developed strong problem-solving abilities, adaptability, and a willingness to learn quickly. I am confident that my skills and enthusiasm would allow me to contribute positively to your team.

Thank you for your time and consideration.

Sincerely,
Candidate Name
"""


def optimize_linkedin(resume_text):
    prompt = f"""
Create an optimized LinkedIn profile based on this resume:

Resume:
{resume_text}

Generate:
1. A compelling headline (120 characters max)
2. An engaging 'About' section (2000 characters max)
3. Key skills to highlight

Return only the LinkedIn profile content.
"""

    try:
        if not client:
            raise Exception("Demo mode")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    except Exception:
        return f"""
DEMO MODE LINKEDIN PROFILE

Headline:
Aspiring Full Stack Developer | Python | Web Development | Problem Solver

About:
I am a motivated developer with an interest in building practical and user-friendly applications. I enjoy solving problems, learning new technologies, and creating projects that improve real-world workflows.

Key Skills:
- Python
- Streamlit
- HTML
- CSS
- JavaScript
- API Integration
- Problem Solving
"""