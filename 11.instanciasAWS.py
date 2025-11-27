import boto3
import os
import json
from dotenv import load_dotenv
from pprint import pprint


# Cargar variables desde .env
load_dotenv()

# Leer credenciales desde variables de entorno
aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
aws_region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
aws_session_token = os.getenv('AWS_SESSION_TOKEN')

# Validar que existan las credenciales
if not aws_access_key_id or not aws_secret_access_key:
    raise ValueError("Las variables de entorno AWS_ACCESS_KEY_ID y AWS_SECRET_ACCESS_KEY no están configuradas")

ec2 = boto3.client(
    'ec2',
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name=aws_region,
    aws_session_token=aws_session_token
)

lab_instances = ec2.describe_instances()

"""pprint(lab_instances)"""

instance_id = lab_instances["Reservations"][0]["Instances"][0]["InstanceId"]
print(f"ID de la instancia: {instance_id}")

# Ejemplo detener instancia (usa la variable, no el string)
ec2.stop_instances(InstanceIds=[instance_id])
print(f"✓ Instancia {instance_id} detenida")


