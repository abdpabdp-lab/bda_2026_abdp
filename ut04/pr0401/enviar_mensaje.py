import boto3
import json

# Creamos el cliente de SQS (asegúrate de indicar la región si no la tienes por defecto, ej. region_name='us-east-1')

sqs = boto3.client('sqs', region_name='us-east-1')

# Sustituye esto por la URL real de tu cola ColaPrioridad
queue_url = 'https://sqs.us-east-1.amazonaws.com/072651711569/ColaPrioridad'

# Creamos el diccionario con el formato del Ejercicio 4
datos_mensaje = {
    "prioridad": "ALTA",
    "mensaje": "Mensaje enviado desde Python en mi equipo"
}

# Serializamos el diccionario a texto JSON
mensaje_serializado = json.dumps(datos_mensaje)

# Enviamos el mensaje a la cola SQS
response = sqs.send_message(
    QueueUrl=queue_url,
    MessageBody=mensaje_serializado
)

print("Mensaje enviado con éxito. ID:", response['MessageId'])
