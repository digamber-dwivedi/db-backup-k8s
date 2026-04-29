# PostgreSQL DB Backup — Kubernetes CronJob

Automated PostgreSQL database backup to AWS S3 using Python, Docker, and Kubernetes.

## What it does
- Takes full PostgreSQL dump using `pg_dump`
- Uploads backup to S3 with timestamp
- Runs automatically every night at 2 AM via Kubernetes CronJob

## Stack
- Python + boto3 + psycopg2
- Docker
- Kubernetes CronJob
- AWS S3 (via EC2 IAM Role — no static keys)

## Project
Built for GaadiyaHub — a vehicle marketplace platform running on K3s Kubernetes on AWS.

## Usage
```bash
# Manual trigger
kubectl create job db-backup-test --from=cronjob/db-backup -n backend

# Check logs
kubectl logs <pod-name> -n backend
```

## Security
- DB credentials via Kubernetes Secret
- AWS access via EC2 IAM Role — no hardcoded keys