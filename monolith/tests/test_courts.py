def test_list_courts_returns_all_seeded_courts(client):
    response = client.get("/courts")

    assert response.status_code == 200
    courts = response.get_json()
    assert len(courts) == 3
    assert courts[0] == {"id": 1, "name": "Riverside Crown Court", "region": "North West"}


def test_get_court_by_id_returns_that_court(client):
    response = client.get("/courts/2")

    assert response.status_code == 200
    assert response.get_json()["name"] == "Hillcrest Magistrates' Court"


def test_get_unknown_court_returns_404_with_error(client):
    response = client.get("/courts/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Court not found"}
