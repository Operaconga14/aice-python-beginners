countries = {
    "USA": {"capital": "Washington, D.C.", "population": 331000000},
    "Canada": {"capital": "Ottawa", "population": 38000000},
    "Mexico": {"capital": "Mexico City", "population": 128000000}
}
total_running = 0

for country, info in countries.items():
    capital = info["capital"]
    population = info["population"]
    print(f"{country}: Capital - {capital}, Population - {population}")
    total_running += population
print(f"Total running population: {total_running}")
