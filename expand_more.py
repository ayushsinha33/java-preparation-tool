#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

def expand_section(modules, module_name, topic_name, new_content):
    for module in modules:
        if module['category'] == module_name:
            for topic in module['topics']:
                if topic['title'] == topic_name:
                    topic['content'] = new_content
                    return True
    return False

# Expand String vs StringBuilder vs StringBuffer
string_comparison_content = [
    {
        "type": "text",
        "value": "String, StringBuilder, and StringBuffer are three ways to work with textual data in Java. Understanding their differences is crucial for writing efficient code, especially when dealing with string manipulation."
    },
    {
        "type": "table",
        "headers": ["Feature", "String", "StringBuilder", "StringBuffer"],
        "rows": [
            ["Mutability", "Immutable", "Mutable", "Mutable"],
            ["Thread-safe", "No", "No", "Yes (synchronized)"],
            ["Performance", "Slow for concatenation", "Fast", "Slower than StringBuilder"],
            ["Use Case", "Immutability required", "Single-threaded", "Multi-threaded"],
            ["Memory", "Creates new object on change", "Modifies same object", "Modifies same object"],
            ["Package", "java.lang", "java.lang", "java.lang"]
        ]
    },
    {
        "type": "text",
        "value": "String - Immutable: Once created, value cannot be changed. Any modification creates a new String object."
    },
    {
        "type": "code",
        "language": "java",
        "value": "String str = \"Hello\";\nstr = str + \" World\";  // Creates NEW String object, old \"Hello\" eligible for GC\n\n// Problem with concatenation in loop\nString result = \"\";\nfor (int i = 0; i < 1000; i++) {\n    result += i;  // Creates 1000 new String objects! Very inefficient\n}\n// Time Complexity: O(n²) due to repeated copying"
    },
    {
        "type": "text",
        "value": "StringBuilder - Mutable, Not Thread-Safe: Best for single-threaded string manipulation."
    },
    {
        "type": "code",
        "language": "java",
        "value": "StringBuilder sb = new StringBuilder(\"Hello\");\nsb.append(\" World\");  // Modifies same object - efficient!\nsb.append(\" Java\");\nsb.insert(6, \"Beautiful \");\nsb.delete(0, 6);\nsb.reverse();\n\nString result = sb.toString();  // Convert to String\n\n// Efficient loop concatenation\nStringBuilder builder = new StringBuilder();\nfor (int i = 0; i < 1000; i++) {\n    builder.append(i);  // No new objects - modifies existing\n}\nString finalResult = builder.toString();\n// Time Complexity: O(n)"
    },
    {
        "type": "text",
        "value": "StringBuffer - Mutable, Thread-Safe: All methods are synchronized. Use in multi-threaded environments."
    },
    {
        "type": "code",
        "language": "java",
        "value": "StringBuffer sbf = new StringBuffer(\"Hello\");\nsbf.append(\" World\");  // Thread-safe but slower than StringBuilder\n\n// In multi-threaded scenario\npublic synchronized String buildMessage() {\n    StringBuffer buffer = new StringBuffer();\n    // Multiple threads can safely use StringBuffer\n    buffer.append(\"Thread: \");\n    buffer.append(Thread.currentThread().getName());\n    return buffer.toString();\n}"
    },
    {
        "type": "text",
        "value": "Performance Comparison:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Benchmark: Concatenate 10,000 strings\n\n// String: ~2000ms (creates 10,000 objects)\nString s = \"\";\nfor (int i = 0; i < 10000; i++) {\n    s += \"a\";\n}\n\n// StringBuilder: ~2ms (modifies same object)\nStringBuilder sb = new StringBuilder();\nfor (int i = 0; i < 10000; i++) {\n    sb.append(\"a\");\n}\n\n// StringBuffer: ~5ms (synchronized overhead)\nStringBuffer sbf = new StringBuffer();\nfor (int i = 0; i < 10000; i++) {\n    sbf.append(\"a\");\n}"
    },
    {
        "type": "text",
        "value": "When to Use Which?"
    },
    {
        "type": "list",
        "items": [
            "String: When value won't change (constants, method parameters)",
            "StringBuilder: When doing string manipulation in single thread (99% of cases)",
            "StringBuffer: When doing string manipulation in multi-threaded environment (rare)"
        ]
    },
    {
        "type": "text",
        "value": "Interview Tip: String concatenation with + operator in loops is O(n²) time complexity. Always use StringBuilder for loops!"
    }
]

