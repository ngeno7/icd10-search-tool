import requests
import string
import chromadb
import json


client = chromadb.PersistentClient(path="./chroma")

collection = client.get_or_create_collection("icd10")

for letter in string.ascii_uppercase:
    for number in range(0,99):
        code = f"{letter}{str(number).zfill(2)}"
        print(f"requesting for code {code}")
        response = requests.get(f"http://icd10api.com/?code={code}&desc=long&r=json")
        icd10item = response.json()
        print(icd10item)
        if icd10item['Response'] == 'True':
            print(f"adding ...{icd10item['Name']}")
            collection.upsert(
                ids=icd10item['Name'],
                documents=icd10item['Description'],
                metadatas={
                    "symptoms": json.dumps(icd10item["Inclusions"]) if 'Inclusions' in icd10item else "[]",
                    "type": icd10item["Type"],
                    "valid": icd10item["Valid"],
                }
            )
