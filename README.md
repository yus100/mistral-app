# mistral micro tutor

a fastapi service powered by a small mistral model that generates structured study aids from text passages.

## features

- **quiz generation endpoint**: transforms any text into a study guide with summary, quiz questions, answers, and a challenge prompt
- **structured json output**: clean, predictable responses easy to parse and integrate
- **vllm powered**: efficient inference using a sub-10b parameter mistral model
- **comprehensive testing**: full test suite that runs without loading the model
- **simple setup**: straightforward installation and usage

## requirements

- python 3.10 or higher
- 16gb+ ram recommended
- gpu optional but recommended for faster inference
- cuda-compatible gpu if using gpu acceleration

## installation

### 1. clone or download this project

```bash
cd mistral-app
```

### 2. create a virtual environment

```bash
python -m venv venv
```

### 3. activate the virtual environment

windows:
```bash
venv\Scripts\activate
```

linux/mac:
```bash
source venv/bin/activate
```

### 4. install dependencies

```bash
pip install -r requirements.txt
```

### 5. model download

vllm will automatically download the mistral model on first run. the default model is `mistralai/Mistral-7B-Instruct-v0.3` (approximately 7b parameters). first startup may take a few minutes while the model downloads.

## running the server

start the server with uvicorn:

```bash
uvicorn app.main:app --reload
```

the api will be available at `http://localhost:8000`

you can view the interactive api docs at `http://localhost:8000/docs`

## api usage

### health check

verify the service is running:

```bash
curl http://localhost:8000/health
```

response:
```json
{
  "status": "ok"
}
```

### generate quiz

create a study aid from text:

**using curl:**

```bash
curl -X POST http://localhost:8000/generate_quiz \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"photosynthesis is the process by which plants convert sunlight into energy. chlorophyll in plant cells absorbs light energy and uses it to combine carbon dioxide and water into glucose and oxygen.\", \"difficulty\": \"medium\", \"num_questions\": 3}"
```

**using httpie:**

```bash
http POST http://localhost:8000/generate_quiz \
  text="photosynthesis is the process by which plants convert sunlight into energy. chlorophyll in plant cells absorbs light energy and uses it to combine carbon dioxide and water into glucose and oxygen." \
  difficulty=medium \
  num_questions:=3
```

**request parameters:**

- `text` (required): text passage to generate quiz from (minimum 10 characters)
- `difficulty` (optional): one of "easy", "medium", "hard" (default: "medium")
- `num_questions` (optional): number of questions to generate, 1-10 (default: 3)

**response format:**

```json
{
  "summary": "brief summary of the text",
  "questions": [
    "question 1?",
    "question 2?",
    "question 3?"
  ],
  "answers": [
    "answer to question 1",
    "answer to question 2",
    "answer to question 3"
  ],
  "challenge": "a deeper thinking question"
}
```

## testing

run the test suite:

```bash
pytest -v
```

**important**: tests use mocked models and do not require loading the actual mistral model. tests can run on any machine without gpu or significant memory.

test coverage includes:
- health endpoint verification
- quiz generation with valid inputs
- input validation (text length, difficulty, question count)
- json parsing edge cases
- error handling for malformed model outputs

## configuration

### model selection

change the model by setting the `MODEL_NAME` environment variable:

```bash
export MODEL_NAME="mistralai/Mistral-7B-Instruct-v0.2"
uvicorn app.main:app --reload
```

### memory requirements

- **cpu only**: 16gb+ ram recommended for mistral-7b
- **gpu**: 8gb+ vram for comfortable inference
- smaller models will use less memory

## project structure

```
mistral-app/
├── app/
│   ├── __init__.py
│   ├── main.py           # fastapi application and endpoints
│   ├── models.py         # pydantic request/response models
│   ├── llm_client.py     # vllm model runner wrapper
│   └── quiz_service.py   # prompt building and json parsing
├── tests/
│   ├── __init__.py
│   ├── conftest.py       # pytest fixtures and mocks
│   ├── test_health.py    # health endpoint tests
│   ├── test_quiz_endpoint.py     # quiz generation tests
│   ├── test_validation.py        # input validation tests
│   └── test_json_parsing.py      # json parsing tests
├── requirements.txt
└── README.md
```

## suggested extensions

- **streaming responses**: add server-sent events for progressive output
- **additional difficulty levels**: fine-tune prompts for more granular difficulty
- **multi-language support**: accept and generate content in different languages
- **caching layer**: cache responses for identical inputs
- **batch processing**: handle multiple text passages in one request
- **custom question types**: support multiple choice, true/false, fill-in-blank
- **export formats**: generate quizzes in markdown, pdf, or quiz platform formats

## troubleshooting

**model download fails**: ensure you have a stable internet connection and sufficient disk space (~14gb for mistral-7b)

**out of memory errors**: try a smaller model or ensure your system meets memory requirements

**slow inference on cpu**: this is expected. consider using a gpu or smaller model for faster responses

**import errors**: ensure all dependencies are installed in your virtual environment

## license

this is a sample project for demonstration purposes.

