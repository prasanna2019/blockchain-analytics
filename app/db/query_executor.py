from google.cloud import bigquery

MAX_BYTES_SCANNED = 5 * 1024 * 1024 * 1024  # 5GB safety

def run_query(client: bigquery.Client, sql: str):
    job_config = bigquery.QueryJobConfig(
        maximum_bytes_billed=MAX_BYTES_SCANNED
    )
    job = client.query(sql, job_config=job_config)
    return job.result().to_dataframe()
