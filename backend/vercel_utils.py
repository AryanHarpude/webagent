# filepath: c:\Users\harpu\OneDrive\Desktop\Web Agent\backend\vercel_utils.py
import requests
import json

def deploy_to_vercel(project_name, files, vercel_token, vercel_org_id, vercel_project_id):
    url = "https://api.vercel.com/v13/deployments"
    headers = {
        "Authorization": f"Bearer {vercel_token}",
        "Content-Type": "application/json"
    }
    payload = {
        "name": project_name,
        "project": vercel_project_id,
        "files": files,
        "target": "production",
        "gitSource": None,
        "teamId": vercel_org_id
    }
    response = requests.post(url, headers=headers, data=json.dumps(payload))
    if response.status_code == 201:
        deployment_url = response.json()["url"]
        return f"https://{deployment_url}"
    else:
        print("Vercel error:", response.text)
        return None