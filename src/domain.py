import requests

baseurl = "https://api.mail.tm"





def get_domains():
    response = requests.get(f"{baseurl}/domains")
    response.raise_for_status()

    domains = response.json()["hydra:member"]

    return domains[0]["domain"]