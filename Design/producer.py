from google.cloud import pubsub_v1      # pip install google-cloud-pubsub  ##to install
import glob                             # for searching for json file 
import json
import os 
import csv 

# Import labels.csv
csv_file_path = 'Labels (1).csv'

# Search the current directory for the JSON file (including the service account key) 
# to set the GOOGLE_APPLICATION_CREDENTIALS environment variable.
files=glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"]=files[0];

# Set the project_id with your project ID
project_id="deft-racer-485415-t6";
topic_name = "M1Design";   # change it for your topic name if needed

# create a publisher and get the topic path for the publisher
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_name)
print(f"Published messages with ordering keys to {topic_path}.")

with open(csv_file_path, mode='r', encoding='utf-8') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for row in csv_reader:
        # Replace empty strings with 'nan' for temperature and humidity
        if 'temperature' in row and row['temperature'] == '':
            row['temperature'] = 'nan'
        if 'humidity' in row and row['humidity'] == '':
            row['humidity'] = 'nan'
        if 'pressure' in row and row['pressure'] == '':
            row['pressure'] = 'nan'

        # Convert the dictionary row to a JSON string
        message_json = json.dumps(row)
        # Encode the JSON string to bytes
        message_bytes = message_json.encode('utf-8')
        # send the value 
        print(f"Producing a record: {message_json}")
        future = publisher.publish(topic_path, message_bytes)
        #ensure that the publishing has been completed successfully
        future.result()
 