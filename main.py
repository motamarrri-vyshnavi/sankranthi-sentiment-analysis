
import json
import logging
import time

from datetime import date
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY, GEMINI_MODEL
from prompt import MASTER_PROMPT
from response_schema import SankranthiReport


# -----------------------------------------
# 1. Logging configuration
# -----------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


# -----------------------------------------
# 2. Required states
# -----------------------------------------

EXPECTED_STATES = {
    "Andhra Pradesh",
    "Telangana",
    "Tamil Nadu",
    "Kerala",
    "Karnataka"
}


# -----------------------------------------
# 3. Configuration validation
# -----------------------------------------

def validate_config():

    if not GOOGLE_API_KEY:
        raise ValueError(
            "Google API key not found. Check your .env file."
        )

    if not GEMINI_MODEL:
        raise ValueError(
            "Gemini model name not found in your .env file."
        )


# -----------------------------------------
# 4. Create Gemini model
# -----------------------------------------

def create_gemini_model():

    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY,
        max_retries=1
    )


# -----------------------------------------
# 5. Create LangChain chain
# -----------------------------------------

def create_analysis_chain():

    prompt = ChatPromptTemplate.from_messages([
        ("system", MASTER_PROMPT),

        (
            "human",
            "Prepare the complete Sankranthi 2027 "
            "analysis. Analysis date: {analysis_date}."
        )
    ])

    llm = create_gemini_model()

    structured_llm = llm.with_structured_output(
        SankranthiReport
    )

    chain = prompt | structured_llm

    return chain


# -----------------------------------------
# 6. Retry temporary API errors
# -----------------------------------------

def invoke_with_retry(
    chain,
    inputs,
    max_attempts=3
):

    temporary_error_codes = (
        "503",
        "UNAVAILABLE",
        "429",
        "RESOURCE_EXHAUSTED",
        "500",
        "502",
        "504",
        "INTERNAL"
    )

    for attempt in range(1, max_attempts + 1):

        try:

            logging.info(
                f"Gemini request: attempt {attempt}/{max_attempts}"
            )

            response = chain.invoke(inputs)

            return response

        except Exception as error:

            error_message = str(error).upper()

            is_temporary_error = any(
                code in error_message
                for code in temporary_error_codes
            )

            if not is_temporary_error:
                raise

            if attempt == max_attempts:
                logging.error(
                    "Gemini API failed after all retry attempts."
                )
                raise

            wait_seconds = 5 * attempt

            logging.warning(
                f"Temporary Gemini API error: {error}"
            )

            logging.warning(
                f"Retrying in {wait_seconds} seconds..."
            )

            time.sleep(wait_seconds)


# -----------------------------------------
# 7. Validate state information
# -----------------------------------------

def validate_states(report):

    actual_states = [
        item.state for item in report.states
    ]

    actual_state_set = set(actual_states)

    if len(actual_states) != 5:

        raise ValueError(
            "The report must contain exactly five states."
        )

    if len(actual_state_set) != len(actual_states):

        raise ValueError(
            "Duplicate states found in the report."
        )

    missing_states = EXPECTED_STATES - actual_state_set

    if missing_states:

        raise ValueError(
            f"Missing required states: {missing_states}"
        )

    logging.info(
        "All five required states validated successfully."
    )


# -----------------------------------------
# 8. Save JSON output
# -----------------------------------------

def save_json(report):

    # Create output folder
    output_folder = (
        Path(__file__).resolve().parent / "output"
    )

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_folder / "sankranthi_analysis.json"
    )

    # Convert Pydantic model into JSON-compatible data
    report_data = report.model_dump(mode="json")

    # Save through a temporary file first
    temporary_file = output_file.with_suffix(".tmp")

    with open(
        temporary_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    temporary_file.replace(output_file)

    logging.info(
        f"JSON report saved successfully: {output_file}"
    )


# -----------------------------------------
# 9. Main execution
# -----------------------------------------

def main():

    try:

        logging.info(
            "Starting Sankranthi 2027 analysis..."
        )

        # Step 1: Validate configuration
        validate_config()

        # Step 2: Create LangChain chain
        logging.info(
            "Creating Gemini analysis chain..."
        )

        chain = create_analysis_chain()

        # Step 3: Prepare input
        inputs = {
            "analysis_date": date.today().isoformat()
        }

        # Step 4: Send request to Gemini
        logging.info(
            "Sending master prompt to Gemini..."
        )

        response = invoke_with_retry(
            chain,
            inputs,
            max_attempts=3
        )

        logging.info(
            "Gemini response received successfully."
        )

        # Step 5: Validate states
        validate_states(response)

        # Step 6: Save JSON
        save_json(response)

        # Step 7: Display result
        print(
            "\n========== SANKRANTHI ANALYSIS RESULT ==========\n"
        )

        print(
            json.dumps(
                response.model_dump(mode="json"),
                indent=4,
                ensure_ascii=False
            )
        )

        logging.info(
            "Sankranthi analysis completed successfully."
        )

    except ValueError as error:

        logging.error(
            f"Validation error: {error}"
        )

    except Exception:

        logging.exception(
            "Analysis failed. Check the error details above."
        )


# -----------------------------------------
# 10. Program entry point
# -----------------------------------------

if __name__ == "__main__":

    main()
