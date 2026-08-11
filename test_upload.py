import urllib.request
import urllib.parse
from PIL import Image

image_path = 'dummy.jpg'
with open(image_path, 'rb') as f:
    img_data = f.read()

boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
body = (
    f'--{boundary}\r\n'
    f'Content-Disposition: form-data; name="image"; filename="dummy.jpg"\r\n'
    f'Content-Type: image/jpeg\r\n\r\n'
).encode('utf-8') + img_data + f'\r\n--{boundary}--\r\n'.encode('utf-8')

req = urllib.request.Request('http://127.0.0.1:5000/')
req.add_header('Content-Type', f'multipart/form-data; boundary={boundary}')

try:
    response = urllib.request.urlopen(req, data=body)
    html = response.read().decode('utf-8')
    if "Error analyzing image" in html:
        start = html.find("Error analyzing image:")
        end = html.find("</div>", start)
        print("Found Error:", html[start:end])
    else:
        print("Success. No error found.")
        # Print a snippet of the HTML to avoid unicode encoding errors on Windows console
        print(html[:500] + "\n... [HTML truncated] ...\n" + html[-500:])
except Exception as e:
    print("Request failed:", e)

