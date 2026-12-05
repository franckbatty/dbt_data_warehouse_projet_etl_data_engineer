# ============================================================
# SWEETVIZ : PROFILAGE STATISTIQUE AUTOMATISÉ
# Projet : Data Warehouse PostgreSQL
# Rôle :
#   - Connexion à PostgreSQL.
#   - Chargement des tables avec Pandas.
#   - Analyse statistique avec Sweetviz.
#   - Génération des rapports HTML.
#   - Libération des ressources de connexion.
# ============================================================
import pandas as pd
import sweetviz as sv

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# ═══════════════════════════════════════════════════════════════
# 1. CONFIGURATION DE LA CONNEXION POSTGRESQL
# ═══════════════════════════════════════════════════════════════

DB_USER = "postgres"
DB_PASSWORD = "etl_password"
DB_HOST = "localhost"
DB_PORT = 5433
DB_NAME = "etl_dw"

DB_SCHEMA = "analytics_my_dbt_project"

# ═══════════════════════════════════════════════════════════════
# 2. CRÉATION DU MOTEUR SQLALCHEMY
# ═══════════════════════════════════════════════════════════════

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(DATABASE_URL)

# ═══════════════════════════════════════════════════════════════
# 3. TABLES À PROFILER
# ═══════════════════════════════════════════════════════════════

tables = [
    "fact_orders",
    "dim_customers",
    "dim_date"
]

# ═══════════════════════════════════════════════════════════════
# 4. CHARGEMENT DES TABLES DEPUIS POSTGRESQL
# ═══════════════════════════════════════════════════════════════

dataframes = {}

try:

    with engine.connect() as connection:

        # Vérification de la connexion
        connection.execute(text("SELECT 1"))

        print("Connexion PostgreSQL établie avec succès.")

        for table in tables:

            print(f"\nChargement de la table : {table}")

            query = text(
                f'SELECT * FROM "{DB_SCHEMA}"."{table}"'
            )

            df = pd.read_sql(query, connection)

            dataframes[table] = df

            print("Nombre de lignes :", len(df))
            print("Nombre de colonnes :", len(df.columns))

    # ═══════════════════════════════════════════════════════════
    # 5. VÉRIFICATION DU CHARGEMENT DES TABLES
    # ═══════════════════════════════════════════════════════════

    print("\n" + "=" * 60)
    print("VÉRIFICATION DU CHARGEMENT DES TABLES")
    print("=" * 60)

    total_rows = 0
    total_columns = 0

    for table, df in dataframes.items():

        rows, columns = df.shape

        total_rows += rows
        total_columns += columns

        print(
            f"{table} : "
            f"{rows} lignes et {columns} colonnes"
        )

    print("-" * 60)
    print("Nombre total de lignes :", total_rows)
    print("Nombre total de colonnes :", total_columns)

    print("\nChargement des trois tables terminé avec succès.")

    # ═══════════════════════════════════════════════════════════
    # 6. GÉNÉRATION DES RAPPORTS SWEETVIZ
    # ═══════════════════════════════════════════════════════════

    print("\n" + "=" * 60)
    print("GÉNÉRATION DES RAPPORTS SWEETVIZ")
    print("=" * 60)

    for table, df in dataframes.items():

        print(f"\nProfilage de la table : {table}")

        profile = sv.analyze(df, target_feat=None)

        report_path = f"{table}_sweetviz.html"

        profile.show_html(
            filepath=report_path,
            open_browser=False
        )

        print("Rapport HTML généré :", report_path)

    # ═══════════════════════════════════════════════════════════
    # 7. BILAN FINAL
    # ═══════════════════════════════════════════════════════════

    print("\n" + "=" * 60)
    print("FIN DU WORKFLOW SWEETVIZ")
    print("=" * 60)

    print("Nombre de tables profilées :", len(dataframes))
    print("Nombre total de lignes analysées :", total_rows)
    print("Rapports HTML générés avec succès.")

except Exception as error:

    print("\n" + "=" * 60)
    print("ERREUR DURANT LE WORKFLOW SWEETVIZ")
    print("=" * 60)

    print(type(error).__name__, ":", error)

finally:

    # Fermeture du moteur SQLAlchemy
    engine.dispose()

    print("\nConnexion PostgreSQL libérée.")
