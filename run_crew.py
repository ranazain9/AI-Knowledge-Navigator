from crew.crew import get_crew, read_pdf_content

# Load PDF content
pdf_content = read_pdf_content('my saas project.pdf')

# Initialize crew
crew = get_crew(pdf_content)

# Run all tasks sequentially
print("🚀 Running project analysis, resource search, and code generation...")
result = crew.kickoff()
print("✅ All tasks completed")
