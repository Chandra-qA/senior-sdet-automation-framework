def test_test_data_factory_fixture(test_data_factory):
    user = test_data_factory.create_user()

    assert user["first_name"] == "Test"
    assert user["email"].endswith("@example.com")
    assert len(user["phone"]) == 10