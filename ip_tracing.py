import requests

def trace_ip(ip_address):
    url = f"http://ip-api.com/json/{ip_address}"
    response = requests.get(url)
    data = response.json()
    if data["status"] == "success":
        return {
            "ip": data["query"],
            "country": data["country"],
            "region": data["regionName"],
            "city": data["city"],
            "latitude": data["lat"],
            "longitude": data["lon"],
            "isp": data["isp"]
        }
    else:
        return "IP lookup failed"

ip = input("Enter an IP address to trace: ")
location = trace_ip(ip)
print(location)