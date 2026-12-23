import json
from datetime import datetime, timezone
import requests

BASE = "https://sistema.adaptabrasil.mcti.gov.br/api"
MAP_URL = f"{BASE}/mapa-dados/BR/municipio/2/2020/null/adaptabrasil"
TOTAL_URL = f"{BASE}/total/BR/municipio/2/null/2020/adaptabrasil"

headers = {"User-Agent": "geoportal-adaptabrasil/1.0"}

mapa_resp = requests.get(MAP_URL, headers=headers, timeout=60)
mapa_resp.raise_for_status()

total_resp = requests.get(TOTAL_URL, headers=headers, timeout=60)
total_resp.raise_for_status()

payload = {
    "updated_at": datetime.now(timezone.utc).isoformat(),
    "source_url": "https://sistema.adaptabrasil.mcti.gov.br/2/1/2020/null/BR/municipio/null/adaptabrasil",
    "mapa": mapa_resp.json(),
    "totais": total_resp.json(),
}

with open("data/adaptabrasil_2_2020.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False)
