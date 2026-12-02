
import great_expectations as gx

# 1. Charger le contexte Great Expectations
context = gx.get_context()

# 2. Définir les suites à créer
suite_names = [
    "fact_orders_suite",
    "dim_customers_suite",
    "dim_date_suite"
]

print("Contexte Great Expectations chargé.")

for suite_name in suite_names:
    print(f"Suite à préparer : {suite_name}")
