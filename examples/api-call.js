import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_API_TOKEN' });

const input = {
    entities: ['Huawei Technologies', 'Gazprom', 'Apple Inc'],
    enableSanctions: true,
    enableCorporateRegistry: true,
    enableNews: true,
    enableContacts: true,
    matchThreshold: 70,
};

const run = await client.actor('george.the.developer/entity-osint-enricher').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

for (const item of items) {
    console.log(`${item.entity}: ${item.overallRiskLevel}`);
    console.log(`  Sanctioned: ${item.sanctions?.isSanctioned}`);
    console.log(`  Corporate Status: ${item.corporate?.status}`);
    console.log(`  News Sentiment: ${item.news?.sentiment?.summary}`);
    console.log(`  Emails: ${item.contacts?.emails?.join(', ')}`);
}
