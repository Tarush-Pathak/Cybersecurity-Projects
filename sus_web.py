import re
from urllib.parse import urlparse
url = input("Enter a url: ")
parsed_url = urlparse(url)
scheme = parsed_url.scheme
if scheme not in ['http', 'https']:
    print("Invalid URL scheme. Please enter a URL with http or https scheme.")
    exit()
print("Checking for IP based URL ...")
def ip_url_checking(url):
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    host_part = netloc.split(':')[0]
    ipv4_pattern = re.compile(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$')
    if ipv4_pattern.match(host_part):
        ip_url_check = True
    else:
        ip_url_check = False
    return ip_url_check
print("Checking the entered URL for shortening domains ...")
def shortened_url_checking(url):
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    host_part = netloc.split(':')[0]
    shortening_domains = ['bit.ly', 'tinyurl.com', 'goo.gl', 'buff.ly', 'rebrand.ly', 't.co']
    shortened_url_check = False
    for short_dom in shortening_domains:
        if short_dom in host_part:
            shortened_url_check = True
            break
    return shortened_url_check
print("Checking the entered URL of suspecious keywords ...")
def suspicious_keyword_checking(url):
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    host_part = netloc.split(':')[0]
    suspecious_keywords = ['login', 'verify', 'account', 'free', 'update', 'security', 'prize', 'giveaway', 'confirm', 'paypal', 'amazon']
    suspecious_keyword_check = False
    for sus_keys in suspecious_keywords:
        if sus_keys in host_part:
            suspecious_keyword_check = True
            break
    return suspecious_keyword_check
results = [ip_url_checking(url), shortened_url_checking(url), suspicious_keyword_checking(url)]
risk = 0
for result in results:
    if result == True:
        risk += 1
    else:
        pass
if risk >= 1:
    print("Entered URL is suspicious")
    if results[0] == True:
        print("The URL is an IP based URL")
    if results[1] == True:
        print("The URL has a URL shortening domain")
    if results[2] == True:
        print("The URL has suspicious keywords in its domain")
    risk_level = (risk / 3) * 100
    print(f"Risk level of the entered URL is: {risk_level}%")
else:
    print("Entered URL is safe")