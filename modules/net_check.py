import urllib.request

def has_internet():
    try:
        urllib.request.urlopen("https://google.com",timeout=2)
        return True
    except:
        return False
