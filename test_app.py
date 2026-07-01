from unittest.mock import patch

from app import app


def test_result_page_allows_another_analysis():
    client = app.test_client()

    with patch("app.analyze_product") as mock_analyze:
        mock_analyze.return_value = {
            "reputation": 82,
            "positive": 10,
            "negative": 2,
            "summary": "Great product",
            "aspects": {},
            "results": [],
        }

        response = client.post(
            "/analyze",
            data={"product": "Example Product"},
            follow_redirects=True,
        )

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Analyze another product" in html
    assert 'name="product"' in html
