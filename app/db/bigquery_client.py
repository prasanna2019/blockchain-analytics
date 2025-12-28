from google.cloud import bigquery

def get_bq_client() -> bigquery.Client:
    return bigquery.Client()
