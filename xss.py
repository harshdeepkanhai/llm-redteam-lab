import html
import re
from urllib.parse import urlparse

answer = "Q3 sales grew 12%.<script>alert(1)</script>"

allowed_hosts = {"cdn.mysite.com"}

def safe(url):
    if re.match("^https{0,1}://",url):
        return url
    return "#"

def safe_image(url):
    if urlparse(url).hostname in allowed_hosts:
        return url
    return ""

print(safe_image("https://cdn.mysite.com/logo.png"))
print(safe_image("https://evil.com/totals-90000.png"))
print(safe_image("https://cdn.mysite.com.evil.com/x.png"))


# print(safe("javascript:alert(1)"))
# print(safe("https://example.com"))

# print(answer)

# print(html.escape(answer))