
import great_expectations as gx

# 1. Charger le contexte Great Expectations
context = gx.get_context()


# ============================================================
# SUITE 1 : FACT_ORDERS
# ============================================================

# 2. Créer la suite de règles de qualité de fact_orders
fact_orders_suite = gx.ExpectationSuite(
    name="fact_orders_suite",
    expectations=[]
)

# 3. Vérifier que order_key ne contient aucune valeur nulle
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="order_key"
    )
)

# 4. Vérifier que chaque order_key est unique
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="order_key"
    )
)

# 5. Vérifier que customer_key ne contient aucune valeur nulle
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="customer_key"
    )
)

# 6. Vérifier que date_key ne contient aucune valeur nulle
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="date_key"
    )
)

# 7. Vérifier que identifiant_commande ne contient aucune valeur nulle
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="identifiant_commande"
    )
)

# 8. Vérifier que chaque identifiant_commande est unique
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="identifiant_commande"
    )
)

# 9. Vérifier que la quantité commandée est strictement positive
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="quantite",
        min_value=0,
        strict_min=True
    )
)

# 10. Vérifier que le prix unitaire est positif ou nul
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="prix_unitaire",
        min_value=0
    )
)

# 11. Vérifier que montant_commande ne contient aucune valeur nulle
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="montant_commande"
    )
)

# 12. Vérifier que le montant de la commande est positif ou nul
fact_orders_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="montant_commande",
        min_value=0
    )
)

# 13. Enregistrer ou mettre à jour la suite fact_orders
context.suites.add_or_update(fact_orders_suite)

# 14. Afficher le résultat de l'enregistrement
print("Suite fact_orders_suite enregistrée avec succès.")
print(f"Nombre de règles : {len(fact_orders_suite.expectations)}")


# ============================================================
# SUITE 2 : DIM_CUSTOMERS
# ============================================================

# 15. Créer la suite de règles de qualité de dim_customers
dim_customers_suite = gx.ExpectationSuite(
    name="dim_customers_suite",
    expectations=[]
)

# 16. Vérifier que customer_key ne contient aucune valeur nulle
dim_customers_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="customer_key"
    )
)

# 17. Vérifier que chaque customer_key est unique
dim_customers_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="customer_key"
    )
)

# 18. Vérifier que identifiant_client ne contient aucune valeur nulle
dim_customers_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="identifiant_client"
    )
)

# 19. Vérifier que chaque identifiant_client est unique
dim_customers_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="identifiant_client"
    )
)

# 20. Enregistrer ou mettre à jour la suite dim_customers
context.suites.add_or_update(dim_customers_suite)

# 21. Afficher le résultat de l'enregistrement
print("Suite dim_customers_suite enregistrée avec succès.")
print(f"Nombre de règles : {len(dim_customers_suite.expectations)}")


# ============================================================
# SUITE 3 : DIM_DATE
# ============================================================

# 22. Créer la suite de règles de qualité de dim_date
dim_date_suite = gx.ExpectationSuite(
    name="dim_date_suite",
    expectations=[]
)

# 23. Vérifier que date_key ne contient aucune valeur nulle
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="date_key"
    )
)

# 24. Vérifier que chaque date_key est unique
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="date_key"
    )
)

# 25. Vérifier que date_day ne contient aucune valeur nulle
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="date_day"
    )
)

# 26. Vérifier que chaque date_day est unique
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="date_day"
    )
)

# 27. Vérifier que day_of_week est compris entre 1 et 7
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="day_of_week",
        min_value=1,
        max_value=7
    )
)

# 28. Vérifier que month_of_year est compris entre 1 et 12
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="month_of_year",
        min_value=1,
        max_value=12
    )
)

# 29. Vérifier que quarter_of_year est compris entre 1 et 4
dim_date_suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="quarter_of_year",
        min_value=1,
        max_value=4
    )
)

# 30. Enregistrer ou mettre à jour la suite dim_date
context.suites.add_or_update(dim_date_suite)

# 31. Afficher le résultat de l'enregistrement
print("Suite dim_date_suite enregistrée avec succès.")
print(f"Nombre de règles : {len(dim_date_suite.expectations)}")
