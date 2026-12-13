project = {
        "name": "Solar",
        "description":"A power generator from sunlight",
        "author":"Joseph",
        "price": 500000,
        "unit":10
}

project["year"]=2026
project["company"]="Kola"

print(project)

project.pop("unit")

print(project)

print("author" in project)
