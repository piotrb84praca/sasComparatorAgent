#!/bin/bash
cd infra
terraform init
terraform apply -auto-approve
cd ..
streamlit run ui/app.py
