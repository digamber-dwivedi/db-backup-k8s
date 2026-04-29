import psycopg2
import boto3
import os
import subprocess
from datetime import datetime

DB_HOST = os.environ.get('DB_HOST')
DB_PORT = os.environ.get('DB_PORT', '5432')
DB_NAME = os.environ.get('DB_NAME')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')
S3_BUCKET = os.environ.get('S3_BUCKET')
S3_REGION = os.environ.get('S3_REGION')

def backup_database():
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f"/tmp/{DB_NAME}_{timestamp}.sql"

    print(f"Taking backup of {DB_NAME}...")

    env = os.environ.copy()
    env['PGPASSWORD'] = DB_PASSWORD

    subprocess.run([
        'pg_dump',
        '-h', DB_HOST,
        '-p', DB_PORT,
        '-U', DB_USER,
        '-d', DB_NAME,
        '-f', backup_file
    ], env=env, check=True)

    print(f"Backup saved: {backup_file}")

    s3 = boto3.client('s3', region_name=S3_REGION)
    s3.upload_file(backup_file, S3_BUCKET, f"backups/{os.path.basename(backup_file)}")

    print(f"Uploaded to S3: s3://{S3_BUCKET}/backups/")

if __name__ == '__main__':
    backup_database()