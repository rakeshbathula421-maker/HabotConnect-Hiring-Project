resource "google_storage_bucket" "raw_landing_bucket" {
  name     = var.bucket_name
  location = var.region

  uniform_bucket_level_access = true

  versioning {
    enabled = true
  }

  labels = {
    environment = "staging"
    project     = "habot"
  }
}

resource "google_bigquery_dataset" "staged_dataset" {
  dataset_id = var.dataset_id
  location   = var.region

  description = "D1 Staged and Enforced Student Dataset"

  labels = {
    environment = "staging"
    project     = "habot"
  }
}