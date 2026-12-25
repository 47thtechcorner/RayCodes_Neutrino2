### Seller & Delivery Leakage Patterns
- **Seller SEL-44 (Electronics, 4 orders)**: **1.0 average review score**. Every order either arrived 8–9 days past estimated delivery (`ORD-1002`, `ORD-1003`, `ORD-1006`) or was canceled after 10 days with no tracking (`ORD-1009`).
- **Seller SEL-89 (Furniture Decor, 3 orders)**: **1.7 average review score**. All three shipments arrived 8–9 days overdue (`ORD-1005`, `ORD-1008`, `ORD-1011`), paired with missing hardware and frame damage.
- **On-Time Benchmark Sellers (`SEL-21`, `SEL-12`)**: **4.8 average review score** across 5 orders delivered 1–2 days early.

### Where to Intervene First
- **Suspend or Throttle SEL-44 Dispatch SLA**: Require verified carrier handoff within 48 hours and inspect packaging/charger QC before relisting.
- **Audit SEL-89 Freight & Packaging**: Heavy `furniture_decor` orders carry R$ 39–48 freight and 8+ day delays; renegotiate regional carrier SLAs.
- **Trigger Proactive Delay Alerts at Day +2**: Notify buyers and issue partial freight credits before orders cross the 5-day late cliff.
