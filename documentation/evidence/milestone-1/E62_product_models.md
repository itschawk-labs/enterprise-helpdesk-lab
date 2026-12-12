# E62 - LAB hardware product models (D05)
Created 2026-12-09 14:16 ET in cmdb_hardware_product_model (short description "Northstar Technologies - LAB hardware model"). Pre-check: none of the 15 make/model combinations existed; all three manufacturers already existed.

| Manufacturer | Model | Model category |
|---|---|---|
| Dell Inc. | Precision 3680 Tower, Latitude 7450, OptiPlex 7020 Micro, Latitude 5450 | Computer |
| Dell Inc. | PowerEdge R660 | Windows Server |
| Dell Inc. | PowerEdge R450, PowerEdge R760 | Windows Server, Linux Server |
| Cisco | ISR 4451, Catalyst 8300 | IP Router |
| Cisco | Catalyst 9500, Catalyst 9300 | IP Switch |
| Cisco | Secure Firewall 3110, Secure Firewall 1150 | none (no firewall category in instance) |
| Hewlett-Packard | StoreEasy 1670 | none (no storage server category) |
| Dell Inc. | PowerStore 500T | none (no storage server category) |

- Each model name unique across cmdb_model (15/15)
- Transform changes: LAB Computer Transform gained u_model_number -> model_id (reference by name, reject if missing); LAB Infrastructure CI Transform script resolves model by manufacturer + name and errors if missing
- Finding: "Unknown" product models are created once per model category, not per CI; the 2 created during pilot testing (Computer, Windows Server) remain. After Milestone 1, "Unknown" models = 6 (unchanged); total models = 219 (204 at start of configuration session + 15 LAB models created in this step, no others added during the imports)
