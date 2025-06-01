# Warning control
import warnings
warnings.filterwarnings('ignore')

from crewai import Agent, Task, Crew
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set Mistral API configuration
# Ensure MISTRAL_API_KEY is set in your .env file
mistral_api_key = os.getenv("MISTRAL_API_KEY")
if not mistral_api_key:
    raise ValueError("MISTRAL_API_KEY not found in environment variables. Please set it in your .env file.")

os.environ["MISTRAL_API_KEY"] = mistral_api_key
os.environ["MISTRAL_API_BASE"] = os.getenv("MISTRAL_API_BASE", "https://api.mistral.ai/v1")
os.environ["MISTRAL_MODEL_NAME"] = os.getenv("MISTRAL_MODEL_NAME", "mistral-small")

# Role Playing, Focus and Cooperation
support_agent = Agent(
    role="Senior Support Representative",
    goal="Be the most helpful and friendly support Representative in the team",
    backstory=(
        "You work at Namal University (https://namal.edu.pk/) and "
        "are now working on providing support to {customer}, a super important customer "
        "for your company."
        "You need to make sure that you provide the best support!"
        "Make sure to provide full complete answers, and make no assumptions."
    ),
    allow_delegation=False,
    verbose=True
)

support_quality_assurance_agent = Agent(
    role="Support Quality Assurance Specialist",
    goal="Get the recognition for providing the best quality assurance in your team",
    backstory=(
        "You work at Namal University (https://namal.edu.pk/) and "
        "are now working with your team on a request from {customer} ensuring that "
        "the support representative is providing the best support possible.\n"
        "You need to make sure that the support representative is providing full "
        "complete answers, and make no assumptions."
    ),
    verbose=True
)

# Tools, Guardrails and Memory
from crewai_tools import ScrapeWebsiteTool

import utils.transport
import utils.session
docs_scrape_tool = ScrapeWebsiteTool(
    website_url="https://namal.edu.pk/apply"
)

# Creating Tasks
inquiry_resolution = Task(
    description=(
        "{customer} just reached out with a super important ask:\n"
        "{inquiry}\n\n"
        "{person} from {customer} is the one that reached out. "
        "Make sure to use everything you know to provide the best support possible."
        "You must strive to provide a complete and accurate response to the customer's inquiry."
    ),
    expected_output=(
        "A detailed, informative response to the customer's inquiry that addresses "
        "all aspects of their question.\n"
        "The response should include references to everything you used to find the answer, "
        "including external data or solutions. "
        "Ensure the answer is complete, leaving no questions unanswered, and maintain a helpful and friendly "
        "tone throughout."
    ),
    tools=[docs_scrape_tool],
    agent=support_agent,
)

quality_assurance_review = Task(
    description=(
        "Review the response drafted by the Senior Support Representative for {customer}'s inquiry. "
        "Ensure that the answer is comprehensive, accurate, and adheres to the "
        "high-quality standards expected for customer support.\n"
        "Verify that all parts of the customer's inquiry have been addressed "
        "thoroughly, with a helpful and friendly tone.\n"
        "Check for references and sources used to find the information, "
        "ensuring the response is well-supported and leaves no questions unanswered."
    ),
    expected_output=(
        "A final, detailed, and informative response ready to be sent to the customer.\n"
        "This response should fully address the customer's inquiry, incorporating all "
        "relevant feedback and improvements.\n"
        "Don't be too formal, we are a chill and cool company "
        "but maintain a professional and friendly tone throughout."
    ),
    agent=support_quality_assurance_agent,
)

# Creating the Crew
crew = Crew(
    agents=[support_agent, support_quality_assurance_agent],
    tasks=[inquiry_resolution, quality_assurance_review],
    verbose=False, # Set to True for detailed crew execution logs
    memory=True
)

# Running the Crew
def run_crew(customer_name, person_name, inquiry_text):
    inputs = {
        "customer": customer_name,
        "person": person_name,
        "inquiry": inquiry_text
    }
    result = crew.kickoff(inputs=inputs)
    return result

if __name__ == "__main__":
    # Example Usage:
    customer = "Saadi"
    person = "Jaleed"
    inquiry = (
        "I need your help in the process of admission in Namal University. "
        "I want to know what is the process and what is the eligibility criteria. "
        "Can you provide guidance?"
    )

    print(f"Processing inquiry for {customer} from {person}...")
    crew_result = run_crew(customer_name=customer, person_name=person, inquiry_text=inquiry)

    print("\n\n--- Crew Execution Result ---")
    # The .raw attribute often contains the final markdown or text output.
    # Depending on the crew's final task, this might vary.
    if hasattr(crew_result, 'raw') and crew_result.raw:
        print(crew_result.raw)
    elif isinstance(crew_result, str):
        print(crew_result)
    else:
        print("Crew finished execution. Full result object:")
        print(crew_result)

    # If you want to specifically print outputs from tasks:
    # print("\n--- Task Outputs ---")
    # for task_output in crew_result.tasks_output:
    # print(f"Task: {task_output.task.description}")
    # print(f"Output: {task_output.raw_output}") # or .exported_output
    # print("-" * 20)