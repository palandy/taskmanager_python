import requests

def test_get_list():
    response = requests.get("http://127.0.0.1:8000/")  
    assert response.status_code == 200

def test_create_update_delete():
    test_title = "719adc80-80a7-4e77-9a3e-4d4dcbddd10d"#str(uuid.uuid4())
    data = {"title": test_title, "description": test_title}  
    response = requests.post("http://127.0.0.1:8000/add", data=data)  
    assert response.status_code == 200
    data = {"task_title": test_title}  
    response = requests.get("http://127.0.0.1:8000/"+test_title, data=data)  
    test_uuid = response.text.replace('"', '') 
    data = {"task_uuid": test_uuid, "title1": "test_title1", "description1": "test_description1", "status1": "в работе"}  
    response = requests.post("http://127.0.0.1:8000/update/"+test_uuid, data=data)  
    assert response.status_code == 200
    data = {"task_uuid": test_uuid}  
    response = requests.get("http://127.0.0.1:8000/delete/"+test_uuid, data=data)  
    assert response.status_code == 200
        
