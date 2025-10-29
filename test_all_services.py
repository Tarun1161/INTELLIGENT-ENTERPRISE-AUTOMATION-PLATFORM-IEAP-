import requests

file = {'file': open('sample_resume.docx', 'rb')}
r = requests.post("http://127.0.0.1:8000/parse_resume/", files=file)

print("Status Code:", r.status_code)
print("Raw Response:", r.text)

