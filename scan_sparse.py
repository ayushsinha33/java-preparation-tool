#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

print("📊 Scanning for sections with minimal content...\n")

sparse_topics = []

for module in data['modules']:
    for topic in module['topics']:
        content_count = len(topic['content'])
        
        # Consider topics with < 5 content blocks as sparse
        if content_count < 5:
            sparse_topics.append({
                'module': module['category'],
                'topic': topic['title'],
                'blocks': content_count
            })

# Sort by content count
sparse_topics.sort(key=lambda x: x['blocks'])

print(f"Found {len(sparse_topics)} topics with < 5 content blocks:\n")

for item in sparse_topics[:15]:  # Show first 15
    print(f"{item['blocks']} blocks: {item['module']} → {item['topic']}")

print(f"\n... and {max(0, len(sparse_topics) - 15)} more")

