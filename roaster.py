import os
import json
from datetime import datetime
from dotenv import load_dotenv
import anthropic
import time

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SAMPLE_JD = """
Solutions Architect — AWS Partner
Requirements:
- AWS Certified Solutions Architect Professional
- 5+ years cloud architecture experience
- Strong knowledge of serverless, containers, and IaC
- Experience with multi-region deployments
- FinOps and cost optimization experience
- Strong communication skills
"""

SAMPLE_RESUME = """
Aishat Olatunji
Cloud Engineer | AWS SA Professional

Experience:
- Cloud Engineer at current company (2 years)
- Built serverless applications using Lambda and DynamoDB
- Managed AWS infrastructure for 50+ microservices

Education:
- MS Computer Science — ETSU
- BA Applied Statistics

Certifications:
- AWS Solutions Architect Professional

Skills:
- AWS, Python, Node.js, Terraform
- Lambda, DynamoDB, S3, CloudWatch
"""

def roast_resume(resume, job_description):
    print("Roasting resume with Claude AI...")

    prompt = f"""
You are a brutally honest but helpful career coach specializing in cloud engineering roles.

Roast this resume against the job description. Be direct, specific and actionable.

Provide:
1. MATCH SCORE out of 100
2. WHAT IS WORKING (strengths that match the JD)
3. WHAT NEEDS WORK (gaps and weaknesses)
4. MISSING KEYWORDS (important terms from JD not in resume)
5. REWRITTEN BULLET POINTS (improve 3 weak bullets)
6. ONE PARAGRAPH SUMMARY (what the hiring manager will think)

JOB DESCRIPTION:
{job_description}

RESUME:
{resume}

Be honest but constructive. The goal is to help them get the job.
    """

    for attempt in range(3):
        try:
            message = client.messages.create(
                model="claude-opus-4-5",
                max_tokens=800,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < 2:
                time.sleep(5)

    return "Roast unavailable"

def run():
    print("Resume Roaster")
    print("==============\n")

    print("Step 1: Loading resume and job description...")
    print("Job: Solutions Architect — AWS Partner")
    print("Candidate: Aishat Olatunji\n")

    print("Step 2: Roasting with Claude AI...")
    roast = roast_resume(SAMPLE_RESUME, SAMPLE_JD)

    print("\n" + "="*50)
    print("RESUME ROAST RESULTS")
    print("="*50 + "\n")
    print(roast)

    report = {
        'timestamp': datetime.now().isoformat(),
        'job_description': SAMPLE_JD,
        'resume': SAMPLE_RESUME,
        'roast': roast
    }

    with open('roast_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    print("\nReport saved to roast_report.json")
    print("\nResume Roaster complete!")

if __name__ == "__main__":
    run()