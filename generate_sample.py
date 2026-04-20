from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Sample Applicant Resume', 0, 1, 'C')
        self.ln(5)

resume_text = """
John Doe
Software Engineer
Email: johndoe@example.com | Phone: (123) 456-7890 | LinkedIn: linkedin.com/in/johndoe | GitHub: github.com/johndoe

SUMMARY
Highly motivated and experienced Full Stack Software Engineer with over 4 years of experience building scalable web applications. Proficient in Python, React, TypeScript, and Node.js. Strong background in developing AI-driven solutions and microservices.

PROFESSIONAL EXPERIENCE
Senior Software Engineer @ TechCorp Solutions (Jan 2021 - Present)
- Designed and implemented a high-performance RESTful API using FastAPI and Python, reducing latency by 40%.
- Led a team of 4 frontend developers to migrate a legacy AngularJS app to React and TypeScript.
- Integrated OpenAI and Anthropic large language models to automate resume analysis, saving HR 20 hours per week.
- Managed database architecture using MongoDB and PostgreSQL.

Software Engineer @ StartupLab (Jun 2018 - Dec 2020)
- Developed responsive UI components using React and TailwindCSS.
- Built backend services in Node.js and Express.
- Automated CI/CD pipelines using GitHub Actions and Docker, reducing deployment time by 50%.
- Contributed to open-source projects focused on accessibility in web design.

EDUCATION
Bachelor of Science in Computer Science
University of Technology, 2014 - 2018
- GPA: 3.8/4.0
- Coursework: Data Structures, Algorithms, Artificial Intelligence, Web Development.

SKILLS
- Languages: Python, JavaScript, TypeScript, SQL, HTML/CSS
- Frameworks/Libraries: React, FastAPI, Node.js, Express, Next.js, Django
- Tools/Technologies: Git, Docker, AWS (EC2, S3, RDS), Firebase, MongoDB, PostgreSQL
- Soft Skills: Team Leadership, Agile Methodology, Communication, Problem Solving

CERTIFICATIONS
- AWS Certified Developer - Associate (2022)
- Certified Kubernetes Administrator (2023)
"""

pdf = PDF()
pdf.add_page()
pdf.set_font("Arial", size=11)

for line in resume_text.split("\n"):
    pdf.cell(0, 5, txt=line, ln=1)

pdf.output("sample_resume.pdf")
print("Successfully generated sample_resume.pdf")
