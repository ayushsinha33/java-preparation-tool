#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

sparse_topics = []

for module in data['modules']:
    for topic in module['topics']:
        content_count = len(topic['content'])
        if content_count < 5:
            sparse_topics.append({
                'module': module['category'],
                'topic': topic['title'],
                'blocks': content_count
            })

sparse_topics.sort(key=lambda x: x['blocks'])

print(f"Found {len(sparse_topics)} topics with < 5 content blocks:\n")
for item in sparse_topics[:20]:
    print(f"{item['blocks']} blocks: {item['module']} → {item['topic']}")

