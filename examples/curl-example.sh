curl "https://api.apify.com/v2/acts/george.the.developer~entity-osint-enricher/run-sync-get-dataset-items?token=YOUR_API_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "entities": ["Huawei Technologies", "Gazprom"],
    "enableSanctions": true,
    "enableCorporateRegistry": true,
    "enableNews": true,
    "enableContacts": true
  }'
