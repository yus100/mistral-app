def test_invalid_json_output(client, mock_model_runner):
    """test handling of malformed json from model"""
    mock_model_runner.generate.return_value = "this is not valid json"
    
    request_data = {
        "text": "testing invalid json handling"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 500
    assert "failed to generate valid quiz" in response.json()["detail"]


def test_missing_summary_field(client, mock_model_runner):
    """test handling when summary field is missing"""
    mock_model_runner.generate.return_value = """{
        "questions": ["q1"],
        "answers": ["a1"],
        "challenge": "c1"
    }"""
    
    request_data = {
        "text": "testing missing field"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 500
    assert "missing required fields" in response.json()["detail"]


def test_mismatched_questions_answers_length(client, mock_model_runner):
    """test handling when questions and answers have different lengths"""
    mock_model_runner.generate.return_value = """{
        "summary": "test",
        "questions": ["q1", "q2"],
        "answers": ["a1"],
        "challenge": "c1"
    }"""
    
    request_data = {
        "text": "testing mismatched arrays"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 500
    assert "same length" in response.json()["detail"]


def test_wrong_type_for_questions(client, mock_model_runner):
    """test handling when questions is not an array"""
    mock_model_runner.generate.return_value = """{
        "summary": "test",
        "questions": "not an array",
        "answers": ["a1"],
        "challenge": "c1"
    }"""
    
    request_data = {
        "text": "testing wrong type"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 500
    assert "array" in response.json()["detail"]

