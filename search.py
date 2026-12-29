import urllib.request, json
data = {"location":"Perimeter","department":"Bakery","category":"Bakery Bread","subcategory":"Bagels"}
req = urllib.request.Request('http://127.0.0.1:5000/api/v1/sku/search', data=json.dumps(data).encode(), headers={'Content-Type':'application/json'})
print(urllib.request.urlopen(req).read().decode())