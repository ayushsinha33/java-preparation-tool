#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

# 1. Remove string problems from Collections (revert)
collections_idx = next(i for i, m in enumerate(data['modules']) if m['id'] == 'java-collections')
collections_module = data['modules'][collections_idx]

# Keep only non-string topics in Collections
collections_module['topics'] = [t for t in collections_module['topics'] if not t['title'].startswith('Strings -')]

print(f"✓ Removed string problems from Collections")
print(f"✓ Collections now has {len(collections_module['topics'])} topics")

# 2. Reorganize DSA module with subtopics
dsa_idx = next(i for i, m in enumerate(data['modules']) if m['id'] == 'dsa-roadmap')
dsa_module = data['modules'][dsa_idx]

# Group problems by category
arrays_problems = []
strings_problems = []
linked_list_problems = []
trees_problems = []
dp_problems = []

for topic in dsa_module['topics']:
    if topic['title'].startswith('Arrays -'):
        arrays_problems.append(topic)
    elif topic['title'].startswith('Strings -'):
        strings_problems.append(topic)
    elif topic['title'].startswith('Linked List -'):
        linked_list_problems.append(topic)
    elif topic['title'].startswith('Trees -'):
        trees_problems.append(topic)
    elif topic['title'].startswith('Dynamic Programming -'):
        dp_problems.append(topic)

# Create new organized topics
organized_topics = []

# Arrays subtopic
if arrays_problems:
    arrays_content = []
    for prob in arrays_problems:
        arrays_content.extend(prob['content'])
    organized_topics.append({
        'title': 'Arrays - Must Know Problems',
        'content': arrays_content
    })

# Strings subtopic
if strings_problems:
    strings_content = []
    for prob in strings_problems:
        strings_content.extend(prob['content'])
    organized_topics.append({
        'title': 'Strings - Must Know Problems',
        'content': strings_content
    })

# Linked Lists subtopic
if linked_list_problems:
    ll_content = []
    for prob in linked_list_problems:
        ll_content.extend(prob['content'])
    organized_topics.append({
        'title': 'Linked Lists - Must Know Problems',
        'content': ll_content
    })

# Trees subtopic
if trees_problems:
    trees_content = []
    for prob in trees_problems:
        trees_content.extend(prob['content'])
    organized_topics.append({
        'title': 'Trees - Must Know Problems',
        'content': trees_content
    })

# Dynamic Programming subtopic
if dp_problems:
    dp_content = []
    for prob in dp_problems:
        dp_content.extend(prob['content'])
    organized_topics.append({
        'title': 'Dynamic Programming - Must Know Problems',
        'content': dp_content
    })

dsa_module['topics'] = organized_topics

print(f"\n✓ Reorganized DSA module:")
print(f"  - Arrays: {len(arrays_problems)} problems")
print(f"  - Strings: {len(strings_problems)} problems")
print(f"  - Linked Lists: {len(linked_list_problems)} problems")
print(f"  - Trees: {len(trees_problems)} problems")
print(f"  - Dynamic Programming: {len(dp_problems)} problems")
print(f"\n✓ DSA now has {len(organized_topics)} subtopics (was {len(dsa_module['topics'])} flat topics)")

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("\n✅ Restructuring complete!")

