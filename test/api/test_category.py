cat_id = None


def test_api_cat_post(playwright):
    global cat_id

    name = "hljhhho"
    request = playwright.request.new_context()

    response = request.post(
        "http://localhost:5000/api/categories",
        data={
            "name": name
        }
    )

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["status"] == "added"

    cat_id = json_data["id"]
    print(f"Stored Category ID: {cat_id}")

    request.dispose()
    print("Category Added")


def test_api_get_cat(playwright):
    request = playwright.request.new_context()

    response = request.get("http://localhost:5000/api/categories")

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    request.dispose()
    print("Get All Categories Passed")


def test_api_cat_delete(playwright):
    global cat_id

    request = playwright.request.new_context()

    response = request.delete(
        f"http://localhost:5000/api/categories/{cat_id}"
    )

    assert response.status == 200
    json_data = response.json()
    print(json_data)

    assert json_data["message"] == "Category deleted"

    request.dispose()
    print("Category Deleted")