def test_text_too_short(client):
    """test that short text is rejected"""
    request_data = {
        "text": "short"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 422


def test_invalid_difficulty(client):
    """test that invalid difficulty level is rejected"""
    request_data = {
        "text": "this is valid length text for testing",
        "difficulty": "super_hard"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 422


def test_num_questions_too_low(client):
    """test that num_questions below 1 is rejected"""
    request_data = {
        "text": "this is valid length text for testing",
        "num_questions": 0
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 422


def test_num_questions_too_high(client):
    """test that num_questions above 10 is rejected"""
    request_data = {
        "text": "this is valid length text for testing",
        "num_questions": 11
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 422


def test_missing_text_field(client):
    """test that missing text field is rejected"""
    request_data = {
        "difficulty": "easy"
    }
    
    response = client.post("/generate_quiz", json=request_data)
    assert response.status_code == 422

