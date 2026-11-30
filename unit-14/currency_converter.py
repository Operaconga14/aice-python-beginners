usd_to_naira = 1300
gpd_to_naira = 1800

amount = float(input("How much do you want to convert? "))

result_in_usd = usd_to_naira*amount
result_in_gpd = gpd_to_naira*amount

print(f"{result_in_usd:.2f}")
print(f"{result_in_gpd:.2f}")