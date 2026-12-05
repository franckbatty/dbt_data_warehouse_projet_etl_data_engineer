# ============================================================
# CONNEXION À POSTGRESQL
# Projet : Data Warehouse
# Rôle : Configuration et vérification de la connexion
#        à la base de données PostgreSQL.
# ============================================================

import great_expectations as gx

# 1. Charger le contexte GX
context = gx.get_context()

# 2. Récupérer le Data Source PostgreSQL existant
data_source = context.data_sources.get("postgres_etl_dw")

# 3. Définir les tables dbt à contrôler
tables = {
    "dim_customers_asset": "dim_customers",
    "dim_date_asset": "dim_date",
    "fact_orders_asset": "fact_orders"
}

# 4. Créer les Data Assets (Représente un ensemble de données dans une source. Par exemple, une table )
existing_assets = data_source.get_asset_names()

for asset_name, table_name in tables.items():

    if asset_name in existing_assets:
        asset = data_source.get_asset(asset_name)
        print(f"Data Asset déjà existant : {asset_name}")

    else:
        asset = data_source.add_table_asset(
            name=asset_name,
            table_name=table_name,
            schema_name="analytics_my_dbt_project"
        )
        print(f"Data Asset créé : {asset_name}")

print("\nData Assets enregistrés :")
for asset_name in data_source.get_asset_names():
    print("-", asset_name)
