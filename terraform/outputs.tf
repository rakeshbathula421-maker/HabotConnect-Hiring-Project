output "storage_bucket_name" {
  description = "Google Cloud Storage Bucket Name"
  value       = google_storage_bucket.raw_landing_bucket.name
}

output "bigquery_dataset_id" {
  description = "BigQuery Dataset ID"
  value       = google_bigquery_dataset.staged_dataset.dataset_id
}