from urllib.parse import parse_qs, urlparse

url = "https://example.com:8080/search?q=python&page=2#results"
parts = urlparse(url)
print(parts.scheme, parts.hostname, parts.port)
print(parts.path, parse_qs(parts.query), parts.fragment)
