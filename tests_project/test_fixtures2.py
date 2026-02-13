#Example Test Using the Fixture

def test_user_query(connect_db):
    result = connect_db.query("SELECT * FROM users")
    assert result is not None