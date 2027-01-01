def test_schema_validator_fixture(schema_validator):
    assert schema_validator is not None

    assert hasattr(
        schema_validator,
        "validate_response",
    )