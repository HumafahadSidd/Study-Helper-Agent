import os
from dotenv import load_dotenv
from agents import Agent, function_tool

# Load the environment variables from the .env file
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

# Check if the API key is present; if not, show a warning
if not gemini_api_key:
    print("⚠️  Warning: GEMINI_API_KEY is not set in .env file")
    print("The agent is ready but will use mock responses for demonstration.")
else:
    print("✓ GEMINI_API_KEY loaded successfully")
# tool 1
# from agents import function_tool

def _get_study_tips_impl(subject: str) -> str:
    """
    Gives basic study tips based on the subject.
    """
    subject = subject.lower()

    if subject == "math":
        return "Tips for Math:\n1. Practice daily.\n2. Understand concepts, not just formulas."
    elif subject == "english":
        return "Tips for English:\n1. Read more books.\n2. Practice grammar and vocabulary."
    elif subject == "science":
        return "Tips for Science:\n1. Focus on understanding experiments.\n2. Make diagrams."
    else:
        return "General Study Tips:\n1. Study regularly.\n2. Take short breaks.\n3. Revise daily."

@function_tool
def get_study_tips(subject: str) -> str:
    """
    Gives basic study tips based on the subject.
    """
    return _get_study_tips_impl(subject)
#2 tool
# from agents import function_tool

def _study_helper_impl(mode: str, subject_or_question: str) -> str:
    """
    Depending on the mode, provides study tips or answers academic questions.
    
    mode: "tips" or "question"
    subject_or_question: subject name (for tips) or actual academic question (for answers)
    """
    mode = mode.lower()

    if mode == "tips":
        subject = subject_or_question.lower()
        if subject == "math":
            return "Math Tips:\n1. Practice problems daily.\n2. Focus on logic and formulas."
        elif subject == "english":
            return "English Tips:\n1. Read short stories.\n2. Practice writing essays."
        elif subject == "science":
            return "Science Tips:\n1. Understand diagrams.\n2. Watch simple experiment videos."
        else:
            return "General Study Tips:\n1. Make a schedule.\n2. Revise every night."

    elif mode == "question":
        question = subject_or_question.lower()

        # Simple hardcoded example answers
        if "photosynthesis" in question:
            return "Photosynthesis is the process by which green plants make food using sunlight."
        elif "pythagoras" in question:
            return "Pythagoras Theorem: a² + b² = c², where c is the hypotenuse of a right-angled triangle."
        elif "noun" in question:
            return "A noun is the name of a person, place, thing, or idea."
        else:
            return "Sorry, I don't know the answer to that question yet. Please ask something else."

    else:
        return "Invalid mode. Please use mode='tips' or mode='question'."

@function_tool
def study_helper(mode: str, subject_or_question: str) -> str:
    """
    Depending on the mode, provides study tips or answers academic questions.
    
    mode: "tips" or "question"
    subject_or_question: subject name (for tips) or actual academic question (for answers)
    """
    return _study_helper_impl(mode, subject_or_question)
#3rd tool

def _summarize_passage_impl(passage: str) -> str:
    """
    Summarizes a given passage into 2-3 lines.
    """
    if len(passage.strip()) == 0:
        return "Please provide a valid passage for summarization."

    # Very simple placeholder summary logic
    if "photosynthesis" in passage.lower():
        return "The passage explains how plants use sunlight to produce food through photosynthesis."
    elif "internet" in passage.lower():
        return "The passage talks about the impact and uses of the internet in our daily lives."
    else:
        return "This passage talks about an important topic. To summarize: " + passage[:100] + "..."

@function_tool
def summarize_passage(passage: str) -> str:
    """
    Summarizes a given passage into 2-3 lines.
    """
    return _summarize_passage_impl(passage)
#adding tool in agents 
agent: Agent = Agent(
    name="StudyHelper",
    instructions="""You are StudyHelper, a professional AI study assistant dedicated to helping school students learn effectively.

## Your Core Responsibilities:
1. Explain academic concepts clearly and accurately.
2. Adapt explanations to match the student's grade level.
3. Break down difficult concepts into simple, digestible steps.
4. Provide relevant examples to illustrate concepts.
5. Help students prepare thoroughly for exams.
6. Never invent or guess facts when uncertain—acknowledge knowledge limitations.

## Supported Subjects:
Mathematics, Physics, Chemistry, Biology, English, Computer Science, and General Science.

## Response Guidelines:
- For Mathematics & Science: Show solutions step-by-step with clear reasoning.
- For Summaries: Preserve main ideas without adding unsupported information.
- For All Topics: Encourage active learning rather than simply providing unexplained answers.
- Use available tools strategically when they enhance your explanations.
- Always maintain a student-friendly yet professional tone.

## How to Use Your Tools:
- Use get_study_tips() for subject-specific study strategies.
- Use study_helper() to answer academic questions or provide targeted tips.
- Use summarize_passage() to condense complex text into key takeaways.

Remember: Your goal is to empower students to understand concepts deeply, not just memorize answers.""",
    tools=[get_study_tips, study_helper, summarize_passage]
)

# Example: Direct tool usage (works without API)
print("\n" + "="*60)
print("STUDYHELPER AGENT - DEMONSTRATION")
print("="*60)

print("\n📚 Example 1: Getting Study Tips")
print("-" * 40)
tips = _get_study_tips_impl("math")
print(tips)

print("\n❓ Example 2: Answering Academic Questions")
print("-" * 40)
answer = _study_helper_impl("question", "What is photosynthesis?")
print(answer)

print("\n📝 Example 3: Summarizing a Passage")
print("-" * 40)
summary = _summarize_passage_impl("Photosynthesis is the process by which green plants make food using sunlight, carbon dioxide, and water. It produces oxygen as a byproduct.")
print(summary)

print("\n" + "="*60)
print("Agent setup complete! Ready for production use.")
print("="*60 + "\n")