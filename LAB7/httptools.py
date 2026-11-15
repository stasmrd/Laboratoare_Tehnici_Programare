#LAB7 | TEHNICI DE PROGRAMARE | SI-261 | MARDARI STANISLAV |

import requests


BASE = "https://httpbin.org"
PATHS = ["/get", "/redirect/2", "/delay/1", "/status/404", "/delay/5"]

#TODO:  Partea 1: parametri în URL
def search(params):
    """GET pe /get cu parametri în URL; returnează parametrii primiți de
server."""
    r = requests.get(BASE + "/get", params=params)
    return r.json()["args"]


print(search(BASE))

def search_url(params):
    """Returnează adresa completă construită de requests, cu tot cu
   parametri."""
    cerere = requests.Request("GET", BASE + "/get", params=params)
    adresa = cerere.prepare()
    return adresa.url

print()
print(search_url({"q": "test"}))

#TODO:  Partea 2: anteturi
def fetch_with_agent(agent):
    """GET pe /headers cu User-Agent=agent; returnează User-Agent-ul văzut de
server."""
    r = requests.get(BASE + "/headers", headers={"User-Agent": agent})
    return r.json()["headers"]["User-Agent"]


def default_agent():
    """Returnează User-Agent-ul trimis de requests când nu setezi nimic."""
    r = requests.get(BASE + "/headers")
    return r.json()["headers"]["User-Agent"]

print()
print(fetch_with_agent("Test"))
print(default_agent())

#TODO: Partea 3: trimiterea datelor

def post_json(data):
    """POST cu datele ca JSON pe /post; returnează JSON-ul primit de
server."""
    r = requests.post(BASE + "/post", json=data)
    return r.json()["json"]


def post_form(data):
    """POST cu datele ca formular pe /post; returnează formularul primit de
server."""
    r = requests.post(BASE + "/post", data=data)
    return r.json()["form"]

data = {"nume": "Ana", "varsta": 20}
print()
print(post_json(data))
print(post_form(data))

#TODO: Partea 4: coduri de stare


def describe_status(code):
    """GET pe /status/<code>; returnează 'succes', 'eroare client' sau
'eroare server'."""
    pass


def is_ok(code):
    """GET pe /status/<code>; returnează True dacă cererea a reușit, altfel
False."""
    pass

#TODO:  Partea 5: redirecționări

def count_redirects(n):
    """GET pe /redirect/<n>; returnează câte redirecționări au fost
    urmate."""
    pass


def final_url(n):
    """GET pe /redirect/<n>; returnează adresa la care ai ajuns."""
    pass


def first_hop(n):
    """GET pe /redirect/<n> FĂRĂ a urma redirecționarea; returnează antetul
Location."""
    pass


#TODO:  Partea 6: sesiuni și cookie-uri
def cookie_demo(name, value):
    """Setează un cookie, apoi citește cookie-urile înapoi folosind O SINGURĂ
sesiune."""
    pass


def no_session_demo(name, value):
    """Fă același lucru cu apeluri simple requests.get; returnează cookie
urile văzute de server."""
    pass


#TODO:  Partea 7: raportul final
def report(path):
    """Returnează un dicționar care descrie pagina de la BASE + path."""
    pass


def main():
    pass


#TODO:  Bonus: autentificare

def check_login(user, password):
    """Returnează True dacă serverul acceptă datele de autentificare, altfel
False."""
    pass

if __name__ == "__main__":
    main()