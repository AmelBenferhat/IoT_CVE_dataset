import requests
import pandas as pd
import time

cve_data = []

url = "https://services.nvd.nist.gov/rest/json/cves/2.0"

params = {
    "keywordSearch": "IoT",
    "resultsPerPage": 200,
    "startIndex": 0
}

while len(cve_data) < 1200:
    try:
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()
        data = response.json()

        vulnerabilities = data.get("vulnerabilities", [])

        if not vulnerabilities:
            break

        for item in vulnerabilities:
            cve_id = item["cve"]["id"]
            descriptions = item["cve"]["descriptions"]
            
            description_text = ""
            for desc in descriptions:
                if desc["lang"] == "en":
                    description_text = desc["value"]
                    break

            cve_data.append({
                "CVE_ID": cve_id,
                "Description": description_text
            })

        print("عدد السجلات الحالي:", len(cve_data))

        params["startIndex"] += 200
        time.sleep(2)

    except Exception as e:
        print("حدث خطأ:", e)
        break

df = pd.DataFrame(cve_data)
df.to_csv("IoT_CVE_dataset_API.csv", index=False, encoding='utf-8-sig')

print("تم حفظ الملف بنجاح ✅")