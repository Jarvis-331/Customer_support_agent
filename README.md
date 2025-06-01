# Multi-agent Customer Support Automation

This project uses a multi-agent system built with CrewAI to automate customer support inquiries, specifically tailored for Namal University. It features a Senior Support Representative agent and a Support Quality Assurance Specialist agent to handle and review customer queries.

## Features

-   Automated handling of customer inquiries.
-   Quality assurance for support responses.
-   Integration with Mistral AI models.
-   Web scraping capability to gather information (e.g., from Namal University's website).

## Project Structure

```
.
├── .env                # Environment variables (MISTRAL_API_KEY, etc.) - DO NOT COMMIT
├── .gitignore          # Specifies intentionally untracked files that Git should ignore
├── main.py             # Main application script
├── requirements.txt    # Project dependencies
└── README.md           # This file
```
(Your original `.ipynb` file is also present but not part of the core Python application structure for deployment.)

## Setup

1.  **Clone the repository (if applicable):**
    ```bash
    git clone <your-repository-url>
    cd <repository-name>
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    ```
    Activate the virtual environment:
    -   Windows:
        ```bash
        .\venv\Scripts\activate
        ```
    -   macOS/Linux:
        ```bash
        source venv/bin/activate
        ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory of the project and add your Mistral API key:
    ```env
    MISTRAL_API_KEY="your_mistral_api_key_here"
    MISTRAL_API_BASE="https://api.mistral.ai/v1"
    MISTRAL_MODEL_NAME="mistral-small" # Or your preferred model
    ```
    **Important:** Ensure `.env` is listed in your `.gitignore` file to prevent your API key from being committed to version control.

## Usage

To run the application, execute the `main.py` script:

```bash
python main.py
```

This will process a predefined sample inquiry. You can modify the `if __name__ == "__main__":` block in [`main.py`](main.py:129) to process different inquiries.

## How it Works

The system uses two AI agents:

1.  **Senior Support Representative:** Interacts with the "customer" and uses available tools (like website scraping) to formulate an initial response.
2.  **Support Quality Assurance Specialist:** Reviews the response from the Senior Support Representative to ensure accuracy, completeness, and adherence to quality standards before it's considered final.

The agents and their tasks are managed by a CrewAI `Crew`.