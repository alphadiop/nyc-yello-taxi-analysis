from google.cloud import bigquery
client = bigquery.Client(project="voltaic-future-476508-g1")

query = """ select * from `voltaic-future-476508-g1.raw_yellotrips.trips` limit 10 """

df_resulats = client.query(query).to_dataframe()
