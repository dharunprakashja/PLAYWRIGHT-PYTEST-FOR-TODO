task_id = None


def test_api_task_post(playwright):
    global task_id

    request = playwright.request.new_context()
    response = request.post(
        "http://localhost:5000/api/tasks",
        data={
            "task": "dharun",
            "priority": "high",
            "category": "EDUCATION"
        }
    )

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["message"] == "Task added"

    task_id = json_data["id"]
    print(f"Stored Task ID: {task_id}")

    request.dispose()
    print("Task Added")


def test_api_get_task_id(playwright):
    request = playwright.request.new_context()

    response = request.get(f"http://localhost:5000/api/tasks/{task_id}")

    assert response.status == 200
    json_data = response.json()
    print (json_data)
    assert json_data["task"] == "dharun"
    assert json_data["priority"] == "high"
    assert json_data["category"] == "EDUCATION"
    assert json_data["status"] == False
    assert json_data["id"] == task_id

    request.dispose()
    print("Get task by id passed")

def test_api_get_task(playwright):
    request = playwright.request.new_context()

    response = request.get("http://localhost:5000/api/tasks")

    assert response.status == 200
    json_data = response.json()
    print (json_data)
    request.dispose()
    print("Get all Task Passed")


def test_api_task_put(playwright):
    global task_id

    request = playwright.request.new_context()
    response = request.put(
        f"http://localhost:5000/api/tasks/{task_id}",
        data={
            "task": "dhawewfwrun",
            "priority": "high",
            "category": "EDUCATION"
        }
    )

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["id"] == task_id
    assert json_data["message"] == "Task updated"

    request.dispose()
    print("Task updated")


def test_api_task_status_update(playwright):
    global task_id

    request = playwright.request.new_context()

    get_response = request.get(
        f"http://localhost:5000/api/tasks/{task_id}"
    )
    assert get_response.status == 200
    current_status = get_response.json()["status"]

    response = request.put(
        f"http://localhost:5000/api/tasks/status/{task_id}"
    )

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["id"] == task_id

    assert json_data["status"] != current_status

    request.dispose()
    print("Status Updated Successfully")


def test_api_task_delete(playwright):
    global task_id

    request = playwright.request.new_context()
    response = request.delete(
        f"http://localhost:5000/api/tasks/{task_id}"
    )

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["status"] == "deleted"

    request.dispose()
    print("Task Deleted")

