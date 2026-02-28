import datetime
import os
import json

print(f"Cron job executed at {datetime.datetime.utcnow().isoformat()}Z")
print(f"Environment: PORT={os.environ.get('PORT', 'not set')}")
print(json.dumps({"status": "completed", "timestamp": datetime.datetime.utcnow().isoformat()}))
print("Job finished successfully")
