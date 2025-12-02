#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

# Find Collections and DSA modules
collections_idx = next(i for i, m in enumerate(data['modules']) if m['id'] == 'java-collections')
dsa_idx = next(i for i, m in enumerate(data['modules']) if m['id'] == 'dsa-roadmap')

collections_module = data['modules'][collections_idx]
dsa_module = data['modules'][dsa_idx]

# Add DSA String problems to Collections as new topics
string_problems = [t for t in dsa_module['topics'] if 'String' in t['title']]

# Insert string problems into collections
for problem in string_problems:
    collections_module['topics'].append(problem)

print(f"✓ Added {len(string_problems)} string problems to Collections module")

# Keep DSA module for other data structures (Arrays, Linked List, Trees, DP)
print(f"✓ DSA module has {len(dsa_module['topics'])} topics")
print(f"✓ Collections module now has {len(collections_module['topics'])} topics")

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("✓ Restructuring complete!")

