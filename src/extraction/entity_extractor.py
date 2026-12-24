import instructor
from ollama import Client as OllamaClient
from openai import OpenAI
from config.settings import OLLAMA_BASE_URL, OLLAMA_MODEL
from src.extraction.models import ExtractionResult
from src.extraction.prompts import EXTRACTION_PROMPT

class EntityExtractor:
    def __init__(self, model: str = OLLAMA_MODEL, host: str = OLLAMA_BASE_URL):
        raw_client = OpenAI(
            base_url=f"{host}/v1",
            api_key="ollama",  # Ollama ignores the key, but the OpenAI client requires one
        )

        self.client = instructor.from_openai(raw_client, mode=instructor.Mode.JSON)
        self.model = model


        # self.client = instructor.from_ollama(
        #     OllamaClient(),
        #     mode=instructor.Mode.JSON,
        # )
        # self.model = model

    def extract(self, text: str) -> ExtractionResult:
        result = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "Extract entities and relations."},
                {"role": "user", "content": EXTRACTION_PROMPT.format(
                    user_interaction_text=text
                )}
            ],
            response_model=ExtractionResult,
        )
        return result