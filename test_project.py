from project import classify_lead_signal, normalize_domain, score_outreach_priority


def test_normalize_domain():
    assert normalize_domain("https://www.ExampleStore.com/products") == "examplestore.com"
    assert normalize_domain("shop.brand.co.uk:8080/cart") == "shop.brand.co.uk"
    assert normalize_domain("") == ""


def test_classify_lead_signal():
    assert classify_lead_signal("fashion", "hello@brand.com", "US") == "high_fit"
    assert classify_lead_signal("books", "info@store.com", "TR") == "medium_fit"
    assert classify_lead_signal("", "", "") == "low_fit"


def test_score_outreach_priority():
    assert score_outreach_priority("brand.com", "high_fit") == (100, "high")
    assert score_outreach_priority("brand.io", "medium_fit") == (60, "medium")
    assert score_outreach_priority("invalid", "high_fit") == (0, "low")
