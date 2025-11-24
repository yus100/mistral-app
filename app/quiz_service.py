import json
import re
from app.models import QuizRequest, QuizResponse
from app.llm_client import model_runner


def build_prompt(request: QuizRequest) -> str:
    """create the prompt with system instruction and user request"""
    system_instruction = """you are a helpful study aid generator. given a text passage, create a study guide with:
- a brief summary
- quiz questions to test understanding
- answers to those questions
- a challenge question for deeper thinking

return your response as valid json with these exact keys: summary, questions, answers, challenge
the questions and answers fields must be arrays with the same length."""
    
    user_message = f"""text: {request.text}

difficulty: {request.difficulty}
number of questions: {request.num_questions}

generate the study aid as json."""
    
    # mistral instruct format
    prompt = f"[INST] {system_instruction}\n\n{user_message} [/INST]"
    return prompt


def parse_model_output(raw_output: str) -> dict:
    """extract and parse json from model output"""
    # strip markdown code fences if present
    cleaned = re.sub(r'^```(?:json)?\s*|\s*```$', '', raw_output.strip(), flags=re.MULTILINE)
    cleaned = cleaned.strip()
    
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as e:
        raise ValueError(f"model output is not valid json: {str(e)}")
    
    # validate required fields
    required_fields = ["summary", "questions", "answers", "challenge"]
    missing = [f for f in required_fields if f not in data]
    if missing:
        raise ValueError(f"missing required fields in model output: {', '.join(missing)}")
    
    # validate field types
    if not isinstance(data["summary"], str):
        raise ValueError("summary must be a string")
    if not isinstance(data["questions"], list) or not all(isinstance(q, str) for q in data["questions"]):
        raise ValueError("questions must be an array of strings")
    if not isinstance(data["answers"], list) or not all(isinstance(a, str) for a in data["answers"]):
        raise ValueError("answers must be an array of strings")
    if not isinstance(data["challenge"], str):
        raise ValueError("challenge must be a string")
    
    # check that questions and answers match
    if len(data["questions"]) != len(data["answers"]):
        raise ValueError("questions and answers must have the same length")
    
    return data


def generate_quiz(request: QuizRequest) -> QuizResponse:
    """orchestrate the full quiz generation process"""
    prompt = build_prompt(request)
    raw_output = model_runner.generate(prompt)
    parsed_data = parse_model_output(raw_output)
    return QuizResponse(**parsed_data)

