#!/usr/bin/env python3
import json

with open('src/data.json', 'r') as f:
    data = json.load(f)

# Find system-design module
sd_module = next(m for m in data['modules'] if m['id'] == 'system-design')

# New comprehensive section
new_topic = {
    "title": "How to Approach System Design Questions",
    "content": [
        {
            "type": "text",
            "value": "System Design interviews test your ability to design scalable, reliable, and maintainable systems. This guide provides a structured framework for both High-Level Design (HLD) and Low-Level Design (LLD) questions."
        },
        {
            "type": "text",
            "value": "⏱️ Time Management (45-60 min interview):"
        },
        {
            "type": "table",
            "headers": ["Phase", "Time", "Focus"],
            "rows": [
                ["Requirements Gathering", "5-7 min", "Clarify functional & non-functional requirements"],
                ["High-Level Design", "15-20 min", "Architecture, components, data flow"],
                ["Deep Dive", "15-20 min", "Database, APIs, specific challenges"],
                ["Scaling & Trade-offs", "10-15 min", "Bottlenecks, scalability, trade-offs"]
            ]
        },
        {
            "type": "text",
            "value": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        },
        {
            "type": "text",
            "value": "🏗️ HIGH-LEVEL DESIGN (HLD) FRAMEWORK"
        },
        {
            "type": "text",
            "value": "HLD focuses on the 'what' - system architecture, major components, and how they interact. Think of it as the blueprint of your system."
        },
        {
            "type": "text",
            "value": "STEP 1: Clarify Requirements (5-7 minutes)"
        },
        {
            "type": "text",
            "value": "Never jump into design! Ask clarifying questions to understand scope."
        },
        {
            "type": "code",
            "language": "text",
            "value": "FUNCTIONAL REQUIREMENTS - What should the system do?\n─────────────────────────────────────────────────────\n• What are the core features? (e.g., for URL shortener: shorten URL, redirect)\n• Who are the users? (consumers, businesses, internal)\n• What are the use cases? (read-heavy, write-heavy, both)\n\nNON-FUNCTIONAL REQUIREMENTS - How should the system behave?\n───────────────────────────────────────────────────────────\n• Scale: How many users? (1K, 1M, 1B DAU?)\n• Availability: 99.9% uptime? 99.99%?\n• Latency: p99 latency requirements? (<100ms, <500ms?)\n• Consistency: Strong or eventual consistency?\n• Data retention: How long to store data?\n\nEXAMPLE QUESTIONS TO ASK:\n─────────────────────────\n• \"What's the expected scale - daily active users?\"\n• \"Should reads be prioritized over writes?\"\n• \"Is real-time delivery required or eventual consistency acceptable?\"\n• \"What's the expected read/write ratio?\""
        },
        {
            "type": "text",
            "value": "STEP 2: Back-of-Envelope Estimation (3-5 minutes)"
        },
        {
            "type": "text",
            "value": "Calculate scale to guide design decisions. Show your math!"
        },
        {
            "type": "code",
            "language": "text",
            "value": "EXAMPLE: Twitter-like Feed System\n─────────────────────────────────\nAssumptions:\n• 500M DAU (Daily Active Users)\n• Each user reads 100 tweets/day → 50B reads/day\n• Each user posts 2 tweets/day → 1B writes/day\n• Read/Write ratio = 50:1 (read-heavy system)\n\nTraffic:\n• Reads: 50B / 86,400 seconds ≈ 580K reads/sec\n• Writes: 1B / 86,400 seconds ≈ 12K writes/sec\n\nStorage (assuming 1 year retention):\n• 1B tweets/day × 280 chars × 365 days × 2 bytes\n• ≈ 200 TB text data per year\n• + media = 10x more → 2 PB per year\n\nBandwidth:\n• 50B reads × 1KB average = 50 TB/day outbound\n\n→ Conclusion: Need horizontal scaling, caching, CDN for media"
        },
        {
            "type": "text",
            "value": "STEP 3: High-Level Architecture (10-15 minutes)"
        },
        {
            "type": "text",
            "value": "Draw the system architecture with major components."
        },
        {
            "type": "code",
            "language": "text",
            "value": "TYPICAL COMPONENTS TO CONSIDER:\n───────────────────────────────\n┌─────────────────────────────────────────────────────────────────────┐\n│                         CLIENTS                                     │\n│              (Mobile App, Web Browser, API Clients)                 │\n└───────────────────────────┬─────────────────────────────────────────┘\n                            ▼\n┌─────────────────────────────────────────────────────────────────────┐\n│                      LOAD BALANCER                                   │\n│              (Nginx, AWS ALB, HAProxy)                              │\n└───────────────────────────┬─────────────────────────────────────────┘\n                            ▼\n┌─────────────────────────────────────────────────────────────────────┐\n│                     API GATEWAY                                      │\n│        (Rate Limiting, Auth, Request Routing)                       │\n└───────────────────────────┬─────────────────────────────────────────┘\n                            ▼\n┌──────────────┬──────────────┬──────────────┬────────────────────────┐\n│  Service A   │  Service B   │  Service C   │      Service D         │\n│ (User Svc)   │ (Order Svc)  │ (Feed Svc)   │   (Notification)       │\n└──────┬───────┴──────┬───────┴──────┬───────┴─────────┬──────────────┘\n       │              │              │                 │\n       ▼              ▼              ▼                 ▼\n┌──────────────┬──────────────┬──────────────┬────────────────────────┐\n│   Database   │    Cache     │Message Queue │   Object Storage       │\n│ (PostgreSQL) │   (Redis)    │  (Kafka)     │     (S3)               │\n└──────────────┴──────────────┴──────────────┴────────────────────────┘"
        },
        {
            "type": "text",
            "value": "KEY COMPONENT DECISIONS:"
        },
        {
            "type": "table",
            "headers": ["Component", "When to Use", "Popular Choices"],
            "rows": [
                ["Load Balancer", "Always for distributed systems", "Nginx, HAProxy, AWS ALB"],
                ["API Gateway", "Microservices, rate limiting needed", "Kong, AWS API Gateway, Zuul"],
                ["Cache", "Read-heavy, reduce DB load", "Redis, Memcached"],
                ["Message Queue", "Async processing, decoupling", "Kafka, RabbitMQ, SQS"],
                ["CDN", "Static content, global users", "CloudFront, Cloudflare, Akamai"],
                ["Search", "Full-text search, filtering", "Elasticsearch, Solr"],
                ["Object Storage", "Images, videos, files", "S3, GCS, Azure Blob"]
            ]
        },
        {
            "type": "text",
            "value": "STEP 4: Database Design"
        },
        {
            "type": "code",
            "language": "text",
            "value": "DATABASE SELECTION GUIDE:\n─────────────────────────\n┌─────────────────────────────────────────────────────────────────────┐\n│ Relational (SQL)                                                     │\n│ ├─ Strong consistency, ACID transactions                            │\n│ ├─ Complex queries with JOINs                                       │\n│ ├─ Examples: PostgreSQL, MySQL                                       │\n│ └─ Use for: Users, Orders, Transactions, Inventory                  │\n├─────────────────────────────────────────────────────────────────────┤\n│ Document Store (NoSQL)                                               │\n│ ├─ Flexible schema, nested data                                     │\n│ ├─ Horizontal scaling                                                │\n│ ├─ Examples: MongoDB, DynamoDB                                       │\n│ └─ Use for: Product Catalogs, User Profiles, Content                │\n├─────────────────────────────────────────────────────────────────────┤\n│ Key-Value Store                                                      │\n│ ├─ Simple get/put operations, very fast                             │\n│ ├─ Examples: Redis, DynamoDB                                         │\n│ └─ Use for: Session Store, Cache, Rate Limiting                     │\n├─────────────────────────────────────────────────────────────────────┤\n│ Wide-Column Store                                                    │\n│ ├─ High write throughput, time-series data                          │\n│ ├─ Examples: Cassandra, HBase                                        │\n│ └─ Use for: Analytics, Time-series, IoT data                        │\n├─────────────────────────────────────────────────────────────────────┤\n│ Graph Database                                                       │\n│ ├─ Relationship-heavy data                                          │\n│ ├─ Examples: Neo4j, Amazon Neptune                                   │\n│ └─ Use for: Social Networks, Recommendations, Fraud Detection       │\n└─────────────────────────────────────────────────────────────────────┘"
        },
        {
            "type": "text",
            "value": "STEP 5: Identify and Address Bottlenecks"
        },
        {
            "type": "list",
            "items": [
                "Single Point of Failure (SPOF): Add redundancy - multiple instances, replicas",
                "Database Bottleneck: Read replicas, sharding, caching layer",
                "Hot Partitions: Better partition keys, consistent hashing",
                "Network Latency: CDN for static content, edge caching",
                "Thundering Herd: Rate limiting, circuit breakers, queue-based processing"
            ]
        },
        {
            "type": "text",
            "value": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        },
        {
            "type": "text",
            "value": "🔧 LOW-LEVEL DESIGN (LLD) FRAMEWORK"
        },
        {
            "type": "text",
            "value": "LLD focuses on the 'how' - class design, APIs, data models, and implementation details. It tests your OOP skills and ability to write clean, extensible code."
        },
        {
            "type": "text",
            "value": "STEP 1: Gather Requirements & Identify Use Cases"
        },
        {
            "type": "code",
            "language": "text",
            "value": "EXAMPLE: Parking Lot System\n───────────────────────────\nFunctional Requirements:\n• Park vehicles (car, bike, truck) in appropriate spots\n• Unpark vehicles and calculate fee\n• Track available spots per floor and vehicle type\n• Support multiple entry/exit points\n• Generate parking ticket\n\nEdge Cases to Consider:\n• What if parking lot is full?\n• What if vehicle is not found during unpark?\n• What if payment fails?\n• How to handle different pricing for different vehicle types?"
        },
        {
            "type": "text",
            "value": "STEP 2: Identify Core Entities (Nouns = Classes)"
        },
        {
            "type": "code",
            "language": "text",
            "value": "Extract nouns from requirements → These become your classes\n\nPARKING LOT EXAMPLE:\n───────────────────\nNouns identified:\n• ParkingLot\n• ParkingFloor\n• ParkingSpot\n• Vehicle (Car, Bike, Truck)\n• Ticket\n• Payment\n• Entry/Exit Gate\n\nRelationships:\n• ParkingLot HAS-MANY ParkingFloors\n• ParkingFloor HAS-MANY ParkingSpots\n• Vehicle IS-PARKED-IN ParkingSpot\n• Ticket REFERENCES Vehicle and ParkingSpot"
        },
        {
            "type": "text",
            "value": "STEP 3: Apply Design Patterns & SOLID Principles"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// STRATEGY PATTERN - For different pricing strategies\ninterface PricingStrategy {\n    double calculateFee(Duration duration, VehicleType type);\n}\n\nclass HourlyPricing implements PricingStrategy {\n    @Override\n    public double calculateFee(Duration duration, VehicleType type) {\n        double ratePerHour = getRateForVehicle(type);\n        long hours = Math.max(1, duration.toHours());\n        return hours * ratePerHour;\n    }\n}\n\nclass FlatRatePricing implements PricingStrategy {\n    @Override\n    public double calculateFee(Duration duration, VehicleType type) {\n        return getFlatRateForVehicle(type);\n    }\n}\n\n// FACTORY PATTERN - For creating different vehicle types\nclass VehicleFactory {\n    public static Vehicle createVehicle(VehicleType type, String licensePlate) {\n        return switch (type) {\n            case CAR -> new Car(licensePlate);\n            case BIKE -> new Bike(licensePlate);\n            case TRUCK -> new Truck(licensePlate);\n        };\n    }\n}\n\n// SINGLETON PATTERN - For ParkingLot (only one instance)\nclass ParkingLot {\n    private static ParkingLot instance;\n    \n    private ParkingLot() {}\n    \n    public static synchronized ParkingLot getInstance() {\n        if (instance == null) {\n            instance = new ParkingLot();\n        }\n        return instance;\n    }\n}"
        },
        {
            "type": "text",
            "value": "STEP 4: Design Class Diagram"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// ============ ENUMS ============\nenum VehicleType { CAR, BIKE, TRUCK }\nenum SpotType { COMPACT, REGULAR, LARGE }\nenum TicketStatus { ACTIVE, PAID, EXPIRED }\n\n// ============ CORE ENTITIES ============\nabstract class Vehicle {\n    protected String licensePlate;\n    protected VehicleType type;\n    \n    public abstract VehicleType getType();\n}\n\nclass Car extends Vehicle {\n    public VehicleType getType() { return VehicleType.CAR; }\n}\n\nclass ParkingSpot {\n    private String spotId;\n    private SpotType type;\n    private Vehicle currentVehicle;\n    private boolean isAvailable;\n    \n    public boolean canFitVehicle(Vehicle vehicle) {\n        // Car → COMPACT or REGULAR or LARGE\n        // Bike → COMPACT only\n        // Truck → LARGE only\n    }\n    \n    public void parkVehicle(Vehicle vehicle) {\n        this.currentVehicle = vehicle;\n        this.isAvailable = false;\n    }\n    \n    public void removeVehicle() {\n        this.currentVehicle = null;\n        this.isAvailable = true;\n    }\n}\n\nclass ParkingFloor {\n    private int floorNumber;\n    private Map<SpotType, List<ParkingSpot>> spotsByType;\n    \n    public ParkingSpot findAvailableSpot(VehicleType vehicleType) {\n        // Find first available spot that can fit this vehicle type\n    }\n    \n    public int getAvailableSpotCount(SpotType type) {\n        return (int) spotsByType.get(type).stream()\n            .filter(ParkingSpot::isAvailable)\n            .count();\n    }\n}\n\nclass Ticket {\n    private String ticketId;\n    private Vehicle vehicle;\n    private ParkingSpot spot;\n    private LocalDateTime entryTime;\n    private LocalDateTime exitTime;\n    private TicketStatus status;\n    private double fee;\n}\n\nclass ParkingLot {\n    private List<ParkingFloor> floors;\n    private List<EntryGate> entryGates;\n    private List<ExitGate> exitGates;\n    private PricingStrategy pricingStrategy;\n    \n    public Ticket parkVehicle(Vehicle vehicle) {\n        ParkingSpot spot = findAvailableSpot(vehicle.getType());\n        if (spot == null) throw new ParkingFullException();\n        \n        spot.parkVehicle(vehicle);\n        return generateTicket(vehicle, spot);\n    }\n    \n    public double unparkVehicle(String ticketId) {\n        Ticket ticket = findTicket(ticketId);\n        Duration duration = Duration.between(ticket.getEntryTime(), LocalDateTime.now());\n        double fee = pricingStrategy.calculateFee(duration, ticket.getVehicle().getType());\n        \n        ticket.getSpot().removeVehicle();\n        return fee;\n    }\n}"
        },
        {
            "type": "text",
            "value": "STEP 5: Define APIs"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// REST API Design for Parking Lot\n\n@RestController\n@RequestMapping(\"/api/v1/parking\")\npublic class ParkingController {\n    \n    // Park a vehicle\n    @PostMapping(\"/park\")\n    public ResponseEntity<TicketDTO> parkVehicle(@RequestBody ParkRequest request) {\n        // POST /api/v1/parking/park\n        // Body: { \"licensePlate\": \"ABC123\", \"vehicleType\": \"CAR\" }\n        // Response: { \"ticketId\": \"T001\", \"spotId\": \"A-1-001\", \"entryTime\": \"...\" }\n    }\n    \n    // Unpark and get fee\n    @PostMapping(\"/unpark/{ticketId}\")\n    public ResponseEntity<UnparkResponse> unparkVehicle(@PathVariable String ticketId) {\n        // POST /api/v1/parking/unpark/T001\n        // Response: { \"fee\": 50.00, \"duration\": \"2 hours 30 mins\" }\n    }\n    \n    // Get available spots\n    @GetMapping(\"/availability\")\n    public ResponseEntity<AvailabilityDTO> getAvailability(\n            @RequestParam(required = false) Integer floor,\n            @RequestParam(required = false) VehicleType vehicleType) {\n        // GET /api/v1/parking/availability?floor=1&vehicleType=CAR\n        // Response: { \"totalSpots\": 100, \"availableSpots\": 45 }\n    }\n    \n    // Process payment\n    @PostMapping(\"/payment\")\n    public ResponseEntity<PaymentResponse> processPayment(@RequestBody PaymentRequest request) {\n        // POST /api/v1/parking/payment\n        // Body: { \"ticketId\": \"T001\", \"paymentMethod\": \"CARD\", \"amount\": 50.00 }\n    }\n}"
        },
        {
            "type": "text",
            "value": "STEP 6: Handle Concurrency & Edge Cases"
        },
        {
            "type": "code",
            "language": "java",
            "value": "// Handling concurrent parking requests\nclass ParkingSpot {\n    private final ReentrantLock lock = new ReentrantLock();\n    \n    public boolean tryPark(Vehicle vehicle) {\n        if (lock.tryLock()) {\n            try {\n                if (isAvailable && canFitVehicle(vehicle)) {\n                    this.currentVehicle = vehicle;\n                    this.isAvailable = false;\n                    return true;\n                }\n                return false;\n            } finally {\n                lock.unlock();\n            }\n        }\n        return false;  // Spot is being processed by another thread\n    }\n}\n\n// Alternative: Database-level locking\n@Transactional\npublic Ticket parkVehicle(Vehicle vehicle) {\n    // SELECT ... FOR UPDATE\n    ParkingSpot spot = parkingSpotRepository\n        .findFirstAvailableWithLock(vehicle.getType());\n    \n    if (spot == null) {\n        throw new ParkingFullException();\n    }\n    \n    spot.setAvailable(false);\n    spot.setVehicle(vehicle);\n    return createTicket(vehicle, spot);\n}"
        },
        {
            "type": "text",
            "value": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        },
        {
            "type": "text",
            "value": "📋 QUICK REFERENCE: Common System Design Problems"
        },
        {
            "type": "table",
            "headers": ["Problem", "Key Components", "Key Challenges"],
            "rows": [
                ["URL Shortener", "Base62 encoding, KV store, Redis cache", "Unique ID generation, High read throughput"],
                ["Twitter/Feed", "Fan-out, Redis timeline, Cassandra", "Hot users, Real-time delivery"],
                ["WhatsApp/Chat", "WebSocket, Message queue, Last seen", "Ordered delivery, Group messaging"],
                ["YouTube", "CDN, Transcoding, Recommendation", "Video storage, Streaming, Search"],
                ["Uber/Ola", "Geospatial index, ETA, Matching", "Real-time location, Driver allocation"],
                ["Netflix", "CDN, Microservices, Recommendation", "Personalization, Global streaming"],
                ["Parking Lot", "Spot allocation, Pricing, Concurrency", "Multi-floor, Vehicle types, Payment"],
                ["BookMyShow", "Seat selection, Payment, Locking", "Concurrency, Double booking prevention"],
                ["Amazon/Flipkart", "Catalog, Cart, Order, Payment", "Inventory, Search, Recommendations"]
            ]
        },
        {
            "type": "text",
            "value": "🎯 INTERVIEW TIPS"
        },
        {
            "type": "list",
            "items": [
                "COMMUNICATE: Think out loud, explain your thought process",
                "ASK QUESTIONS: Don't assume - clarify requirements first",
                "START SIMPLE: Begin with a basic design, then optimize",
                "TRADE-OFFS: Discuss pros/cons of your design choices",
                "DRAW DIAGRAMS: Visual representations help convey ideas",
                "HANDLE SCALE: Always address how system handles 10x/100x growth",
                "ACKNOWLEDGE LIMITATIONS: It's okay to say 'I would research more about...'"
            ]
        },
        {
            "type": "text",
            "value": "Common Mistakes to Avoid:"
        },
        {
            "type": "list",
            "items": [
                "❌ Jumping directly into solution without understanding requirements",
                "❌ Over-engineering for scale you don't need",
                "❌ Ignoring non-functional requirements (latency, availability)",
                "❌ Not considering failure scenarios",
                "❌ Choosing technology without explaining why",
                "❌ Spending too much time on one component"
            ]
        }
    ]
}

# Add as the first topic (before Fault Tolerance) so it appears at the top
sd_module['topics'].insert(0, new_topic)

with open('src/data.json', 'w') as f:
    json.dump(data, f, indent=2)

print("✅ Added 'How to Approach System Design Questions' section")
print(f"   Content blocks: {len(new_topic['content'])}")
print(f"   Now first topic in System Design module")

