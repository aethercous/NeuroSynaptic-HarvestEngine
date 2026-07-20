from src.scraper import extract_text

HTML = """
<html><head><title>Demo</title></head>
<body><p>This is a sufficiently long paragraph used for extraction testing purposes only.</p></body>
</html>
"""


def test_extract_title_and_text():
    data = extract_text(HTML)
    assert data["title"] == "Demo"
    assert "sufficiently long" in data["text"]
