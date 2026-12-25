import requests

payload ={'username': 'corey', 'password': 'testing'}
r = requests.post('https://httpbin.org/post', data=payload)

#print(r.text) # request-post_text.txt
#print(r.json()) # request-post_json.txt

r_dict = r.json()
print(r_dict['form']) # Return {'password': 'testing', 'username': 'corey'}