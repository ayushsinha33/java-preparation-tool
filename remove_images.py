#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

# Find Collections module
collections_idx = next(i for i, m in enumerate(data['modules']) if m['id'] == 'java-collections')
collections_module = data['modules'][collections_idx]

# Find HashMap topic
hashmap_idx = next(i for i, t in enumerate(collections_module['topics']) if t['title'] == 'HashMap Internal Working')
hashmap_topic = collections_module['topics'][hashmap_idx]

# Remove all images except the first one
new_content = []
image_count = 0

for item in hashmap_topic['content']:
    if item['type'] == 'image':
        image_count += 1
        if image_count == 1:
            # Keep first image only
            new_content.append(item)
            print(f"✓ Keeping: {item['caption']}")
        else:
            print(f"✗ Removing: {item['caption']}")
    else:
        new_content.append(item)

hashmap_topic['content'] = new_content

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print(f"\n✅ Complete! HashMap now has 1 image (removed {image_count - 1})")

