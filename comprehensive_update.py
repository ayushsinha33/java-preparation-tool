#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

def find_and_update_topic(modules, module_name, topic_name, new_content):
    for module in modules:
        if module['category'] == module_name:
            for topic in module['topics']:
                if topic['title'] == topic_name:
                    old_len = len(topic['content'])
                    topic['content'] = new_content
                    print(f"✓ {topic_name}: {old_len} → {len(new_content)} blocks")
                    return True
    return False

def add_topic_to_module(modules, module_name, new_topic, position=None):
    for module in modules:
        if module['category'] == module_name:
            if position is not None:
                module['topics'].insert(position, new_topic)
            else:
                module['topics'].append(new_topic)
            print(f"✓ Added '{new_topic['title']}' to {module_name}")
            return True
    return False

# ============================================================
# 1. UPDATE HashSet Internal Working - Explain PRESENT
# ============================================================
hashset_content = [
    {
        "type": "text",
        "value": "HashSet internally uses a HashMap to store elements. The key insight is that HashSet stores elements as keys in the HashMap, and uses a dummy constant object called PRESENT as the value for all entries."
    },
    {
        "type": "text",
        "value": "What is PRESENT?"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Inside HashSet source code (simplified)\npublic class HashSet<E> implements Set<E> {\n    \n    // Internal HashMap to store elements\n    private transient HashMap<E, Object> map;\n    \n    // PRESENT is a dummy value - same object used for ALL entries\n    // It's just a placeholder because HashMap needs a value\n    private static final Object PRESENT = new Object();\n    \n    public HashSet() {\n        map = new HashMap<>();\n    }\n    \n    // add() puts element as KEY, PRESENT as VALUE\n    public boolean add(E e) {\n        return map.put(e, PRESENT) == null;\n        // Returns true if key was new (put returned null)\n        // Returns false if key existed (put returned old PRESENT)\n    }\n    \n    // contains() just checks if key exists\n    public boolean contains(Object o) {\n        return map.containsKey(o);\n    }\n    \n    // remove() removes the key\n    public boolean remove(Object o) {\n        return map.remove(o) == PRESENT;\n    }\n    \n    // size() delegates to map\n    public int size() {\n        return map.size();\n    }\n}"
    },
    {
        "type": "text",
        "value": "Why use PRESENT instead of null?"
    },
    {
        "type": "list",
        "items": [
            "HashMap.put() returns null if key is new, or the old value if key existed",
            "If we used null as value, we couldn't distinguish between 'key was new' and 'key existed with null value'",
            "PRESENT is a single static object - memory efficient (only 1 object for all entries)",
            "Using PRESENT allows add() to correctly return true/false based on whether element was new"
        ]
    },
    {
        "type": "text",
        "value": "Visual Representation:"
    },
    {
        "type": "code",
        "language": "text",
        "value": "HashSet: [\"Apple\", \"Banana\", \"Cherry\"]\n\nInternal HashMap structure:\n┌─────────────┬─────────────┐\n│    KEY      │    VALUE    │\n├─────────────┼─────────────┤\n│  \"Apple\"    │   PRESENT   │  ← Same PRESENT object\n│  \"Banana\"   │   PRESENT   │  ← Same PRESENT object  \n│  \"Cherry\"   │   PRESENT   │  ← Same PRESENT object\n└─────────────┴─────────────┘\n\nPRESENT = new Object()  // Created once, reused for all entries"
    },
    {
        "type": "text",
        "value": "How add() works step by step:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "HashSet<String> set = new HashSet<>();\n\n// Step 1: Add \"Apple\"\nset.add(\"Apple\");\n// Internally: map.put(\"Apple\", PRESENT)\n// HashMap returns null (key was new)\n// add() returns: null == null → true ✓\n\n// Step 2: Add \"Banana\"\nset.add(\"Banana\");\n// Internally: map.put(\"Banana\", PRESENT)\n// HashMap returns null (key was new)\n// add() returns: null == null → true ✓\n\n// Step 3: Try to add \"Apple\" again (duplicate)\nset.add(\"Apple\");\n// Internally: map.put(\"Apple\", PRESENT)\n// HashMap returns PRESENT (key existed, returns old value)\n// add() returns: PRESENT == null → false ✗\n// Element NOT added (already exists)"
    },
    {
        "type": "text",
        "value": "Key Takeaways:"
    },
    {
        "type": "list",
        "items": [
            "HashSet = HashMap where elements are keys and values are ignored",
            "PRESENT is a dummy placeholder object (not null) to make add() return correct boolean",
            "Only ONE PRESENT object exists (static final) - very memory efficient",
            "All Set operations (add, remove, contains) delegate to HashMap key operations",
            "Time complexity: O(1) average for add, remove, contains (same as HashMap)"
        ]
    }
]

find_and_update_topic(data['modules'], "Java Collections Framework", "HashSet Internal Working", hashset_content)

# ============================================================
# 2. ADD Abstract Class vs Interface in OOP
# ============================================================
abstract_vs_interface = {
    "title": "Abstract Class vs Interface",
    "content": [
        {
            "type": "text",
            "value": "Both abstract classes and interfaces are used to achieve abstraction in Java, but they serve different purposes and have distinct characteristics."
        },
        {
            "type": "table",
            "headers": ["Feature", "Abstract Class", "Interface"],
            "rows": [
                ["Methods", "Can have abstract + concrete methods", "Only abstract (Java 7), default/static allowed (Java 8+)"],
                ["Variables", "Can have instance variables", "Only public static final (constants)"],
                ["Constructors", "Can have constructors", "Cannot have constructors"],
                ["Inheritance", "Single inheritance (extends one class)", "Multiple inheritance (implements many)"],
                ["Access Modifiers", "Any (public, protected, private)", "Methods are public by default"],
                ["Speed", "Faster", "Slightly slower (method lookup)"],
                ["When to Use", "IS-A relationship with shared code", "CAN-DO capability/contract"]
            ]
        },
        {
            "type": "text",
            "value": "Abstract Class Example - IS-A Relationship:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Use abstract class when classes share common state and behavior\nabstract class Animal {\n    protected String name;      // Instance variable - shared state\n    protected int age;\n    \n    // Constructor - can initialize state\n    public Animal(String name, int age) {\n        this.name = name;\n        this.age = age;\n    }\n    \n    // Concrete method - shared implementation\n    public void sleep() {\n        System.out.println(name + \" is sleeping...\");\n    }\n    \n    // Abstract method - must be implemented by subclasses\n    public abstract void makeSound();\n    \n    // Abstract method\n    public abstract void move();\n}\n\nclass Dog extends Animal {\n    private String breed;\n    \n    public Dog(String name, int age, String breed) {\n        super(name, age);  // Call parent constructor\n        this.breed = breed;\n    }\n    \n    @Override\n    public void makeSound() {\n        System.out.println(name + \" says: Woof!\");\n    }\n    \n    @Override\n    public void move() {\n        System.out.println(name + \" runs on 4 legs\");\n    }\n}\n\nclass Bird extends Animal {\n    public Bird(String name, int age) {\n        super(name, age);\n    }\n    \n    @Override\n    public void makeSound() {\n        System.out.println(name + \" says: Chirp!\");\n    }\n    \n    @Override\n    public void move() {\n        System.out.println(name + \" flies with wings\");\n    }\n}"
        },
        {
            "type": "text",
            "value": "Interface Example - CAN-DO Capability:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Interfaces define capabilities/contracts\ninterface Flyable {\n    void fly();  // What can fly\n    int getMaxAltitude();\n}\n\ninterface Swimmable {\n    void swim();  // What can swim\n    int getMaxDepth();\n}\n\ninterface Runnable {\n    void run();  // What can run\n}\n\n// A class can implement multiple interfaces\nclass Duck extends Bird implements Flyable, Swimmable {\n    public Duck(String name, int age) {\n        super(name, age);\n    }\n    \n    @Override\n    public void fly() {\n        System.out.println(name + \" flies short distances\");\n    }\n    \n    @Override\n    public int getMaxAltitude() {\n        return 1000;  // meters\n    }\n    \n    @Override\n    public void swim() {\n        System.out.println(name + \" paddles in water\");\n    }\n    \n    @Override\n    public int getMaxDepth() {\n        return 2;  // meters\n    }\n}\n\n// Airplane is not an Animal but CAN fly\nclass Airplane implements Flyable {\n    @Override\n    public void fly() {\n        System.out.println(\"Airplane flies at high speed\");\n    }\n    \n    @Override\n    public int getMaxAltitude() {\n        return 12000;  // meters\n    }\n}"
        },
        {
            "type": "text",
            "value": "Java 8+ Interface Features:"
        },
        {
            "type": "code",
            "language": "java",
            "value": "interface ModernInterface {\n    // Abstract method (must implement)\n    void abstractMethod();\n    \n    // Default method (optional to override)\n    default void defaultMethod() {\n        System.out.println(\"Default implementation\");\n        helperMethod();  // Can call private methods\n    }\n    \n    // Static method (called on interface, not instance)\n    static void staticMethod() {\n        System.out.println(\"Static method in interface\");\n    }\n    \n    // Private method (Java 9+) - helper for default methods\n    private void helperMethod() {\n        System.out.println(\"Private helper\");\n    }\n}\n\n// Usage\nclass MyClass implements ModernInterface {\n    @Override\n    public void abstractMethod() {\n        System.out.println(\"Implemented!\");\n    }\n    // defaultMethod() is inherited as-is (can override if needed)\n}\n\nModernInterface.staticMethod();  // Call static method on interface"
        },
        {
            "type": "text",
            "value": "When to Use Which?"
        },
        {
            "type": "table",
            "headers": ["Use Abstract Class When", "Use Interface When"],
            "rows": [
                ["Classes share common code/state", "Defining a contract/capability"],
                ["IS-A relationship exists", "CAN-DO relationship"],
                ["Need constructors", "Need multiple inheritance"],
                ["Want to provide base implementation", "Want loose coupling"],
                ["Related classes in same hierarchy", "Unrelated classes share behavior"]
            ]
        },
        {
            "type": "text",
            "value": "Real-World Analogy: Abstract Class = 'Vehicle' (Car IS-A Vehicle, shares engine, wheels). Interface = 'GPS-enabled' (Car, Phone, Watch CAN have GPS - unrelated classes, same capability)."
        }
    ]
}

# Find position after "Abstraction" topic
for module in data['modules']:
    if module['category'] == "Java Object Oriented Programming":
        for i, topic in enumerate(module['topics']):
            if topic['title'] == "Abstraction":
                module['topics'].insert(i + 1, abstract_vs_interface)
                print(f"✓ Added 'Abstract Class vs Interface' after Abstraction")
                break
        break

# ============================================================
# 3. UPDATE Custom Objects as HashMap Keys
# ============================================================
custom_hashmap_keys = [
    {
        "type": "text",
        "value": "When using custom objects as HashMap keys, you MUST override both equals() and hashCode() methods. Without proper implementation, HashMap won't work correctly and you'll face unexpected behavior."
    },
    {
        "type": "text",
        "value": "Why is this necessary?"
    },
    {
        "type": "code",
        "language": "text",
        "value": "HashMap lookup process:\n\n1. Calculate hashCode() of key → Determines bucket index\n2. Find the bucket at that index\n3. Compare with equals() → Find exact match in bucket\n\nIf hashCode() not overridden:\n  → Different objects with same data get different buckets\n  → You can never find your key again!\n\nIf equals() not overridden:\n  → Even in same bucket, objects won't match\n  → Duplicate keys get added instead of replaced"
    },
    {
        "type": "text",
        "value": "❌ WRONG: Without overriding equals() and hashCode()"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// BAD - Don't do this!\nclass Employee {\n    private int id;\n    private String name;\n    \n    public Employee(int id, String name) {\n        this.id = id;\n        this.name = name;\n    }\n    // No equals() and hashCode() overridden!\n}\n\npublic class Test {\n    public static void main(String[] args) {\n        Map<Employee, String> map = new HashMap<>();\n        \n        Employee emp1 = new Employee(1, \"John\");\n        map.put(emp1, \"Engineering\");\n        \n        // Create another object with SAME data\n        Employee emp2 = new Employee(1, \"John\");\n        \n        // Try to retrieve\n        System.out.println(map.get(emp2));  // null! 😱\n        \n        // Why? Because:\n        // emp1.hashCode() != emp2.hashCode() (different memory addresses)\n        // emp1.equals(emp2) returns false (Object.equals uses ==)\n        \n        // Even worse - duplicates get added!\n        map.put(emp2, \"HR\");\n        System.out.println(map.size());  // 2! (should be 1)\n    }\n}"
    },
    {
        "type": "text",
        "value": "✅ CORRECT: With proper equals() and hashCode()"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// GOOD - Proper implementation\nclass Employee {\n    private int id;\n    private String name;\n    \n    public Employee(int id, String name) {\n        this.id = id;\n        this.name = name;\n    }\n    \n    @Override\n    public boolean equals(Object o) {\n        if (this == o) return true;  // Same reference\n        if (o == null || getClass() != o.getClass()) return false;\n        \n        Employee employee = (Employee) o;\n        return id == employee.id && \n               Objects.equals(name, employee.name);\n    }\n    \n    @Override\n    public int hashCode() {\n        return Objects.hash(id, name);  // Use same fields as equals()\n    }\n}\n\npublic class Test {\n    public static void main(String[] args) {\n        Map<Employee, String> map = new HashMap<>();\n        \n        Employee emp1 = new Employee(1, \"John\");\n        map.put(emp1, \"Engineering\");\n        \n        Employee emp2 = new Employee(1, \"John\");\n        \n        // Now it works!\n        System.out.println(map.get(emp2));  // \"Engineering\" ✓\n        \n        // Updates instead of adding duplicate\n        map.put(emp2, \"HR\");\n        System.out.println(map.size());  // 1 ✓\n        System.out.println(map.get(emp1));  // \"HR\" ✓\n    }\n}"
    },
    {
        "type": "text",
        "value": "The Contract: equals() and hashCode() Rules"
    },
    {
        "type": "list",
        "items": [
            "If a.equals(b) is true → a.hashCode() MUST equal b.hashCode()",
            "If a.hashCode() != b.hashCode() → a.equals(b) MUST be false",
            "If a.hashCode() == b.hashCode() → a.equals(b) MAY be true or false (collision)",
            "Use the SAME fields in both equals() and hashCode()",
            "hashCode() should be consistent - same object should return same hash"
        ]
    },
    {
        "type": "text",
        "value": "⚠️ Common Mistake: Mutable Keys"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// DANGER: Mutable key fields\nclass MutableEmployee {\n    private int id;\n    private String name;  // Mutable!\n    \n    public void setName(String name) { this.name = name; }\n    \n    @Override\n    public int hashCode() { return Objects.hash(id, name); }\n    \n    @Override\n    public boolean equals(Object o) { /* uses id and name */ }\n}\n\nMap<MutableEmployee, String> map = new HashMap<>();\nMutableEmployee emp = new MutableEmployee(1, \"John\");\nmap.put(emp, \"Engineering\");\n\n// Modify the key after insertion!\nemp.setName(\"Jane\");  // hashCode changes!\n\n// Now the entry is LOST!\nSystem.out.println(map.get(emp));  // null! 😱\n// The entry is still in the map but in the WRONG bucket\n// because hashCode changed after insertion\n\n// SOLUTION: Make key objects immutable (use final fields)"
    },
    {
        "type": "text",
        "value": "Best Practices for HashMap Keys:"
    },
    {
        "type": "list",
        "items": [
            "Always override both equals() and hashCode() together",
            "Use immutable objects as keys (String, Integer are ideal)",
            "If using custom objects, make fields final",
            "Use IDE to generate equals() and hashCode() (less error-prone)",
            "Use Objects.hash() and Objects.equals() for null-safe comparisons"
        ]
    }
]

find_and_update_topic(data['modules'], "Java Collections Framework", "Custom Objects as HashMap Keys", custom_hashmap_keys)

# ============================================================
# 4. UPDATE Stack Implementation (without built-in classes)
# ============================================================
stack_impl_content = [
    {
        "type": "text",
        "value": "A Stack is a LIFO (Last In, First Out) data structure. Here's how to implement it from scratch without using any built-in collection classes."
    },
    {
        "type": "text",
        "value": "Stack Implementation using Array:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class ArrayStack<T> {\n    private Object[] array;\n    private int top;      // Index of top element\n    private int capacity;\n    \n    public ArrayStack(int capacity) {\n        this.capacity = capacity;\n        this.array = new Object[capacity];\n        this.top = -1;  // Empty stack\n    }\n    \n    // Push element onto stack - O(1)\n    public void push(T item) {\n        if (isFull()) {\n            throw new StackOverflowError(\"Stack is full\");\n        }\n        array[++top] = item;\n    }\n    \n    // Pop element from stack - O(1)\n    @SuppressWarnings(\"unchecked\")\n    public T pop() {\n        if (isEmpty()) {\n            throw new RuntimeException(\"Stack is empty\");\n        }\n        T item = (T) array[top];\n        array[top--] = null;  // Help GC\n        return item;\n    }\n    \n    // Peek top element without removing - O(1)\n    @SuppressWarnings(\"unchecked\")\n    public T peek() {\n        if (isEmpty()) {\n            throw new RuntimeException(\"Stack is empty\");\n        }\n        return (T) array[top];\n    }\n    \n    public boolean isEmpty() {\n        return top == -1;\n    }\n    \n    public boolean isFull() {\n        return top == capacity - 1;\n    }\n    \n    public int size() {\n        return top + 1;\n    }\n}\n\n// Usage\nArrayStack<Integer> stack = new ArrayStack<>(5);\nstack.push(10);\nstack.push(20);\nstack.push(30);\nSystem.out.println(stack.pop());   // 30\nSystem.out.println(stack.peek());  // 20\nSystem.out.println(stack.size());  // 2"
    },
    {
        "type": "text",
        "value": "Stack Implementation using Linked List (Dynamic Size):"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class LinkedStack<T> {\n    \n    // Node class for linked list\n    private class Node {\n        T data;\n        Node next;\n        \n        Node(T data) {\n            this.data = data;\n        }\n    }\n    \n    private Node top;  // Top of stack\n    private int size;\n    \n    public LinkedStack() {\n        this.top = null;\n        this.size = 0;\n    }\n    \n    // Push - O(1)\n    public void push(T item) {\n        Node newNode = new Node(item);\n        newNode.next = top;  // New node points to current top\n        top = newNode;       // New node becomes top\n        size++;\n    }\n    \n    // Pop - O(1)\n    public T pop() {\n        if (isEmpty()) {\n            throw new RuntimeException(\"Stack is empty\");\n        }\n        T item = top.data;\n        top = top.next;  // Move top to next node\n        size--;\n        return item;\n    }\n    \n    // Peek - O(1)\n    public T peek() {\n        if (isEmpty()) {\n            throw new RuntimeException(\"Stack is empty\");\n        }\n        return top.data;\n    }\n    \n    public boolean isEmpty() {\n        return top == null;\n    }\n    \n    public int size() {\n        return size;\n    }\n    \n    // Print stack (for debugging)\n    public void print() {\n        Node current = top;\n        System.out.print(\"Stack: \");\n        while (current != null) {\n            System.out.print(current.data + \" -> \");\n            current = current.next;\n        }\n        System.out.println(\"null\");\n    }\n}\n\n// Usage\nLinkedStack<String> stack = new LinkedStack<>();\nstack.push(\"A\");\nstack.push(\"B\");\nstack.push(\"C\");\nstack.print();  // Stack: C -> B -> A -> null\nstack.pop();    // Returns \"C\"\nstack.print();  // Stack: B -> A -> null"
    },
    {
        "type": "text",
        "value": "Visual Representation:"
    },
    {
        "type": "code",
        "language": "text",
        "value": "Array-based Stack:              Linked List Stack:\n┌───┬───┬───┬───┬───┐           ┌───┐   ┌───┐   ┌───┐\n│ 10│ 20│ 30│   │   │           │ 30│ → │ 20│ → │ 10│ → null\n└───┴───┴───┴───┴───┘           └───┘   └───┘   └───┘\n  0   1   2   3   4               top\n          ↑\n         top=2\n\nPush(40):                        Push(40):\n┌───┬───┬───┬───┬───┐           ┌───┐   ┌───┐   ┌───┐   ┌───┐\n│ 10│ 20│ 30│ 40│   │           │ 40│ → │ 30│ → │ 20│ → │ 10│ → null\n└───┴───┴───┴───┴───┘           └───┘   └───┘   └───┘   └───┘\n  0   1   2   3   4               top\n              ↑\n             top=3"
    },
    {
        "type": "text",
        "value": "Comparison: Array vs Linked List Implementation"
    },
    {
        "type": "table",
        "headers": ["Aspect", "Array Stack", "Linked List Stack"],
        "rows": [
            ["Memory", "Fixed size (may waste space)", "Dynamic (uses only needed)"],
            ["Overflow", "Can overflow if full", "No overflow (limited by heap)"],
            ["Cache", "Better cache locality", "Worse cache locality"],
            ["Extra Space", "None", "Extra pointer per node"],
            ["Implementation", "Simpler", "Slightly complex"]
        ]
    },
    {
        "type": "text",
        "value": "Time Complexity: All operations (push, pop, peek) are O(1) for both implementations."
    }
]

find_and_update_topic(data['modules'], "Java Collections Framework", "Stack Implementation", stack_impl_content)

# ============================================================
# 5. UPDATE Queue & PriorityQueue with more context
# ============================================================
queue_content = [
    {
        "type": "text",
        "value": "Queue is a FIFO (First In, First Out) data structure. PriorityQueue is a special queue where elements are ordered by priority (natural ordering or custom Comparator)."
    },
    {
        "type": "text",
        "value": "Queue Interface Methods:"
    },
    {
        "type": "table",
        "headers": ["Operation", "Throws Exception", "Returns Special Value"],
        "rows": [
            ["Insert", "add(e) - throws if full", "offer(e) - returns false"],
            ["Remove", "remove() - throws if empty", "poll() - returns null"],
            ["Examine", "element() - throws if empty", "peek() - returns null"]
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Regular Queue using LinkedList\nQueue<String> queue = new LinkedList<>();\nqueue.offer(\"First\");   // Add to end\nqueue.offer(\"Second\");\nqueue.offer(\"Third\");\n\nSystem.out.println(queue.peek());  // \"First\" (view front)\nSystem.out.println(queue.poll());  // \"First\" (remove front)\nSystem.out.println(queue.poll());  // \"Second\"\n// Queue now: [\"Third\"]"
    },
    {
        "type": "text",
        "value": "PriorityQueue - Elements Ordered by Priority"
    },
    {
        "type": "text",
        "value": "PriorityQueue uses a binary heap internally. The head of the queue is always the smallest element (min-heap by default)."
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Min-Heap (default) - smallest element first\nPriorityQueue<Integer> minHeap = new PriorityQueue<>();\nminHeap.offer(30);\nminHeap.offer(10);\nminHeap.offer(20);\n\nSystem.out.println(minHeap.poll());  // 10 (smallest)\nSystem.out.println(minHeap.poll());  // 20\nSystem.out.println(minHeap.poll());  // 30\n\n// Max-Heap - largest element first\nPriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());\n// OR: new PriorityQueue<>((a, b) -> b - a);\nmaxHeap.offer(30);\nmaxHeap.offer(10);\nmaxHeap.offer(20);\n\nSystem.out.println(maxHeap.poll());  // 30 (largest)\nSystem.out.println(maxHeap.poll());  // 20\nSystem.out.println(maxHeap.poll());  // 10"
    },
    {
        "type": "text",
        "value": "PriorityQueue with Custom Objects:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "class Task {\n    String name;\n    int priority;  // Lower number = higher priority\n    \n    Task(String name, int priority) {\n        this.name = name;\n        this.priority = priority;\n    }\n    \n    @Override\n    public String toString() {\n        return name + \"(P\" + priority + \")\";\n    }\n}\n\n// Using Comparator\nPriorityQueue<Task> taskQueue = new PriorityQueue<>(\n    (t1, t2) -> t1.priority - t2.priority  // Lower priority number = higher priority\n);\n\ntaskQueue.offer(new Task(\"Low priority task\", 3));\ntaskQueue.offer(new Task(\"High priority task\", 1));\ntaskQueue.offer(new Task(\"Medium priority task\", 2));\n\nwhile (!taskQueue.isEmpty()) {\n    System.out.println(taskQueue.poll());\n}\n// Output:\n// High priority task(P1)\n// Medium priority task(P2)\n// Low priority task(P3)"
    },
    {
        "type": "text",
        "value": "Real-World Use Cases:"
    },
    {
        "type": "list",
        "items": [
            "Task Scheduling: OS process scheduler (priority-based)",
            "Dijkstra's Algorithm: Finding shortest path in graphs",
            "Huffman Coding: Building optimal prefix codes",
            "Event-Driven Simulation: Processing events by time",
            "Load Balancing: Assigning tasks to least loaded server",
            "K Largest/Smallest: Finding top K elements efficiently"
        ]
    },
    {
        "type": "text",
        "value": "Finding K Largest Elements:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Find K largest elements in array\npublic int[] findKLargest(int[] nums, int k) {\n    // Use min-heap of size k\n    PriorityQueue<Integer> minHeap = new PriorityQueue<>();\n    \n    for (int num : nums) {\n        minHeap.offer(num);\n        if (minHeap.size() > k) {\n            minHeap.poll();  // Remove smallest\n        }\n    }\n    \n    // Heap now contains k largest elements\n    int[] result = new int[k];\n    for (int i = 0; i < k; i++) {\n        result[i] = minHeap.poll();\n    }\n    return result;\n}\n\n// Time: O(n log k), Space: O(k)"
    },
    {
        "type": "text",
        "value": "Time Complexity:"
    },
    {
        "type": "table",
        "headers": ["Operation", "Time Complexity"],
        "rows": [
            ["offer() / add()", "O(log n)"],
            ["poll() / remove()", "O(log n)"],
            ["peek() / element()", "O(1)"],
            ["contains()", "O(n)"],
            ["remove(Object)", "O(n)"]
        ]
    },
    {
        "type": "text",
        "value": "Important Notes: PriorityQueue is NOT thread-safe (use PriorityBlockingQueue for concurrent access). It does NOT allow null elements. Iteration order is NOT guaranteed to be in priority order - only poll() guarantees order."
    }
]

find_and_update_topic(data['modules'], "Java Collections Framework", "Queue & PriorityQueue", queue_content)

# ============================================================
# 6. UPDATE Race Conditions with AtomicInteger
# ============================================================
race_condition_content = [
    {
        "type": "text",
        "value": "A race condition occurs when multiple threads access shared data simultaneously, and the outcome depends on the timing of thread execution. This leads to unpredictable and incorrect results."
    },
    {
        "type": "text",
        "value": "❌ Problem: Race Condition with Regular int"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class RaceConditionDemo {\n    private int counter = 0;  // Shared variable\n    \n    public void increment() {\n        counter++;  // NOT atomic! Actually 3 operations:\n                    // 1. Read counter\n                    // 2. Add 1\n                    // 3. Write back\n    }\n    \n    public static void main(String[] args) throws InterruptedException {\n        RaceConditionDemo demo = new RaceConditionDemo();\n        \n        // Create 1000 threads, each incrementing 1000 times\n        Thread[] threads = new Thread[1000];\n        for (int i = 0; i < 1000; i++) {\n            threads[i] = new Thread(() -> {\n                for (int j = 0; j < 1000; j++) {\n                    demo.increment();\n                }\n            });\n            threads[i].start();\n        }\n        \n        // Wait for all threads\n        for (Thread t : threads) {\n            t.join();\n        }\n        \n        System.out.println(\"Expected: 1000000\");\n        System.out.println(\"Actual: \" + demo.counter);  // Random number < 1000000!\n        // Example outputs: 987234, 991456, 978123 (never 1000000)\n    }\n}"
    },
    {
        "type": "text",
        "value": "Why does this happen?"
    },
    {
        "type": "code",
        "language": "text",
        "value": "Thread A                    Thread B\n────────                    ────────\nRead counter (0)            \n                            Read counter (0)  ← Both read 0!\nAdd 1 → 1                   \n                            Add 1 → 1\nWrite 1                     \n                            Write 1           ← Overwrites with same value!\n\nResult: counter = 1 (should be 2)\nTwo increments, but only counted once!"
    },
    {
        "type": "text",
        "value": "✅ Solution 1: AtomicInteger (Recommended)"
    },
    {
        "type": "code",
        "language": "java",
        "value": "import java.util.concurrent.atomic.AtomicInteger;\n\npublic class AtomicSolution {\n    // AtomicInteger provides thread-safe operations\n    private AtomicInteger counter = new AtomicInteger(0);\n    \n    public void increment() {\n        counter.incrementAndGet();  // Atomic operation!\n        // Internally uses CAS (Compare-And-Swap)\n    }\n    \n    public int getCount() {\n        return counter.get();\n    }\n    \n    public static void main(String[] args) throws InterruptedException {\n        AtomicSolution demo = new AtomicSolution();\n        \n        Thread[] threads = new Thread[1000];\n        for (int i = 0; i < 1000; i++) {\n            threads[i] = new Thread(() -> {\n                for (int j = 0; j < 1000; j++) {\n                    demo.increment();\n                }\n            });\n            threads[i].start();\n        }\n        \n        for (Thread t : threads) {\n            t.join();\n        }\n        \n        System.out.println(\"Expected: 1000000\");\n        System.out.println(\"Actual: \" + demo.getCount());  // Always 1000000! ✓\n    }\n}"
    },
    {
        "type": "text",
        "value": "AtomicInteger Common Methods:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "AtomicInteger atomic = new AtomicInteger(0);\n\n// Basic operations\natomic.get();                    // Read value\natomic.set(10);                  // Set value\natomic.incrementAndGet();        // ++value (returns new value)\natomic.getAndIncrement();        // value++ (returns old value)\natomic.decrementAndGet();        // --value\natomic.getAndDecrement();        // value--\natomic.addAndGet(5);             // value += 5 (returns new)\natomic.getAndAdd(5);             // value += 5 (returns old)\n\n// Compare-And-Swap (CAS)\natomic.compareAndSet(10, 20);    // If value==10, set to 20, return true\n                                  // If value!=10, do nothing, return false\n\n// Update with function\natomic.updateAndGet(x -> x * 2); // Double the value atomically\natomic.accumulateAndGet(5, (x, y) -> x + y);  // Add 5 atomically"
    },
    {
        "type": "text",
        "value": "✅ Solution 2: synchronized Keyword"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class SynchronizedSolution {\n    private int counter = 0;\n    \n    // synchronized ensures only one thread executes at a time\n    public synchronized void increment() {\n        counter++;  // Now safe!\n    }\n    \n    public synchronized int getCount() {\n        return counter;\n    }\n}\n\n// Or using synchronized block\npublic class SyncBlockSolution {\n    private int counter = 0;\n    private final Object lock = new Object();\n    \n    public void increment() {\n        synchronized (lock) {\n            counter++;\n        }\n    }\n}"
    },
    {
        "type": "text",
        "value": "When to Use Which?"
    },
    {
        "type": "table",
        "headers": ["Approach", "Use When", "Performance"],
        "rows": [
            ["AtomicInteger", "Simple counter/flag operations", "Best (lock-free, uses CAS)"],
            ["synchronized", "Multiple operations need to be atomic together", "Good (acquires lock)"],
            ["ReentrantLock", "Need tryLock, timeout, or fairness", "Good (more flexible)"],
            ["volatile", "Only need visibility, not atomicity", "Best (no locking)"]
        ]
    },
    {
        "type": "text",
        "value": "Other Atomic Classes:"
    },
    {
        "type": "list",
        "items": [
            "AtomicLong - for long values",
            "AtomicBoolean - for boolean flags",
            "AtomicReference<T> - for object references",
            "AtomicIntegerArray - for int arrays",
            "LongAdder - better for high contention counters (Java 8+)"
        ]
    }
]

find_and_update_topic(data['modules'], "Multithreading & Concurrency", "Race Conditions", race_condition_content)

# ============================================================
# 7. ADD Common SQL Interview Queries
# ============================================================
sql_queries_topic = {
    "title": "Common SQL Interview Queries",
    "content": [
        {
            "type": "text",
            "value": "These are frequently asked SQL queries in technical interviews. Practice these patterns to master SQL."
        },
        {
            "type": "text",
            "value": "1. Second Highest Salary"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Method 1: Using LIMIT and OFFSET\nSELECT DISTINCT salary \nFROM employees \nORDER BY salary DESC \nLIMIT 1 OFFSET 1;\n\n-- Method 2: Using subquery\nSELECT MAX(salary) \nFROM employees \nWHERE salary < (SELECT MAX(salary) FROM employees);\n\n-- Method 3: Using DENSE_RANK (handles duplicates)\nSELECT salary FROM (\n    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) as rank\n    FROM employees\n) ranked\nWHERE rank = 2;"
        },
        {
            "type": "text",
            "value": "2. Nth Highest Salary"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Generic solution for Nth highest\nSELECT salary FROM (\n    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) as rank\n    FROM employees\n) ranked\nWHERE rank = N;  -- Replace N with desired rank\n\n-- Using LIMIT OFFSET (N = 3 for 3rd highest)\nSELECT DISTINCT salary \nFROM employees \nORDER BY salary DESC \nLIMIT 1 OFFSET 2;  -- OFFSET = N-1"
        },
        {
            "type": "text",
            "value": "3. Find Duplicate Records"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Find duplicate emails\nSELECT email, COUNT(*) as count\nFROM users\nGROUP BY email\nHAVING COUNT(*) > 1;\n\n-- Find all rows with duplicate emails\nSELECT * FROM users\nWHERE email IN (\n    SELECT email FROM users\n    GROUP BY email\n    HAVING COUNT(*) > 1\n);\n\n-- Delete duplicates (keep one)\nDELETE e1 FROM employees e1\nINNER JOIN employees e2\nWHERE e1.id > e2.id AND e1.email = e2.email;"
        },
        {
            "type": "text",
            "value": "4. Employees Earning More Than Their Manager"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Self join\nSELECT e.name AS Employee\nFROM employees e\nJOIN employees m ON e.manager_id = m.id\nWHERE e.salary > m.salary;\n\n-- Using subquery\nSELECT name FROM employees e\nWHERE salary > (\n    SELECT salary FROM employees WHERE id = e.manager_id\n);"
        },
        {
            "type": "text",
            "value": "5. Department with Highest Average Salary"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "SELECT d.name, AVG(e.salary) as avg_salary\nFROM departments d\nJOIN employees e ON d.id = e.dept_id\nGROUP BY d.id, d.name\nORDER BY avg_salary DESC\nLIMIT 1;\n\n-- All departments with their average (for comparison)\nSELECT d.name, \n       ROUND(AVG(e.salary), 2) as avg_salary,\n       COUNT(e.id) as employee_count\nFROM departments d\nLEFT JOIN employees e ON d.id = e.dept_id\nGROUP BY d.id, d.name\nORDER BY avg_salary DESC;"
        },
        {
            "type": "text",
            "value": "6. Consecutive Days Login (Gaps and Islands)"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Find users who logged in for 3+ consecutive days\nWITH login_groups AS (\n    SELECT user_id, login_date,\n           login_date - INTERVAL ROW_NUMBER() OVER (\n               PARTITION BY user_id ORDER BY login_date\n           ) DAY as grp\n    FROM logins\n)\nSELECT user_id, MIN(login_date) as start_date, \n       MAX(login_date) as end_date,\n       COUNT(*) as consecutive_days\nFROM login_groups\nGROUP BY user_id, grp\nHAVING COUNT(*) >= 3;"
        },
        {
            "type": "text",
            "value": "7. Running Total / Cumulative Sum"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Running total of sales by date\nSELECT \n    order_date,\n    amount,\n    SUM(amount) OVER (ORDER BY order_date) as running_total\nFROM orders;\n\n-- Running total per customer\nSELECT \n    customer_id,\n    order_date,\n    amount,\n    SUM(amount) OVER (\n        PARTITION BY customer_id \n        ORDER BY order_date\n    ) as customer_running_total\nFROM orders;"
        },
        {
            "type": "text",
            "value": "8. Top N per Group"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Top 3 highest paid employees per department\nSELECT * FROM (\n    SELECT \n        e.*,\n        d.name as dept_name,\n        ROW_NUMBER() OVER (\n            PARTITION BY e.dept_id \n            ORDER BY e.salary DESC\n        ) as rank\n    FROM employees e\n    JOIN departments d ON e.dept_id = d.id\n) ranked\nWHERE rank <= 3;"
        },
        {
            "type": "text",
            "value": "9. Year-over-Year Comparison"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Compare this year vs last year sales\nSELECT \n    YEAR(order_date) as year,\n    SUM(amount) as total_sales,\n    LAG(SUM(amount)) OVER (ORDER BY YEAR(order_date)) as prev_year_sales,\n    ROUND(\n        (SUM(amount) - LAG(SUM(amount)) OVER (ORDER BY YEAR(order_date))) \n        / LAG(SUM(amount)) OVER (ORDER BY YEAR(order_date)) * 100, \n        2\n    ) as growth_percent\nFROM orders\nGROUP BY YEAR(order_date);"
        },
        {
            "type": "text",
            "value": "10. Pivot Table (Rows to Columns)"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Convert rows to columns (sales by month)\nSELECT \n    product_name,\n    SUM(CASE WHEN MONTH(order_date) = 1 THEN amount ELSE 0 END) as Jan,\n    SUM(CASE WHEN MONTH(order_date) = 2 THEN amount ELSE 0 END) as Feb,\n    SUM(CASE WHEN MONTH(order_date) = 3 THEN amount ELSE 0 END) as Mar,\n    SUM(CASE WHEN MONTH(order_date) = 4 THEN amount ELSE 0 END) as Apr\nFROM orders o\nJOIN products p ON o.product_id = p.id\nGROUP BY product_name;"
        },
        {
            "type": "text",
            "value": "11. Find Missing Numbers in Sequence"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Find missing IDs in sequence\nSELECT a.id + 1 as missing_id\nFROM orders a\nLEFT JOIN orders b ON a.id + 1 = b.id\nWHERE b.id IS NULL\nAND a.id < (SELECT MAX(id) FROM orders);"
        },
        {
            "type": "text",
            "value": "12. Customers Who Never Ordered"
        },
        {
            "type": "code",
            "language": "sql",
            "value": "-- Using LEFT JOIN\nSELECT c.name\nFROM customers c\nLEFT JOIN orders o ON c.id = o.customer_id\nWHERE o.id IS NULL;\n\n-- Using NOT EXISTS\nSELECT name FROM customers c\nWHERE NOT EXISTS (\n    SELECT 1 FROM orders WHERE customer_id = c.id\n);\n\n-- Using NOT IN\nSELECT name FROM customers\nWHERE id NOT IN (SELECT DISTINCT customer_id FROM orders);"
        }
    ]
}

add_topic_to_module(data['modules'], "SQL & Databases", sql_queries_topic)

# ============================================================
# 8. UPDATE Singleton Pattern with Double-Checked Locking
# ============================================================
singleton_content = [
    {
        "type": "text",
        "value": "The Singleton pattern ensures a class has only one instance and provides a global point of access to it. It's commonly used for database connections, configuration managers, and logging."
    },
    {
        "type": "text",
        "value": "When to Use Singleton:"
    },
    {
        "type": "list",
        "items": [
            "Database Connection Pool - One pool shared across application",
            "Configuration Manager - Single source of truth for settings",
            "Logger - One logger instance for consistent logging",
            "Cache Manager - Shared cache across modules",
            "Thread Pool - Reuse threads efficiently",
            "Hardware Interface Access - Single point for printer, device access"
        ]
    },
    {
        "type": "text",
        "value": "1. Eager Initialization (Thread-Safe, Simple)"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class EagerSingleton {\n    // Instance created at class loading time\n    private static final EagerSingleton INSTANCE = new EagerSingleton();\n    \n    private EagerSingleton() {\n        // Private constructor prevents external instantiation\n    }\n    \n    public static EagerSingleton getInstance() {\n        return INSTANCE;\n    }\n}\n\n// Pros: Thread-safe, simple\n// Cons: Instance created even if never used (memory waste)"
    },
    {
        "type": "text",
        "value": "2. Lazy Initialization (Not Thread-Safe)"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class LazySingleton {\n    private static LazySingleton instance;\n    \n    private LazySingleton() {}\n    \n    public static LazySingleton getInstance() {\n        if (instance == null) {  // NOT thread-safe!\n            instance = new LazySingleton();\n        }\n        return instance;\n    }\n}\n\n// Problem: Two threads can both see instance == null\n// and create two instances!"
    },
    {
        "type": "text",
        "value": "3. Double-Checked Locking (Thread-Safe, Lazy) ⭐ INTERVIEW FAVORITE"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class DoubleCheckedSingleton {\n    // volatile prevents instruction reordering\n    private static volatile DoubleCheckedSingleton instance;\n    \n    private DoubleCheckedSingleton() {\n        // Prevent reflection attack\n        if (instance != null) {\n            throw new RuntimeException(\"Use getInstance()\");\n        }\n    }\n    \n    public static DoubleCheckedSingleton getInstance() {\n        if (instance == null) {              // First check (no locking)\n            synchronized (DoubleCheckedSingleton.class) {\n                if (instance == null) {      // Second check (with lock)\n                    instance = new DoubleCheckedSingleton();\n                }\n            }\n        }\n        return instance;\n    }\n}\n\n// Why double check?\n// - First check: Avoid synchronization overhead after instance is created\n// - Second check: Ensure only one thread creates instance\n// - volatile: Prevents partial object publication"
    },
    {
        "type": "text",
        "value": "Why is volatile necessary?"
    },
    {
        "type": "code",
        "language": "text",
        "value": "Without volatile, JVM might reorder instructions:\n\ninstance = new Singleton();\n\nActually does 3 things:\n1. Allocate memory\n2. Call constructor (initialize fields)\n3. Assign reference to instance\n\nJVM might reorder to: 1 → 3 → 2\n\nThread A                          Thread B\n────────                          ────────\nAllocate memory                   \nAssign to instance (not null!)    \n                                  Check: instance != null ✓\n                                  Return instance (not initialized!)\nCall constructor                  \n\nThread B gets partially constructed object! 💥\n\nvolatile prevents this reordering."
    },
    {
        "type": "text",
        "value": "4. Bill Pugh Singleton (Best Practice)"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class BillPughSingleton {\n    \n    private BillPughSingleton() {}\n    \n    // Inner static class - not loaded until getInstance() called\n    private static class SingletonHelper {\n        private static final BillPughSingleton INSTANCE = new BillPughSingleton();\n    }\n    \n    public static BillPughSingleton getInstance() {\n        return SingletonHelper.INSTANCE;\n    }\n}\n\n// Pros:\n// - Lazy initialization (inner class loaded only when needed)\n// - Thread-safe (class loading is thread-safe by JVM)\n// - No synchronization overhead\n// - Simple and clean"
    },
    {
        "type": "text",
        "value": "5. Enum Singleton (Most Robust)"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public enum EnumSingleton {\n    INSTANCE;\n    \n    private int value;\n    \n    public int getValue() {\n        return value;\n    }\n    \n    public void setValue(int value) {\n        this.value = value;\n    }\n    \n    public void doSomething() {\n        System.out.println(\"Singleton method\");\n    }\n}\n\n// Usage\nEnumSingleton.INSTANCE.setValue(10);\nEnumSingleton.INSTANCE.doSomething();\n\n// Pros:\n// - Thread-safe by default\n// - Serialization-safe (enum handles it)\n// - Reflection-safe (can't create enum via reflection)\n// - Recommended by Joshua Bloch (Effective Java)"
    },
    {
        "type": "text",
        "value": "Comparison of Singleton Approaches:"
    },
    {
        "type": "table",
        "headers": ["Approach", "Thread-Safe", "Lazy", "Serialization-Safe", "Reflection-Safe"],
        "rows": [
            ["Eager", "✓", "✗", "✗", "✗"],
            ["Lazy (no sync)", "✗", "✓", "✗", "✗"],
            ["Double-Checked", "✓", "✓", "✗", "✗"],
            ["Bill Pugh", "✓", "✓", "✗", "✗"],
            ["Enum", "✓", "✓", "✓", "✓"]
        ]
    },
    {
        "type": "text",
        "value": "Real-World Example: Database Connection Pool"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class ConnectionPool {\n    private static volatile ConnectionPool instance;\n    private List<Connection> pool;\n    private int poolSize = 10;\n    \n    private ConnectionPool() {\n        pool = new ArrayList<>();\n        for (int i = 0; i < poolSize; i++) {\n            pool.add(createConnection());\n        }\n    }\n    \n    public static ConnectionPool getInstance() {\n        if (instance == null) {\n            synchronized (ConnectionPool.class) {\n                if (instance == null) {\n                    instance = new ConnectionPool();\n                }\n            }\n        }\n        return instance;\n    }\n    \n    public synchronized Connection getConnection() {\n        if (pool.isEmpty()) {\n            throw new RuntimeException(\"No available connections\");\n        }\n        return pool.remove(pool.size() - 1);\n    }\n    \n    public synchronized void releaseConnection(Connection conn) {\n        pool.add(conn);\n    }\n}"
    }
]

find_and_update_topic(data['modules'], "Design Patterns", "Singleton Pattern", singleton_content)

# ============================================================
# 9. UPDATE Factory Pattern with When to Use
# ============================================================
factory_content = [
    {
        "type": "text",
        "value": "The Factory Pattern provides an interface for creating objects without specifying their exact class. The creation logic is encapsulated in a factory method."
    },
    {
        "type": "text",
        "value": "When to Use Factory Pattern:"
    },
    {
        "type": "list",
        "items": [
            "Object creation logic is complex or involves multiple steps",
            "You want to decouple client code from concrete classes",
            "You need to create different types based on input/configuration",
            "You want centralized creation logic for easier maintenance",
            "Real examples: Document creation (PDF, Word, Excel), Payment processing (Credit Card, PayPal, UPI), Notification sending (Email, SMS, Push)"
        ]
    },
    {
        "type": "text",
        "value": "Simple Factory Pattern:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Product interface\ninterface Notification {\n    void send(String message);\n}\n\n// Concrete products\nclass EmailNotification implements Notification {\n    @Override\n    public void send(String message) {\n        System.out.println(\"Sending Email: \" + message);\n    }\n}\n\nclass SMSNotification implements Notification {\n    @Override\n    public void send(String message) {\n        System.out.println(\"Sending SMS: \" + message);\n    }\n}\n\nclass PushNotification implements Notification {\n    @Override\n    public void send(String message) {\n        System.out.println(\"Sending Push: \" + message);\n    }\n}\n\n// Factory class\nclass NotificationFactory {\n    public static Notification createNotification(String type) {\n        return switch (type.toUpperCase()) {\n            case \"EMAIL\" -> new EmailNotification();\n            case \"SMS\" -> new SMSNotification();\n            case \"PUSH\" -> new PushNotification();\n            default -> throw new IllegalArgumentException(\"Unknown type: \" + type);\n        };\n    }\n}\n\n// Usage\nNotification notification = NotificationFactory.createNotification(\"EMAIL\");\nnotification.send(\"Hello!\");  // Sending Email: Hello!"
    },
    {
        "type": "text",
        "value": "Factory Method Pattern (More Flexible):"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Abstract creator\nabstract class DocumentCreator {\n    // Factory method - subclasses decide what to create\n    public abstract Document createDocument();\n    \n    // Template method using the factory method\n    public void processDocument() {\n        Document doc = createDocument();\n        doc.open();\n        doc.edit();\n        doc.save();\n    }\n}\n\n// Concrete creators\nclass PDFCreator extends DocumentCreator {\n    @Override\n    public Document createDocument() {\n        return new PDFDocument();\n    }\n}\n\nclass WordCreator extends DocumentCreator {\n    @Override\n    public Document createDocument() {\n        return new WordDocument();\n    }\n}\n\n// Usage\nDocumentCreator creator = new PDFCreator();\ncreator.processDocument();  // Creates and processes PDF"
    },
    {
        "type": "text",
        "value": "Real-World Example: Payment Gateway"
    },
    {
        "type": "code",
        "language": "java",
        "value": "interface PaymentProcessor {\n    void processPayment(double amount);\n    boolean refund(String transactionId);\n}\n\nclass CreditCardProcessor implements PaymentProcessor {\n    @Override\n    public void processPayment(double amount) {\n        System.out.println(\"Processing credit card payment: $\" + amount);\n        // Connect to card network, validate, charge\n    }\n    \n    @Override\n    public boolean refund(String transactionId) {\n        System.out.println(\"Refunding credit card: \" + transactionId);\n        return true;\n    }\n}\n\nclass UPIProcessor implements PaymentProcessor {\n    @Override\n    public void processPayment(double amount) {\n        System.out.println(\"Processing UPI payment: ₹\" + amount);\n        // Generate QR, wait for confirmation\n    }\n    \n    @Override\n    public boolean refund(String transactionId) {\n        System.out.println(\"Refunding UPI: \" + transactionId);\n        return true;\n    }\n}\n\nclass PaymentFactory {\n    public static PaymentProcessor getProcessor(String method) {\n        return switch (method) {\n            case \"CREDIT_CARD\" -> new CreditCardProcessor();\n            case \"UPI\" -> new UPIProcessor();\n            case \"PAYPAL\" -> new PayPalProcessor();\n            default -> throw new IllegalArgumentException(\"Unknown: \" + method);\n        };\n    }\n}\n\n// In your service\n@Service\npublic class PaymentService {\n    public void pay(String method, double amount) {\n        PaymentProcessor processor = PaymentFactory.getProcessor(method);\n        processor.processPayment(amount);\n    }\n}"
    }
]

find_and_update_topic(data['modules'], "Design Patterns", "Factory Pattern", factory_content)

# ============================================================
# 10. UPDATE Other Design Patterns with When to Use
# ============================================================

# Adapter Pattern
adapter_content = [
    {
        "type": "text",
        "value": "The Adapter Pattern allows incompatible interfaces to work together. It acts as a bridge between two incompatible interfaces."
    },
    {
        "type": "text",
        "value": "When to Use Adapter Pattern:"
    },
    {
        "type": "list",
        "items": [
            "Integrating with legacy code that has different interface",
            "Using third-party libraries with incompatible APIs",
            "Making existing classes work with new systems",
            "Real examples: Java's Arrays.asList() adapts array to List, InputStreamReader adapts byte stream to character stream, JDBC drivers adapt different databases to common interface"
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Existing interface your code uses\ninterface MediaPlayer {\n    void play(String filename);\n}\n\n// Legacy/third-party interface (incompatible)\ninterface AdvancedMediaPlayer {\n    void playVlc(String filename);\n    void playMp4(String filename);\n}\n\nclass VlcPlayer implements AdvancedMediaPlayer {\n    public void playVlc(String filename) {\n        System.out.println(\"Playing VLC: \" + filename);\n    }\n    public void playMp4(String filename) { /* not supported */ }\n}\n\n// Adapter - makes AdvancedMediaPlayer work as MediaPlayer\nclass MediaAdapter implements MediaPlayer {\n    private AdvancedMediaPlayer advancedPlayer;\n    \n    public MediaAdapter(String audioType) {\n        if (audioType.equals(\"vlc\")) {\n            advancedPlayer = new VlcPlayer();\n        } else if (audioType.equals(\"mp4\")) {\n            advancedPlayer = new Mp4Player();\n        }\n    }\n    \n    @Override\n    public void play(String filename) {\n        String type = filename.substring(filename.lastIndexOf('.') + 1);\n        if (type.equals(\"vlc\")) {\n            advancedPlayer.playVlc(filename);\n        } else if (type.equals(\"mp4\")) {\n            advancedPlayer.playMp4(filename);\n        }\n    }\n}\n\n// Usage - client code only knows MediaPlayer\nMediaPlayer player = new MediaAdapter(\"vlc\");\nplayer.play(\"movie.vlc\");  // Works!"
    },
    {
        "type": "text",
        "value": "Real-World Example: Payment Gateway Integration"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Your standard interface\ninterface PaymentGateway {\n    boolean charge(String cardNumber, double amount);\n}\n\n// Third-party Stripe SDK (different interface)\nclass StripeAPI {\n    public StripeCharge createCharge(StripeCardToken token, long amountInCents) {\n        // Stripe-specific implementation\n        return new StripeCharge();\n    }\n}\n\n// Adapter for Stripe\nclass StripeAdapter implements PaymentGateway {\n    private StripeAPI stripe = new StripeAPI();\n    \n    @Override\n    public boolean charge(String cardNumber, double amount) {\n        // Convert to Stripe's expected format\n        StripeCardToken token = stripe.createToken(cardNumber);\n        long cents = (long) (amount * 100);\n        StripeCharge charge = stripe.createCharge(token, cents);\n        return charge.isSuccessful();\n    }\n}\n\n// Your code uses standard interface\nPaymentGateway gateway = new StripeAdapter();\ngateway.charge(\"4242...\", 99.99);"
    }
]

find_and_update_topic(data['modules'], "Design Patterns", "Adapter Pattern", adapter_content)

# Strategy Pattern
strategy_content = [
    {
        "type": "text",
        "value": "The Strategy Pattern defines a family of algorithms, encapsulates each one, and makes them interchangeable. It lets the algorithm vary independently from clients that use it."
    },
    {
        "type": "text",
        "value": "When to Use Strategy Pattern:"
    },
    {
        "type": "list",
        "items": [
            "Multiple algorithms for same task (sorting, compression, validation)",
            "Need to switch algorithms at runtime",
            "Want to avoid multiple if-else/switch for behavior selection",
            "Real examples: Payment methods (Credit Card, PayPal, UPI), Sorting algorithms, Compression algorithms (ZIP, RAR, GZIP), Discount calculations, Route finding (fastest, shortest, cheapest)"
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Strategy interface\ninterface PricingStrategy {\n    double calculatePrice(double basePrice);\n}\n\n// Concrete strategies\nclass RegularPricing implements PricingStrategy {\n    @Override\n    public double calculatePrice(double basePrice) {\n        return basePrice;  // No discount\n    }\n}\n\nclass PremiumPricing implements PricingStrategy {\n    @Override\n    public double calculatePrice(double basePrice) {\n        return basePrice * 0.8;  // 20% discount\n    }\n}\n\nclass SalePricing implements PricingStrategy {\n    private double discountPercent;\n    \n    public SalePricing(double discountPercent) {\n        this.discountPercent = discountPercent;\n    }\n    \n    @Override\n    public double calculatePrice(double basePrice) {\n        return basePrice * (1 - discountPercent / 100);\n    }\n}\n\n// Context class\nclass ShoppingCart {\n    private PricingStrategy pricingStrategy;\n    private List<Item> items = new ArrayList<>();\n    \n    public void setPricingStrategy(PricingStrategy strategy) {\n        this.pricingStrategy = strategy;\n    }\n    \n    public double calculateTotal() {\n        double total = items.stream()\n            .mapToDouble(Item::getPrice)\n            .sum();\n        return pricingStrategy.calculatePrice(total);\n    }\n}\n\n// Usage - can switch strategies at runtime\nShoppingCart cart = new ShoppingCart();\ncart.addItem(new Item(\"Laptop\", 1000));\n\ncart.setPricingStrategy(new RegularPricing());\nSystem.out.println(cart.calculateTotal());  // 1000\n\ncart.setPricingStrategy(new PremiumPricing());\nSystem.out.println(cart.calculateTotal());  // 800\n\ncart.setPricingStrategy(new SalePricing(30));\nSystem.out.println(cart.calculateTotal());  // 700"
    }
]

find_and_update_topic(data['modules'], "Design Patterns", "Strategy Pattern", strategy_content)

# Facade Pattern
facade_content = [
    {
        "type": "text",
        "value": "The Facade Pattern provides a simplified interface to a complex subsystem. It hides the complexity and provides a single entry point."
    },
    {
        "type": "text",
        "value": "When to Use Facade Pattern:"
    },
    {
        "type": "list",
        "items": [
            "Simplify complex library/framework usage",
            "Provide unified interface to multiple subsystems",
            "Decouple client code from implementation details",
            "Real examples: JDBC (hides database complexity), SLF4J (hides logging framework), Spring's JdbcTemplate, Computer startup (power button hides CPU, RAM, HDD initialization)"
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Complex subsystem classes\nclass CPU {\n    public void freeze() { System.out.println(\"CPU freezing\"); }\n    public void jump(long position) { System.out.println(\"CPU jumping to \" + position); }\n    public void execute() { System.out.println(\"CPU executing\"); }\n}\n\nclass Memory {\n    public void load(long position, byte[] data) {\n        System.out.println(\"Loading data to memory at \" + position);\n    }\n}\n\nclass HardDrive {\n    public byte[] read(long lba, int size) {\n        System.out.println(\"Reading from hard drive\");\n        return new byte[size];\n    }\n}\n\n// Facade - simplifies computer startup\nclass ComputerFacade {\n    private CPU cpu;\n    private Memory memory;\n    private HardDrive hardDrive;\n    \n    public ComputerFacade() {\n        this.cpu = new CPU();\n        this.memory = new Memory();\n        this.hardDrive = new HardDrive();\n    }\n    \n    // Simple interface - hides all complexity\n    public void start() {\n        cpu.freeze();\n        memory.load(0, hardDrive.read(0, 1024));\n        cpu.jump(0);\n        cpu.execute();\n        System.out.println(\"Computer started!\");\n    }\n}\n\n// Usage - client doesn't need to know about CPU, Memory, HardDrive\nComputerFacade computer = new ComputerFacade();\ncomputer.start();  // One simple call!"
    },
    {
        "type": "text",
        "value": "Real-World Example: Order Processing Facade"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Complex subsystems\nclass InventoryService {\n    public boolean checkStock(String productId) { return true; }\n    public void reduceStock(String productId, int qty) { }\n}\n\nclass PaymentService {\n    public boolean processPayment(String cardNumber, double amount) { return true; }\n}\n\nclass ShippingService {\n    public String createShipment(String address) { return \"SHIP123\"; }\n}\n\nclass NotificationService {\n    public void sendEmail(String email, String message) { }\n}\n\n// Facade\nclass OrderFacade {\n    private InventoryService inventory = new InventoryService();\n    private PaymentService payment = new PaymentService();\n    private ShippingService shipping = new ShippingService();\n    private NotificationService notification = new NotificationService();\n    \n    public String placeOrder(Order order) {\n        // Orchestrates all subsystems\n        if (!inventory.checkStock(order.getProductId())) {\n            throw new RuntimeException(\"Out of stock\");\n        }\n        \n        if (!payment.processPayment(order.getCardNumber(), order.getAmount())) {\n            throw new RuntimeException(\"Payment failed\");\n        }\n        \n        inventory.reduceStock(order.getProductId(), order.getQuantity());\n        String trackingId = shipping.createShipment(order.getAddress());\n        notification.sendEmail(order.getEmail(), \"Order placed! Track: \" + trackingId);\n        \n        return trackingId;\n    }\n}\n\n// Client code is simple\nOrderFacade orderFacade = new OrderFacade();\nString trackingId = orderFacade.placeOrder(order);"
    }
]

find_and_update_topic(data['modules'], "Design Patterns", "Facade Pattern", facade_content)

# Proxy Pattern
proxy_content = [
    {
        "type": "text",
        "value": "The Proxy Pattern provides a surrogate or placeholder for another object to control access to it. It adds a level of indirection."
    },
    {
        "type": "text",
        "value": "When to Use Proxy Pattern:"
    },
    {
        "type": "list",
        "items": [
            "Lazy initialization (Virtual Proxy) - defer expensive object creation",
            "Access control (Protection Proxy) - check permissions before access",
            "Logging/Caching (Smart Proxy) - add behavior without changing original",
            "Remote objects (Remote Proxy) - represent objects in different address space",
            "Real examples: Hibernate lazy loading, Spring AOP proxies, Java RMI, CDN caching, VPN"
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Subject interface\ninterface Image {\n    void display();\n}\n\n// Real subject - expensive to create\nclass RealImage implements Image {\n    private String filename;\n    \n    public RealImage(String filename) {\n        this.filename = filename;\n        loadFromDisk();  // Expensive operation\n    }\n    \n    private void loadFromDisk() {\n        System.out.println(\"Loading image: \" + filename);\n        // Simulate slow loading\n    }\n    \n    @Override\n    public void display() {\n        System.out.println(\"Displaying: \" + filename);\n    }\n}\n\n// Virtual Proxy - lazy loading\nclass ImageProxy implements Image {\n    private RealImage realImage;\n    private String filename;\n    \n    public ImageProxy(String filename) {\n        this.filename = filename;\n        // RealImage NOT created yet!\n    }\n    \n    @Override\n    public void display() {\n        if (realImage == null) {\n            realImage = new RealImage(filename);  // Created on first use\n        }\n        realImage.display();\n    }\n}\n\n// Usage\nImage image = new ImageProxy(\"large_photo.jpg\");  // Fast - no loading yet\n// ... later when actually needed ...\nimage.display();  // NOW it loads and displays"
    },
    {
        "type": "text",
        "value": "Protection Proxy Example:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "interface BankAccount {\n    void withdraw(double amount);\n    double getBalance();\n}\n\nclass RealBankAccount implements BankAccount {\n    private double balance = 10000;\n    \n    @Override\n    public void withdraw(double amount) {\n        balance -= amount;\n        System.out.println(\"Withdrawn: \" + amount);\n    }\n    \n    @Override\n    public double getBalance() {\n        return balance;\n    }\n}\n\n// Protection Proxy - adds access control\nclass BankAccountProxy implements BankAccount {\n    private RealBankAccount realAccount;\n    private String userRole;\n    \n    public BankAccountProxy(String userRole) {\n        this.realAccount = new RealBankAccount();\n        this.userRole = userRole;\n    }\n    \n    @Override\n    public void withdraw(double amount) {\n        if (!userRole.equals(\"ADMIN\") && amount > 1000) {\n            throw new SecurityException(\"Withdrawal limit exceeded!\");\n        }\n        realAccount.withdraw(amount);\n    }\n    \n    @Override\n    public double getBalance() {\n        System.out.println(\"Logging: Balance checked\");  // Added behavior\n        return realAccount.getBalance();\n    }\n}"
    }
]

find_and_update_topic(data['modules'], "Design Patterns", "Proxy Pattern", proxy_content)

# Save the updated data
with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("\n" + "="*60)
print("✅ ALL UPDATES COMPLETE!")
print("="*60)

