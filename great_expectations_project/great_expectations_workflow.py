
# ═══════════════════════════════════════════════════════════════
# GREAT EXPECTATIONS : WORKFLOW DE CONTRÔLE QUALITÉ DES DONNÉES
# Projet : Data Warehouse PostgreSQL
# Version : Great Expectations 1.25.0
# ═══════════════════════════════════════════════════════════════

import great_expectations as gx


# ═══════════════════════════════════════════════════════════════
# 1. CRÉER UN CONTEXTE GREAT EXPECTATIONS
# ═══════════════════════════════════════════════════════════════

context = gx.get_context()


# ═══════════════════════════════════════════════════════════════
# 2. CONNECTER LA DATASOURCE POSTGRESQL
# ═══════════════════════════════════════════════════════════════

# Récupérer la datasource PostgreSQL déjà configurée
data_source = context.data_sources.get("postgres_etl_dw")

# Récupérer les Data Assets
fact_orders_asset = data_source.get_asset("fact_orders_asset")
dim_customers_asset = data_source.get_asset("dim_customers_asset")
dim_date_asset = data_source.get_asset("dim_date_asset")

# Récupérer les Batch Definitions
fact_orders_batch = fact_orders_asset.get_batch_definition(
    "fact_orders_whole_table"
)

dim_customers_batch = dim_customers_asset.get_batch_definition(
    "dim_customers_whole_table"
)

dim_date_batch = dim_date_asset.get_batch_definition(
    "dim_date_whole_table"
)


# ═══════════════════════════════════════════════════════════════
# 3. RÉCUPÉRER LES EXPECTATION SUITES
# ═══════════════════════════════════════════════════════════════

fact_orders_suite = context.suites.get("fact_orders_suite")
dim_customers_suite = context.suites.get("dim_customers_suite")
dim_date_suite = context.suites.get("dim_date_suite")

# Nombre de règles de qualité configurées
# FACT_ORDERS   : 10 règles
# DIM_CUSTOMERS :  4 règles
# DIM_DATE      :  7 règles
# TOTAL         : 21 règles


# ═══════════════════════════════════════════════════════════════
# 4. EXÉCUTER LES VALIDATION DEFINITIONS
# ═══════════════════════════════════════════════════════════════

# Récupérer les Validation Definitions enregistrées
fact_orders_validation = context.validation_definitions.get(
    "fact_orders_validation"
)

dim_customers_validation = context.validation_definitions.get(
    "dim_customers_validation"
)

dim_date_validation = context.validation_definitions.get(
    "dim_date_validation"
)

# Exécuter les validations
fact_orders_result = fact_orders_validation.run(
    result_format="SUMMARY"
)

dim_customers_result = dim_customers_validation.run(
    result_format="SUMMARY"
)

dim_date_result = dim_date_validation.run(
    result_format="SUMMARY"
)

# Afficher le statut de chaque table
print("\n===== RÉSULTATS DES VALIDATIONS =====")

print("FACT_ORDERS :", "SUCCÈS" if fact_orders_result.success else "ÉCHEC")
print("DIM_CUSTOMERS :", "SUCCÈS" if dim_customers_result.success else "ÉCHEC")
print("DIM_DATE :", "SUCCÈS" if dim_date_result.success else "ÉCHEC")


# ═══════════════════════════════════════════════════════════════
# 5. AFFICHER LE BILAN GLOBAL DU CONTRÔLE QUALITÉ
# ═══════════════════════════════════════════════════════════════

resultats = [
    fact_orders_result,
    dim_customers_result,
    dim_date_result
]

total_evaluees = sum(
    resultat.statistics["evaluated_expectations"]
    for resultat in resultats
)

total_reussies = sum(
    resultat.statistics["successful_expectations"]
    for resultat in resultats
)

total_echecs = sum(
    resultat.statistics["unsuccessful_expectations"]
    for resultat in resultats
)

taux_global = (
    (total_reussies / total_evaluees) * 100
    if total_evaluees > 0 else 0
)

print("\n===== BILAN GLOBAL DU DATA WAREHOUSE =====")
print("Règles évaluées :", total_evaluees)
print("Règles réussies :", total_reussies)
print("Règles échouées :", total_echecs)
print("Taux de réussite :", f"{taux_global:.1f} %")


# ═══════════════════════════════════════════════════════════════
# 6. CRÉER ET ENREGISTRER UN CHECKPOINT
# ═══════════════════════════════════════════════════════════════

# Créer un Checkpoint regroupant les trois validations
checkpoint = gx.Checkpoint(
    name="data_warehouse_checkpoint",
    validation_definitions=[
        fact_orders_validation,
        dim_customers_validation,
        dim_date_validation
    ],
    result_format="SUMMARY"
)

# Enregistrer le Checkpoint dans le contexte GE
context.checkpoints.add_or_update(checkpoint)

print("\n===== CHECKPOINT =====")
print("Checkpoint enregistré avec succès :", checkpoint.name)
print("Nombre de validations :", len(checkpoint.validation_definitions))


# ═══════════════════════════════════════════════════════════════
# 7. EXÉCUTER LE CHECKPOINT
# ═══════════════════════════════════════════════════════════════

# Exécuter toutes les validations regroupées dans le Checkpoint
checkpoint_result = checkpoint.run()

# Afficher le résultat global
print("\n===== EXÉCUTION DU CHECKPOINT =====")

print(
    "Statut global :",
    "SUCCÈS" if checkpoint_result.success else "ÉCHEC"
)


# ═══════════════════════════════════════════════════════════════
# 8. GÉNÉRER ET OUVRIR LES DATA DOCS
# ═══════════════════════════════════════════════════════════════

# Générer les rapports HTML Data Docs
context.build_data_docs()

print("\n===== DATA DOCS =====")
print("Rapports HTML générés avec succès.")

# Récupérer les adresses des sites Data Docs
docs_urls = context.get_docs_sites_urls()

# Afficher les sites Data Docs disponibles
for site in docs_urls:
    print("Site :", site)

# Ouvrir les Data Docs dans le navigateur
context.open_data_docs()


# ═══════════════════════════════════════════════════════════════
# FIN DU WORKFLOW
# ═══════════════════════════════════════════════════════════════

print("\n===== FIN DU WORKFLOW GREAT EXPECTATIONS =====")
