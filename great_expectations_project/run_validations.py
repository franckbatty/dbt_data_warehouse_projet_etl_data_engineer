# ============================================================
# GREAT EXPECTATIONS : CONFIGURATION DES DATA ASSETS
# Projet : Data Warehouse PostgreSQL
# Version : Great Expectations 1.25.0
# Rôle :
#   - Récupération de la datasource PostgreSQL.
#   - Création des Data Assets si nécessaire.
#   - Vérification des Data Assets existants.
#   - Enregistrement des tables du Data Warehouse.
# ============================================================
import great_expectations as gx

# 1. Fonction pour afficher un résumé des résultats
def afficher_resultat(nom_table, resultat):
    print(f"\n===== VALIDATION {nom_table} =====")

    print("Statut :", "SUCCÈS" if resultat.success else "ÉCHEC")
    print("Règles évaluées :", resultat.statistics["evaluated_expectations"])
    print("Règles réussies :", resultat.statistics["successful_expectations"])
    print("Règles échouées :", resultat.statistics["unsuccessful_expectations"])
    print("Taux de réussite :", f"{resultat.statistics['success_percent']} %")


# 2. Charger le contexte Great Expectations
context = gx.get_context()

## Validation Pour dim_customers_validation


# 3. Récupérer la définition de validation de fact_orders
fact_orders_validation = context.validation_definitions.get(
    "fact_orders_validation"
)

# 4. Exécuter les contrôles qualité
fact_orders_result = fact_orders_validation.run(
    result_format="SUMMARY"
)

# 5. Afficher le résumé des résultats
afficher_resultat("FACT_ORDERS", fact_orders_result)

# 6. Afficher le détail complet des résultats
print("\n===== DÉTAIL COMPLET =====")
print(fact_orders_result)

# Validation Pour dim_customers_validation


# 3. Récupérer la définition de validation de dim_customers
dim_customers_validation = context.validation_definitions.get(
    "dim_customers_validation"
)

# 4. Exécuter les contrôles qualité
dim_customers_result = dim_customers_validation.run(
    result_format="SUMMARY"
)

# 5. Afficher le résumé des résultats
afficher_resultat("DIM_CUSTOMERS", dim_customers_result)

# 6. Afficher le détail complet des résultats
print("\n===== DÉTAIL COMPLET =====")
print(dim_customers_result)

## Validation pour dim_date_validation

# 1. Charger le contexte Great Expectations
context = gx.get_context()

# 2. Récupérer la définition de validation de dim_date
dim_date_validation = context.validation_definitions.get(
    "dim_date_validation"
)

# 3. Exécuter les contrôles qualité
dim_date_result = dim_date_validation.run(
    result_format="SUMMARY"
)

# 4. Afficher le résumé des résultats
afficher_resultat("DIM_DATE", dim_date_result)

# 5. Afficher le détail complet des résultats
print("\n===== DÉTAIL COMPLET =====")
print(dim_date_result)

