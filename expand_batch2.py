#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

def expand_section(modules, module_name, topic_name, new_content):
    for module in modules:
        if module['category'] == module_name:
            for topic in module['topics']:
                if topic['title'] == topic_name:
                    old_len = len(topic['content'])
                    topic['content'] = new_content
                    print(f"✓ {topic_name}: {old_len} → {len(new_content)} blocks")
                    return True
    return False

# Expand CompletableFuture
completable_future_content = [
    {
        "type": "text",
        "value": "CompletableFuture is a powerful class in Java 8+ for asynchronous programming. It represents a future result of an asynchronous computation that may not have completed yet."
    },
    {
        "type": "text",
        "value": "Why Use CompletableFuture?"
    },
    {
        "type": "list",
        "items": [
            "Non-blocking operations: Run tasks asynchronously without blocking main thread",
            "Chainable: Combine multiple async operations in a pipeline",
            "Exception handling: Built-in error handling for async tasks",
            "Combining results: Merge results from multiple async tasks",
            "Better than Future: Provides completion callbacks, doesn't require blocking get()"
        ]
    },
    {
        "type": "text",
        "value": "Creating CompletableFuture:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// 1. Already completed future\nCompletableFuture<String> future1 = CompletableFuture.completedFuture(\"Hello\");\n\n// 2. Run async task that returns nothing (Runnable)\nCompletableFuture<Void> future2 = CompletableFuture.runAsync(() -> {\n    System.out.println(\"Running async task\");\n});\n\n// 3. Supply async task that returns value (Supplier)\nCompletableFuture<String> future3 = CompletableFuture.supplyAsync(() -> {\n    // Simulate long-running task\n    try { Thread.sleep(1000); } catch (InterruptedException e) {}\n    return \"Result from async task\";\n});\n\n// 4. With custom executor\nExecutorService executor = Executors.newFixedThreadPool(10);\nCompletableFuture<String> future4 = CompletableFuture.supplyAsync(() -> {\n    return \"Custom executor\";\n}, executor);"
    },
    {
        "type": "text",
        "value": "Chaining Operations:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "CompletableFuture.supplyAsync(() -> {\n    return \"Hello\";\n})\n.thenApply(result -> {  // Transform result (returns new value)\n    return result + \" World\";\n})\n.thenApply(result -> {\n    return result.toUpperCase();\n})\n.thenAccept(result -> {  // Consume result (returns void)\n    System.out.println(result);  // HELLO WORLD\n})\n.thenRun(() -> {  // Run action (no input, no output)\n    System.out.println(\"Completed!\");\n});"
    },
    {
        "type": "text",
        "value": "Combining Multiple Futures:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "CompletableFuture<String> future1 = CompletableFuture.supplyAsync(() -> \"Hello\");\nCompletableFuture<String> future2 = CompletableFuture.supplyAsync(() -> \"World\");\n\n// Combine two futures\nCompletableFuture<String> combined = future1.thenCombine(future2, (s1, s2) -> {\n    return s1 + \" \" + s2;  // \"Hello World\"\n});\n\n// Wait for all futures\nCompletableFuture<Void> allOf = CompletableFuture.allOf(future1, future2);\nallOf.thenRun(() -> {\n    System.out.println(\"All completed!\");\n});\n\n// Wait for any future\nCompletableFuture<Object> anyOf = CompletableFuture.anyOf(future1, future2);\nanyOf.thenAccept(result -> {\n    System.out.println(\"First completed: \" + result);\n});"
    },
    {
        "type": "text",
        "value": "Exception Handling:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "CompletableFuture.supplyAsync(() -> {\n    if (Math.random() > 0.5) {\n        throw new RuntimeException(\"Error occurred\");\n    }\n    return \"Success\";\n})\n.exceptionally(ex -> {  // Handle exception\n    return \"Fallback value\";\n})\n.thenAccept(result -> {\n    System.out.println(result);  // Either \"Success\" or \"Fallback value\"\n});\n\n// Alternative: handle both success and error\nCompletableFuture.supplyAsync(() -> \"Result\")\n.handle((result, ex) -> {\n    if (ex != null) {\n        return \"Error: \" + ex.getMessage();\n    }\n    return \"Success: \" + result;\n});"
    },
    {
        "type": "text",
        "value": "Real-World Example - Calling Multiple APIs in Parallel:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "@Service\npublic class OrderService {\n    \n    public OrderDetails getOrderDetails(String orderId) {\n        // Call 3 services in parallel\n        CompletableFuture<Order> orderFuture = \n            CompletableFuture.supplyAsync(() -> orderRepository.findById(orderId));\n        \n        CompletableFuture<User> userFuture = \n            CompletableFuture.supplyAsync(() -> userService.getUser(orderId));\n        \n        CompletableFuture<List<Product>> productsFuture = \n            CompletableFuture.supplyAsync(() -> productService.getProducts(orderId));\n        \n        // Wait for all and combine results\n        return CompletableFuture.allOf(orderFuture, userFuture, productsFuture)\n            .thenApply(v -> {\n                Order order = orderFuture.join();\n                User user = userFuture.join();\n                List<Product> products = productsFuture.join();\n                \n                return new OrderDetails(order, user, products);\n            })\n            .exceptionally(ex -> {\n                log.error(\"Error fetching order details\", ex);\n                return null;\n            })\n            .join();  // Block and wait for result\n    }\n}\n\n// Without CompletableFuture: 3 sequential calls = 300ms\n// With CompletableFuture: 3 parallel calls = 100ms"
    }
]

expand_section(data['modules'], "Java Advanced Concepts", "CompletableFuture", completable_future_content)

# Expand Spring Boot Actuator
actuator_content = [
    {
        "type": "text",
        "value": "Spring Boot Actuator provides production-ready features for monitoring and managing applications. It exposes operational information about the running application through HTTP endpoints or JMX."
    },
    {
        "type": "text",
        "value": "Key Actuator Endpoints:"
    },
    {
        "type": "table",
        "headers": ["Endpoint", "Purpose", "Example Use Case"],
        "rows": [
            ["/actuator/health", "Application health status", "Kubernetes liveness/readiness probes"],
            ["/actuator/metrics", "Application metrics", "Monitor memory, CPU, request count"],
            ["/actuator/info", "Application information", "Display version, build info"],
            ["/actuator/env", "Environment properties", "Check configuration values"],
            ["/actuator/loggers", "View/modify log levels", "Change log level at runtime"],
            ["/actuator/threaddump", "Thread dump", "Debug deadlocks, performance issues"],
            ["/actuator/heapdump", "Heap dump", "Analyze memory leaks"],
            ["/actuator/httptrace", "HTTP request traces", "Debug API calls"]
        ]
    },
    {
        "type": "text",
        "value": "Adding Actuator to Your Project:"
    },
    {
        "type": "code",
        "language": "xml",
        "value": "<!-- Add dependency in pom.xml -->\n<dependency>\n    <groupId>org.springframework.boot</groupId>\n    <artifactId>spring-boot-starter-actuator</artifactId>\n</dependency>"
    },
    {
        "type": "text",
        "value": "Configuration in application.properties:"
    },
    {
        "type": "code",
        "language": "properties",
        "value": "# Enable all endpoints\nmanagement.endpoints.web.exposure.include=*\n\n# Enable specific endpoints\nmanagement.endpoints.web.exposure.include=health,metrics,info\n\n# Exclude sensitive endpoints\nmanagement.endpoints.web.exposure.exclude=env,beans\n\n# Change base path (default is /actuator)\nmanagement.endpoints.web.base-path=/monitoring\n\n# Change port (separate from application port)\nmanagement.server.port=9090\n\n# Show detailed health information\nmanagement.endpoint.health.show-details=always"
    },
    {
        "type": "text",
        "value": "Custom Health Indicator:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "@Component\npublic class DatabaseHealthIndicator implements HealthIndicator {\n    \n    @Autowired\n    private DataSource dataSource;\n    \n    @Override\n    public Health health() {\n        try {\n            // Check database connectivity\n            Connection conn = dataSource.getConnection();\n            conn.close();\n            \n            return Health.up()\n                .withDetail(\"database\", \"Connected\")\n                .withDetail(\"timestamp\", LocalDateTime.now())\n                .build();\n        } catch (Exception e) {\n            return Health.down()\n                .withDetail(\"error\", e.getMessage())\n                .build();\n        }\n    }\n}"
    },
    {
        "type": "text",
        "value": "Custom Metrics:"
    },
    {
        "type": "code",
        "language": "java",
        "value": "@Service\npublic class OrderService {\n    private final MeterRegistry meterRegistry;\n    private final Counter orderCounter;\n    \n    public OrderService(MeterRegistry meterRegistry) {\n        this.meterRegistry = meterRegistry;\n        this.orderCounter = Counter.builder(\"orders.created\")\n            .description(\"Total orders created\")\n            .register(meterRegistry);\n    }\n    \n    public void createOrder(Order order) {\n        // Business logic\n        saveOrder(order);\n        \n        // Increment custom metric\n        orderCounter.increment();\n        \n        // Record time taken\n        Timer.Sample sample = Timer.start(meterRegistry);\n        processPayment(order);\n        sample.stop(Timer.builder(\"order.payment.time\")\n            .register(meterRegistry));\n    }\n}"
    },
    {
        "type": "text",
        "value": "Security: Always secure Actuator endpoints in production!"
    },
    {
        "type": "code",
        "language": "java",
        "value": "// Security configuration\n@Configuration\npublic class ActuatorSecurity extends WebSecurityConfigurerAdapter {\n    \n    @Override\n    protected void configure(HttpSecurity http) throws Exception {\n        http\n            .authorizeRequests()\n            .requestMatchers(EndpointRequest.to(\"health\", \"info\")).permitAll()\n            .requestMatchers(EndpointRequest.toAnyEndpoint()).hasRole(\"ADMIN\")\n            .and()\n            .httpBasic();\n    }\n}"
    }
]

expand_section(data['modules'], "Spring Boot Framework", "Spring Boot Actuator", actuator_content)

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("\n✅ Batch 2 Complete!")
print("   - CompletableFuture expanded")
print("   - Spring Boot Actuator expanded")

