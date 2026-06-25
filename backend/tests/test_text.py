from app.services.text import slugify, is_clean

def test_slugify_umlauts():
    assert slugify("Brücke Labs") == "brueckelabs"

def test_troll_filter():
    assert is_clean("Zipfelschwester") is False
