
# ═══════════════════════════════════════════════════════════════
# EXECUTION DES EXPECTATION SUR L'ENSEMBLE DES DONNEES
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
# 2. RÉCUPÉRER LES VALIDATION DEFINITIONS
# ═══════════════════════════════════════════════════════════════

fact_orders_validation = context.validation_definitions.get(
    "fact_orders_validation"
)

dim_customers_validation = context.validation_definitions.get(
    "dim_customers_validation"
)

dim_date_validation = context.validation_definitions.get(
    "dim_date_validation"
)


# ═══════════════════════════════════════════════════════════════
# 3. CRÉER ET ENREGISTRER LE CHECKPOINT
# ═══════════════════════════════════════════════════════════════

checkpoint = gx.Checkpoint(
    name="data_warehouse_checkpoint",
    validation_definitions=[
        fact_orders_validation,
        dim_customers_validation,
        dim_date_validation
    ]
)

context.checkpoints.add_or_update(checkpoint)

print("\n===== CHECKPOINT =====")
print("Checkpoint enregistré avec succès :", checkpoint.name)
print("Nombre de validations :", len(checkpoint.validation_definitions))


# ═══════════════════════════════════════════════════════════════
# 4. EXÉCUTER UNE SEULE FOIS LES VALIDATIONS
# ═══════════════════════════════════════════════════════════════

checkpoint_result = checkpoint.run()


# ═══════════════════════════════════════════════════════════════
# 5. AFFICHER LES RÉSULTATS PAR TABLE
# ═══════════════════════════════════════════════════════════════

print("\n===== RÉSULTATS DES VALIDATIONS =====")

resultats = checkpoint_result.run_results.values()

for resultat in resultats:

    nom_suite = resultat.suite_name
    statistiques = resultat.statistics

    print("\nSuite :", nom_suite)
    print("Statut :", "SUCCÈS" if resultat.success else "ÉCHEC")
    print("Règles évaluées :", statistiques["evaluated_expectations"])
    print("Règles réussies :", statistiques["successful_expectations"])
    print("Règles échouées :", statistiques["unsuccessful_expectations"])
    print("Taux de réussite :", f"{statistiques['success_percent']:.1f} %")


# ═══════════════════════════════════════════════════════════════
# 6. AFFICHER LE BILAN GLOBAL DU DATA WAREHOUSE
# ═══════════════════════════════════════════════════════════════

resultats = checkpoint_result.run_results.values()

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
# 7. AFFICHER LE STATUT GLOBAL DU CHECKPOINT
# ═══════════════════════════════════════════════════════════════

print("\n===== EXÉCUTION DU CHECKPOINT =====")

print(
    "Statut global :",
    "SUCCÈS" if checkpoint_result.success else "ÉCHEC"
)


# ═══════════════════════════════════════════════════════════════
# 8. GÉNÉRER ET OUVRIR LES DATA DOCS
# ═══════════════════════════════════════════════════════════════

context.build_data_docs()

print("\n===== DATA DOCS =====")
print("Rapports HTML générés avec succès.")

docs_urls = context.get_docs_sites_urls()

for site in docs_urls:
    print("Site :", site)

context.open_data_docs()


# ═══════════════════════════════════════════════════════════════
# FIN DU WORKFLOW
# ═══════════════════════════════════════════════════════════════

print("\n===== FIN DU WORKFLOW GREAT EXPECTATIONS =====")
