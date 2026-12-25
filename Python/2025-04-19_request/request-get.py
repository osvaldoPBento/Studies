import requests

payload ={'page': 2, 'count' :25}
r = requests.get('https://httpbin.org/get', params=payload)
print(r.text) # request2_text.txt (json)
print(r.url) # returns 'https://httpbin.org/post?page=2&count=25'

###
r = requests.get('https://httpbin.org/basic-auth/corey/testing', auth=('corey', 'testing'))
print(r.text) # Return {"authenticated": true, "user": "corey"}