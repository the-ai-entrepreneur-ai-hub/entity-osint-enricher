/**
 * Entity OSINT Enricher — Node.js API Example
 *
 * Full company intelligence: OFAC sanctions, corporate registry,
 * news sentiment, and contact extraction in one API call.
 *
 * Install: npm install apify-client
 * Run: node nodejs-api.js
 *
 * Actor: https://apify.com/george.the.developer/entity-osint-enricher
 */

import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });

// --- Example 1: Full enrichment (all 4 modules) ---

const run = await client.actor('george.the.developer/entity-osint-enricher').call({
    entities: [
        'Huawei Technologies',
        'Gazprom',
        'Apple Inc',
    ],
    enableSanctions: true,
    enableCorporateRegistry: true,
    enableNews: true,
    enableContacts: true,
    matchThreshold: 70,
    maxNewsArticles: 10,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();

console.log(`\n=== Entity OSINT Results (${items.length} entities) ===\n`);

items.forEach(item => {
    console.log(`--- ${item.entity} ---`);
    console.log(`  Overall Risk: ${item.overallRiskLevel}`);

    if (item.sanctions) {
        console.log(`  Sanctions: ${item.sanctions.isSanctioned ? 'MATCH FOUND' : 'Clear'}`);
        if (item.sanctions.isSanctioned) {
            console.log(`    Top confidence: ${item.sanctions.topConfidence}%`);
            item.sanctions.matches?.forEach(m => {
                console.log(`    -> ${m.matchedName} (${m.confidence}%) [${m.programs.join(', ')}]`);
            });
        }
    }

    if (item.corporate) {
        console.log(`  Corporate: ${item.corporate.legalName || 'Not found'}`);
        console.log(`    Jurisdiction: ${item.corporate.jurisdiction || 'N/A'}`);
        console.log(`    Status: ${item.corporate.status || 'N/A'}`);
    }

    if (item.news) {
        console.log(`  News: ${item.news.articleCount} articles — ${item.news.sentiment?.summary}`);
    }

    if (item.contacts) {
        console.log(`  Emails: ${item.contacts.emails?.join(', ') || 'None'}`);
        console.log(`  Phones: ${item.contacts.phones?.join(', ') || 'None'}`);
    }

    console.log();
});


// --- Example 2: Sanctions-only screening (faster, cheaper modules disabled) ---

const sanctionsRun = await client.actor('george.the.developer/entity-osint-enricher').call({
    entities: ['Huawei Technologies', 'Sberbank', 'Microsoft Corporation'],
    enableSanctions: true,
    enableCorporateRegistry: false,
    enableNews: false,
    enableContacts: false,
    matchThreshold: 60,
});

const sanctionsResults = await client.dataset(sanctionsRun.defaultDatasetId).listItems();

console.log('\n=== Sanctions-Only Screening ===\n');
sanctionsResults.items.forEach(item => {
    const status = item.sanctions?.isSanctioned ? 'SANCTIONED' : 'CLEAR';
    console.log(`${item.entity}: ${status}`);
});


// --- Example 3: Batch processing with webhook ---

const batchRun = await client.actor('george.the.developer/entity-osint-enricher').start({
    entities: ['Entity 1', 'Entity 2', 'Entity 3'],
    enableSanctions: true,
    enableCorporateRegistry: true,
    enableNews: true,
    enableContacts: true,
}, {
    waitForFinish: 0, // Don't wait — use webhook or poll
});

console.log(`\nBatch run started: ${batchRun.id}`);
console.log(`Check status: https://api.apify.com/v2/actor-runs/${batchRun.id}`);
