
import great_expectations as gx

# Charger le contexte Great Expectations
context = gx.get_context()

# Nom du Data Source
datasource_name = "postgres_etl_dw"

# Récupérer la chaîne de connexion depuis config_variables.yml
connection_string = "${POSTGRES_CONNECTION_STRING}"

# Créer le Data Source PostgreSQL
data_source = context.data_sources.add_postgres(
    name=datasource_name,
    connection_string=connection_string
)

print("Data Source PostgreSQL créé avec succès !")
print(context.data_sources.get(datasource_name))
