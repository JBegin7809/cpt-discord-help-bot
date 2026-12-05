
# CPT Discord Help Bot
# Ollama API Integration
# Jeff Begin & Alan Crawford

# Libraries
import os
import logging
import httpx

from ollama import Client, ResponseError
from dotenv import load_dotenv

# Configure logging
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Ollama configuration
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://project_ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "helpbot")


# Create the Ollama API client
ollama_client = Client(
    host=OLLAMA_HOST,
    timeout=120.0
)

# Send a question to Ollama and return the AI response
def get_ollama_response(question):
    # Check that a model has been configured
    if not OLLAMA_MODEL:
        logger.warning("No Ollama model has been configured")
        return "The AI model has not been configured yet."


    # Send the question to Ollama
    try:
        response = ollama_client.chat(
            model=OLLAMA_MODEL,
            messages=[{"role": "user", "content": question}],
            think=False,
            options={
                "num_predict": 512
            }
        )

        # Extract and validate the AI response
        answer = response.message.content

        # Handle empty or invalid AI responses
        if not isinstance(answer, str) or not answer.strip():
            logger.warning("Ollama returned an empty or invalid response")
            return "The AI returned an empty response. Please try again."

        return answer.strip()

    except ResponseError as error:
        logger.error("Ollama API error: %s", error)
        return "The AI server returned an error. Please try again later."

     # Handle AI request timeouts
    except httpx.TimeoutException as error:
        logger.warning("Ollama request timed out: %s", error)
        return "The AI server took too long to respond. Please try again later."

    # Handle connection and other request errors
    except (httpx.RequestError, ConnectionError) as error:
        logger.error("Ollama connection error: %s", error)
        return "Unable to connect to the AI server. Please try again later."

    except Exception:
        logger.exception("Unexpected error communicating with Ollama")
        return "An unexpected error occurred. Please try again later."

