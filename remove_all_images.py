#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

total_images_removed = 0

# Go through all modules
for module in data['modules']:
    for topic in module['topics']:
        original_count = len(topic['content'])
        
        # Remove all image type content
        topic['content'] = [item for item in topic['content'] if item.get('type') != 'image']
        
        images_removed = original_count - len(topic['content'])
        if images_removed > 0:
            total_images_removed += images_removed
            print(f"✓ {module['category']} - {topic['title']}: removed {images_removed} image(s)")

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print(f"\n✅ Complete! Total images removed: {total_images_removed}")

