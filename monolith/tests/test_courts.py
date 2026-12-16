def test_list_courts_returns_all_seeded_courts(client):
    response = client.get("/courts")

    assert response.status_code == 200
    courts = response.get_json()
    assert len(courts) == 3
    assert courts[0] == {"id": 1, "name": "Riverside Crown Court", "region": "North West"}
