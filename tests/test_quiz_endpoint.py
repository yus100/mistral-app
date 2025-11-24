import json


def test_generate_quiz_success(client, mock_model_runner):
    """test successful quiz generation with valid model output"""
    mock_output = json.dumps({
        "summary": "this is a test summary",
        "questions": ["what is question 1?", "what is question 2?"],
        "answers": ["answer 1", "answer 2"],
        "challenge": "think deeper about this topic"
    })
    mock_model_runner.generate.return_value = mock_output
    
    request_data = {
        "text": "this is some sample text for testing the quiz generation",
        "difficulty": "medium",
        "num_questions": 2
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "summary" in data
    assert "questions" in data
    assert "answers" in data
    assert "challenge" in data
    assert len(data["questions"]) == len(data["answers"])


def test_generate_quiz_with_defaults(client, mock_model_runner):
    """test quiz generation using default parameters"""
    mock_output = json.dumps({
        "summary": "default test",
        "questions": ["q1", "q2", "q3"],
        "answers": ["a1", "a2", "a3"],
        "challenge": "challenge"
    })
    mock_model_runner.generate.return_value = mock_output
    
    request_data = {
        "text": "minimal text for testing defaults"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 200


def test_generate_quiz_with_code_fences(client, mock_model_runner):
    """test that code fences are properly stripped from model output"""
    mock_output = """```json
{
    "summary": "test with code fences",
    "questions": ["q1"],
    "answers": ["a1"],
    "challenge": "challenge"
}
```"""
    mock_model_runner.generate.return_value = mock_output
    
    request_data = {
        "text": "testing code fence removal",
        "num_questions": 1
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 200
    assert response.json()["summary"] == "test with code fences"

