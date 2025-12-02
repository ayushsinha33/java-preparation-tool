#!/usr/bin/env python3
import json
import re

with open('src/data.json', 'r') as f:
    data = json.load(f)

# Find DSA module
dsa_idx = next(i for i, m in enumerate(data['modules']) if m['id'] == 'dsa-roadmap')
dsa_module = data['modules'][dsa_idx]

# Problem patterns to extract
problem_patterns = [
    r'Problem: (.+?)(?=\.|$)',
    r'^(.+?)\s*-\s*(.+?)(?:\.|$)',
]

def extract_problem_title(text):
    """Extract problem title from text content"""
    # Look for "Problem: " pattern
    if 'Problem:' in text:
        match = re.search(r'Problem:\s*(.+?)(?:\.|$)', text)
        if match:
            return match.group(1).strip()
    return None

updated_topics = 0
total_problems = 0

for topic in dsa_module['topics']:
    print(f"\n📝 Processing: {topic['title']}")
    
    new_content = []
    i = 0
    
    while i < len(topic['content']):
        item = topic['content'][i]
        
        # Check if this is a text block with "Problem:"
        if item['type'] == 'text' and 'Problem:' in item['value']:
            problem_title = extract_problem_title(item['value'])
            
            if problem_title:
                total_problems += 1
                # Add heading for problem
                new_content.append({
                    'type': 'heading',
                    'value': f'Problem: {problem_title}'
                })
                
                # Modify text to remove "Problem:" part
                remaining_text = item['value'].replace(f'Problem: {problem_title}.', '').strip()
                if remaining_text:
                    new_content.append({
                        'type': 'text',
                        'value': remaining_text
                    })
                
                updated_topics += 1
            else:
                new_content.append(item)
        else:
            new_content.append(item)
        
        i += 1
    
    topic['content'] = new_content
    print(f"   ✓ Added {total_problems} problem headings")

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print(f"\n✅ Complete!")
print(f"   Total problems with headings: {total_problems}")
print(f"   Topics updated: {updated_topics}")

