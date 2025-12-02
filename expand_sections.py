#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

# Function to find and expand sections
def expand_section(modules, module_name, topic_name, new_content):
    for module in modules:
        if module['category'] == module_name:
            for topic in module['topics']:
                if topic['title'] == topic_name:
                    topic['content'] = new_content
                    return True
    return False

# Expand Access Modifiers
access_modifiers_content = [
    {
        "type": "text",
        "value": "Access modifiers in Java control the visibility and accessibility of classes, methods, and variables. They are essential for implementing encapsulation and controlling how code components interact."
    },
    {
        "type": "text",
        "value": "The Four Access Modifiers:"
    },
    {
        "type": "list",
        "items": [
            "private: Accessible only within the same class",
            "default (no modifier): Accessible within the same package only",
            "protected: Accessible within same package and subclasses (even in different packages)",
            "public: Accessible from anywhere"
        ]
    },
    {
        "type": "table",
        "headers": ["Modifier", "Same Class", "Same Package", "Subclass (Different Package)", "Other Packages"],
        "rows": [
            ["public", "✔", "✔", "✔", "✔"],
            ["protected", "✔", "✔", "✔", "✘"],
            ["default", "✔", "✔", "✘", "✘"],
            ["private", "✔", "✘", "✘", "✘"]
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class AccessExample {\n    public String publicVar = \"Accessible everywhere\";\n    protected int protectedVar = 10;\n    String defaultVar = \"Package only\";  // default\n    private double privateVar = 99.9;\n    \n    public void publicMethod() {\n        // Can access all variables here\n        System.out.println(privateVar);  // OK\n    }\n    \n    private void privateMethod() {\n        System.out.println(\"Only within this class\");\n    }\n}\n\nclass Test {\n    public static void main(String[] args) {\n        AccessExample obj = new AccessExample();\n        obj.publicVar = \"Changed\";     // OK\n        obj.protectedVar = 20;         // OK (same package)\n        obj.defaultVar = \"Modified\";   // OK (same package)\n        // obj.privateVar = 100;       // ERROR - private\n        // obj.privateMethod();        // ERROR - private\n    }\n}"
    },
    {
        "type": "text",
        "value": "The super() Keyword: A special keyword used in a subclass constructor to explicitly call a constructor of its superclass. It must be the first statement in the constructor."
    },
    {
        "type": "code",
        "language": "java",
        "value": "class Animal {\n    String name;\n    \n    Animal(String name) {\n        this.name = name;\n        System.out.println(\"Animal: \" + name);\n    }\n}\n\nclass Dog extends Animal {\n    String breed;\n    \n    Dog(String name, String breed) {\n        super(name);  // Must be first - calls Animal constructor\n        this.breed = breed;\n    }\n}"
    },
    {
        "type": "text",
        "value": "Interview Tip: 'PDPP' - Private (most restrictive) → Default → Protected → Public (least restrictive)"
    }
]

expand_section(data['modules'], "Java Object Oriented Programming", "Access Modifiers", access_modifiers_content)

# Expand Generics
generics_content = [
    {
        "type": "text",
        "value": "Generics enable types (classes and interfaces) to be parameters when defining classes, interfaces, and methods. This provides stronger type checks at compile time and eliminates the need for casting."
    },
    {
        "type": "text",
        "value": "Why Use Generics?"
    },
    {
        "type": "list",
        "items": [
            "Type Safety: Catch errors at compile time instead of runtime",
            "Elimination of Casts: No need for explicit type casting",
            "Enable Generic Algorithms: Write code that works with different types",
            "Better Code Reusability: Same code works with different data types"
        ]
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Without Generics (Old way - not type safe)\nList list = new ArrayList();\nlist.add(\"Hello\");\nlist.add(100);  // No error - can add anything!\nString str = (String) list.get(0);  // Need casting\nString str2 = (String) list.get(1); // Runtime error - ClassCastException!\n\n// With Generics (Type safe)\nList<String> list2 = new ArrayList<>();\nlist2.add(\"Hello\");\n// list2.add(100);  // Compile error - type safety!\nString str3 = list2.get(0);  // No casting needed"
    },
    {
        "type": "text",
        "value": "Generic Classes:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Generic class with type parameter T\nclass Box<T> {\n    private T item;\n\n    public void set(T item) {\n        this.item = item;\n    }\n\n    public T get() {\n        return item;\n    }\n}\n\npublic class Test {\n    public static void main(String[] args) {\n        Box<String> stringBox = new Box<>();\n        stringBox.set(\"Hello\");\n        String str = stringBox.get();  // No casting\n        \n        Box<Integer> intBox = new Box<>();\n        intBox.set(42);\n        Integer num = intBox.get();\n        \n        // Box<int> box;  // ERROR - cannot use primitives, must use wrapper\n    }\n}"
    },
    {
        "type": "text",
        "value": "Generic Methods:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "public class GenericMethods {\n    // Generic method\n    public static <T> void printArray(T[] array) {\n        for (T element : array) {\n            System.out.print(element + \" \");\n        }\n        System.out.println();\n    }\n    \n    // Generic method with return type\n    public static <T> T getFirst(T[] array) {\n        return (array.length > 0) ? array[0] : null;\n    }\n    \n    // Generic method with multiple type parameters\n    public static <K, V> void printKeyValue(K key, V value) {\n        System.out.println(key + \" = \" + value);\n    }\n    \n    public static void main(String[] args) {\n        Integer[] intArray = {1, 2, 3, 4, 5};\n        String[] strArray = {\"A\", \"B\", \"C\"};\n        \n        printArray(intArray);  // 1 2 3 4 5\n        printArray(strArray);  // A B C\n        \n        Integer first = getFirst(intArray);  // 1\n        \n        printKeyValue(\"Name\", \"John\");  // Name = John\n        printKeyValue(123, 45.6);        // 123 = 45.6\n    }\n}"
    },
    {
        "type": "text",
        "value": "Bounded Type Parameters: Restrict the types that can be used as type arguments."
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Upper bound - T must be Number or its subclass\nclass NumberBox<T extends Number> {\n    private T number;\n    \n    public void set(T number) {\n        this.number = number;\n    }\n    \n    public double getDoubleValue() {\n        return number.doubleValue();  // Can call Number methods\n    }\n}\n\nNumberBox<Integer> intBox = new NumberBox<>();  // OK\nNumberBox<Double> doubleBox = new NumberBox<>();  // OK\n// NumberBox<String> strBox = new NumberBox<>();  // ERROR - String is not a Number"
    },
    {
        "type": "text",
        "value": "Wildcards in Generics:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Unbounded wildcard - any type\npublic void printList(List<?> list) {\n    for (Object obj : list) {\n        System.out.println(obj);\n    }\n}\n\n// Upper bounded wildcard - Number or subclass\npublic double sum(List<? extends Number> list) {\n    double sum = 0;\n    for (Number num : list) {\n        sum += num.doubleValue();\n    }\n    return sum;\n}\n\n// Lower bounded wildcard - Integer or superclass\npublic void addIntegers(List<? super Integer> list) {\n    list.add(1);\n    list.add(2);\n}"
    }
]

expand_section(data['modules'], "Java Advanced Concepts", "Generics", generics_content)

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("✅ Expanded Access Modifiers and Generics")
print(f"   Access Modifiers: {len(access_modifiers_content)} blocks")
print(f"   Generics: {len(generics_content)} blocks")

