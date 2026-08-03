resource "google_storage_bucket_iam_member" "storage_admin" {
  bucket = google_storage_bucket.raw_landing_bucket.name
  role   = "roles/storage.objectAdmin"
  member = "group:devops-team@example.com"
}

resource "google_bigquery_dataset_iam_member" "bigquery_editor" {
  dataset_id = google_bigquery_dataset.staged_dataset.dataset_id
  role       = "roles/bigquery.dataEditor"
  member     = "group:data-team@example.com"
}