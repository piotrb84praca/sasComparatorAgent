provider "google" {
  project = var.project_id
  region  = "europe-central2"
}

variable "project_id" {}

resource "google_project_service" "vertex_ai" {
  service = "aiplatform.googleapis.com"
}

resource "google_project_service" "iam" {
  service = "iam.googleapis.com"
}

resource "google_service_account" "agent_sa" {
  account_id   = "sas-agent-sa"
  display_name = "SAS Agent SA"
}

resource "google_project_iam_member" "vertex_role" {
  role   = "roles/aiplatform.user"
  member = "serviceAccount:${google_service_account.agent_sa.email}"
}
