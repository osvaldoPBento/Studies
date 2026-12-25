import requests

r = requests.get('https://www.google.com/search?q=lotomania+2091')
print(r) # Retorna o codigo 200 or 404
print(r.status_code) # Retorna o codigo 200 or 404
print(dir(r)) # request_dir.txt
print(help(r)) # request_help.txt
print(r.text) # request_text.txt
print(r.headers) # request_headers.txt

print(r.headers) # request_headers.txt