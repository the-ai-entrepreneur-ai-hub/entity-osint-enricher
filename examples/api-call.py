from apify_client import ApifyClient

client = ApifyClient('YOUR_API_TOKEN')

run = client.actor('george.the.developer/entity-osint-enricher').call(run_input={
    'entities': ['Huawei Technologies', 'Gazprom', 'Apple Inc'],
    'enableSanctions': True,
    'enableCorporateRegistry': True,
    'enableNews': True,
    'enableContacts': True,
    'matchThreshold': 70,
})

for item in client.dataset(run['defaultDatasetId']).iterate_items():
    print(f"\n{item['entity']}: {item['overallRiskLevel']}")
    print(f"  Sanctioned: {item['sanctions']['isSanctioned']}")
    print(f"  Corporate: {item['corporate']['status']}")
    print(f"  News: {item['news']['sentiment']['summary']}")
