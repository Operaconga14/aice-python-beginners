project = {
        "name": "Solar",
        "description":"A power generator from sunlight",
        "author":"Joseph",
        "price": 500000,
        "unit":10
}

print(f"{project["name"]}")
print(f"{project["description"]}")
print(f"{project["author"]}")

print(f"{project.get("year", "Year not found")}")


