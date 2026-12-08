from google import genai
import config
import json

client = genai.Client(api_key=config.API_KEY)


def _is_service_unavailable(error):
    status_code = getattr(error, "status_code", None)
    if status_code is None:
        status_code = getattr(getattr(error, "response", None), "status_code", None)
    return status_code == 503


def ask_llm(user_message, previous_interaction_id=None, model=None):
    model = model or config.MODEL
    request = {
        "model": model,
        "input": user_message,
        "system_instruction": config.SYSTEM_PROMPT,
        "generation_config": {"max_output_tokens": config.MAX_TOKENS},
        "response_format": {
            "type": "text",
            "mime_type": "application/json",
            "schema": {
                "type": "object",
                "properties": {
                    "in_scope": {"type": "boolean"},
                    "answer": {"type": "string"},
                },
                "required": ["in_scope", "answer"],
            },
        },
    }
    if previous_interaction_id:
        request["previous_interaction_id"] = previous_interaction_id

    try:
        response = client.interactions.create(**request)
    except Exception as error:
        if not _is_service_unavailable(error) or model == config.FALLBACK_MODEL:
            raise

        model = config.FALLBACK_MODEL
        request["model"] = model
        try:
            response = client.interactions.create(**request)
        except Exception as fallback_error:
            if _is_service_unavailable(fallback_error):
                return (
                    "The AI service is temporarily unavailable. Please try again shortly.",
                    previous_interaction_id,
                    model,
                )
            raise

    try:
        result = json.loads(response.output_text)
    except (TypeError, json.JSONDecodeError):
        return "i cannot handle this question", response.id, model

    if not result.get("in_scope"):
        return "i cannot handle this question", response.id, model
    return result.get("answer", "i cannot handle this question"), response.id, model