def test_response_validator_fixture(response_validator):
    assert response_validator is not None

    assert hasattr(
        response_validator,
        "validate_status_code",
    )

    assert hasattr(
        response_validator,
        "validate_json_key",
    )

    assert hasattr(
        response_validator,
        "validate_json_value",
    )