expand_section(data['modules'], "Java Advanced Concepts", "String vs StringBuilder vs StringBuffer", string_comparison_content)

# Expand SQL JOINS
sql_joins_content = [
    {
        "type": "text",
        "value": "SQL JOINS combine rows from two or more tables based on a related column. Understanding joins is fundamental for working with relational databases."
    },
    {
        "type": "table",
        "headers": ["Join Type", "Description"],
        "rows": [
            ["INNER JOIN", "Returns only matching rows in both tables"],
            ["LEFT JOIN", "Returns all rows from left table, even if no match in right"],
            ["RIGHT JOIN", "Returns all rows from right table, even if no match in left"],
            ["FULL JOIN", "Returns all rows from both tables; fills NULL if no match"],
            ["CROSS JOIN", "Returns Cartesian product (every combination)"]
        ]
    },
    {
        "type": "text",
        "value": "Sample Tables for Examples:"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "-- Employees Table\nid | name    | dept_id\n---|---------|--------\n1  | Alice   | 10\n2  | Bob     | 20\n3  | Charlie | NULL\n4  | David   | 10\n\n-- Departments Table\ndept_id | dept_name\n--------|----------\n10      | HR\n20      | IT\n30      | Finance"
    },
    {
        "type": "text",
        "value": "INNER JOIN - Returns ONLY matching rows:"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "SELECT e.name, d.dept_name\nFROM Employees e\nINNER JOIN Departments d ON e.dept_id = d.dept_id;\n\n-- Result:\nname    | dept_name\n--------|----------\nAlice   | HR\nBob     | IT\nDavid   | HR\n\n-- Charlie (NULL dept) and Finance (no employees) excluded"
    },
    {
        "type": "text",
        "value": "LEFT JOIN - Returns ALL from left table:"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "SELECT e.name, d.dept_name\nFROM Employees e\nLEFT JOIN Departments d ON e.dept_id = d.dept_id;\n\n-- Result:\nname    | dept_name\n--------|----------\nAlice   | HR\nBob     | IT\nCharlie | NULL      -- Included even though no match\nDavid   | HR"
    },
    {
        "type": "text",
        "value": "RIGHT JOIN - Returns ALL from right table:"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "SELECT e.name, d.dept_name\nFROM Employees e\nRIGHT JOIN Departments d ON e.dept_id = d.dept_id;\n\n-- Result:\nname    | dept_name\n--------|----------\nAlice   | HR\nBob     | IT\nDavid   | HR\nNULL    | Finance   -- Included even though no employees"
    },
    {
        "type": "text",
        "value": "FULL OUTER JOIN - Returns ALL from both tables:"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "SELECT e.name, d.dept_name\nFROM Employees e\nFULL OUTER JOIN Departments d ON e.dept_id = d.dept_id;\n\n-- Result:\nname    | dept_name\n--------|----------\nAlice   | HR\nBob     | IT\nCharlie | NULL      -- No dept match\nDavid   | HR\nNULL    | Finance   -- No employee match"
    },
    {
        "type": "text",
        "value": "CROSS JOIN - Cartesian Product (every combination):"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "SELECT e.name, d.dept_name\nFROM Employees e\nCROSS JOIN Departments d;\n\n-- Result: 4 employees × 3 departments = 12 rows\n-- Alice-HR, Alice-IT, Alice-Finance, Bob-HR, Bob-IT, ..."
    },
    {
        "type": "text",
        "value": "Self Join - Join table with itself:"
    },
    {
        "type": "code",
        "language": "sql",
        "value": "-- Find employees in same department\nSELECT e1.name AS employee1, e2.name AS employee2, e1.dept_id\nFROM Employees e1\nINNER JOIN Employees e2 ON e1.dept_id = e2.dept_id\nWHERE e1.id < e2.id;  -- Avoid duplicates\n\n-- Result:\nemployee1 | employee2 | dept_id\n----------|-----------|--------\nAlice     | David     | 10"
    }
]

expand_section(data['modules'], "SQL & Databases", "SQL JOINS", sql_joins_content)

# Save
with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("✅ Expanded 3 sections:")
print(f"   1. Access Modifiers: {len(access_modifiers_content)} blocks")
print(f"   2. Generics: {len(generics_content)} blocks")
print(f"   3. SQL JOINS: {len(sql_joins_content)} blocks")

