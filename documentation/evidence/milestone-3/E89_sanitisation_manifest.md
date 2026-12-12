# E89 - Sanitisation manifest for the public repository candidate

Generated 2026-12-12 03:00 by `tools/build_public_candidate.py` from private working tree at commit `2c7e0a3` plus uncommitted Milestone 2/3 changes.
The public candidate has its own, new Git history; no object from the private history is included.

## Rules applied to text files

| Rule | Effect | Replacements |
|---|---|---|
| R1 | ServiceNow instance hostname -> <instance>.service-now.com | 11 |
| R2 | Personal Developer Instance identifier -> <instance> | 0 |
| R3 | email domain outside RFC 2606 / noreply domains -> <non-reserved-domain> | 1 |
| R4 | Windows user-profile path -> C:\Users\<user> | 0 |

Already sanitised before Milestone 3 (E83): private IPv4 addresses, local password and account values and the stored-credential count in the diagnostic outputs.
Images are copied unchanged; all 44 were reviewed visually in Milestone 3 (E88); E83a was redacted in the source on 2026-12-11 (E88 A-06).

## Files

| File | Sanitisation | SHA-256 |
|---|---|---|
| `.gitignore` | - | `82384192333bba78c0a8a9fa1bb0a5f1f91eaeae6011d10f13020d240331b25d` |
| `DELIVERABLES.md` | - | `59ae5abff6472bebcf75cb0dffcb8c2e81aacb7041ad13c1a4af3e3b19adeacb` |
| `EVIDENCE_INDEX.md` | - | `d9d2114db6a15d8c2d94371aab66074021f0cb29a87964a621d1d40b44173225` |
| `PROJECT_STATUS.md` | - | `f79f1056482fcb4d81098caa5c7e00b4a4785b6df590766f70b97a5765c4d3a4` |
| `README.md` | - | `353f604dfeb082784fd89bf3a5237958476fe2c4209db79cdb45cf000a905299` |
| `configuration/exports/LAB_assignment_groups.csv` | - | `4228922ce9e879343a4f863ba9b0960ecfe5532a0a1f99ad9b22caa062c800b2` |
| `configuration/exports/LAB_departments.csv` | - | `636bec7b6186e93c08fe1b6a9a4ac791620c5ddc06c2cb4cf2bb9d5a6b16dde3` |
| `configuration/exports/LAB_service_desk_menu_modules.csv` | - | `24be112acf5afccd9140f558796171a7159e1915e17e5e11615a327c63072386` |
| `configuration/exports/LAB_transform_maps_export.json` | R1x1 | `94a907495689daa26650abefb342330ce2d0a339105e81a5f8bb587809d4aa10` |
| `configuration/transform_scripts/LAB_Computer_Transform_onBefore.js` | - | `fe7e2310bbfbb48f431f00a64bd27b1e116497beea9e72c5f58b3beb607fd049` |
| `configuration/transform_scripts/LAB_Incident_Transform_onBefore.js` | - | `04e58980db20fb9262f298637ffa4bf9eeecae7a2ce382e4375b5db6fd5cba84` |
| `configuration/transform_scripts/LAB_Infrastructure_CI_Transform_onBefore.js` | - | `9d846af41127db5d24522dd92b99ad9e7835120113160a42c589ab926790a216` |
| `configuration/transform_scripts/LAB_Knowledge_Transform_onBefore.js` | - | `bb78732045e5226d36001ceef4409c09121d69782a5c400d8eb7a80f0b0b89c4` |
| `configuration/transform_scripts/LAB_User_Transform_onBefore.js` | - | `33ccdc46526cf0788529ba6bf41f18eaf106ad9bc54196072a256317132c98f0` |
| `data/01_companies.csv` | - | `520c14b70d5ef32684da002c0c57a9ad2f6c4012a174c65798bd2803b733f21a` |
| `data/IMPORT_MANIFEST.md` | - | `15357f5c445aaa1af88fa7086ec95740aac77dfbac4e80712e5e5bdccda53da3` |
| `data/import_manifest.json` | - | `ee411f9c49485cce33fb707549c11368a60f63f25adad580aa31c4a7d00210e9` |
| `data/lab_computers.csv` | - | `bc15fa289ef4e0c29a62d363d4aacdb34b08714900c242c8587abd2b95923cde` |
| `data/lab_incidents.csv` | - | `4f1daa86be8c34e4f56fa0e93db0167b2f80f53ba9ea209ab59d5333fcddea8d` |
| `data/lab_infrastructure_cis.csv` | - | `a2173dfa55bb13a35dd668273362a585efad69efdbdd82ac5d318898afb02075` |
| `data/lab_kb_articles.csv` | - | `c8b37ca0fcd0be94ced9bdace1aff9cc273d689acb192e4783073e5de2d28259` |
| `data/lab_service_requests.csv` | - | `982cf03fefef2ac88e54a82d6f5bfd64ebf4d0da64b1725a1b686546361c363c` |
| `data/lab_users.csv` | - | `5c096d3530b5bd8bdf624b80564416d4ab3e6e3160da083c253ac6b2709c7200` |
| `documentation/DATA_VALIDATION_REPORT.md` | - | `bd304b56ab7884af45eaf63e6e038b72c1be895d4a51228c6dce2c00b05f719f` |
| `documentation/M1_ACCEPTANCE_REPORT.md` | - | `3a0bf0b7b73e397b7751a51b48e7ce09506aa17854be5333cb8da2ef4f38db1b` |
| `documentation/M2_EXERCISE_PLAN.md` | - | `ce2b67fd3ce2e9a16db7a8feedd74f554aac293b2278a794c64880e8eb5273fb` |
| `documentation/M2_HANDS_ON_TRAINING_GUIDE.md` | - | `99b4c6ad1e747fcd1558fba7cb9920ce2c1a07008099df71eb84751b171e7447` |
| `documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md` | - | `567a37d7c8dbc31c6e37ed8b70d327161330e0c3e4e80894619686d2ded03bd4` |
| `documentation/M3_PUBLICATION_READINESS_REPORT.md` | - | `6945fe767d5711f0e61b683e41e48fc99869fb2ee5afd0b710d16ce1c15df70e` |
| `documentation/SECURITY_FINDINGS_AND_LIMITATIONS.md` | - | `9c96e3f03fb879d9da3f4647309b557bf1fddda5fcceb2f64e72203673d751ce` |
| `documentation/TECHNICAL_GUIDE.md` | - | `99ed461256d537bdc7cbbfac38305c3af6ead65b612eaa6eb9f28cb00e9734b4` |
| `documentation/diagrams/01_lab_architecture.md` | - | `1e7f1a5e7adebdde40b43b09170147f89e582b29555d4808517315138e717a6e` |
| `documentation/diagrams/02_data_population_pipeline.md` | - | `87bd9a36ce42f20407ca2f0471bdbcb1c73e76469fece7e019a0c41fb028c895` |
| `documentation/diagrams/03_service_desk_routing_model.md` | - | `9bc25f4422fa44a72c1f1f89fe474842647ddcb8fa32aeb78c1951058fda2376` |
| `documentation/diagrams/04_incident_lifecycle_and_sla.md` | - | `ed2be7f4bc196d1675a3c2973cab6554c329b80b3831aea84cee6496d9d3ea8a` |
| `documentation/diagrams/05_request_and_knowledge_workflows.md` | - | `5f7bdd0bcd5d24fcc021e165eb9764f001cb5855e381b1a160a13878bfe69587` |
| `documentation/diagrams/06_toolkit_and_evidence_pipeline.md` | - | `3efd2a62c36a9d79136820b2cd48dffb775ee473aa07a9541f10fe491de0d30d` |
| `documentation/diagrams/README.md` | - | `2b75514ba0683a4807e21490e4e4d3d2c80904f79fdbe98c22ccd6d25fab9008` |
| `documentation/evidence/configuration/E08_company_field_mappings.md` | R1x1 | `f05d7c475f586e1a421596e682392845c89f475c0dac4aaa348fced479ccdc46` |
| `documentation/evidence/configuration/E09_company_transform_results.md` | R1x1 | `6b42e0e3966af2731770aacc453c3bb9cbb32c8300696c39cdce5d55d6a7df88` |
| `documentation/evidence/configuration/E10_company_record.md` | R1x1 | `9e7e8e9fe0cc94fa2280208c77f8a0a68e724cd05afb7bff32efedc67e570540` |
| `documentation/evidence/configuration/E11_lab_departments.md` | R1x1 | `c77b4e6f555d64553bea2c273d97e950f3a64210d534f0bce4abc598d6e81f0a` |
| `documentation/evidence/configuration/E12_lab_assignment_groups.md` | R1x1 | `cd4c8eddc052f0e1b02b3170198c3dccc507cb9cc3da0be63057fe110126caa4` |
| `documentation/evidence/configuration/E46_lab_transform_maps.md` | R1x1 | `b1e80211537a3ba7f8ecbd7f82f3d20686de66965a87232a7bfb3ed1ddad4d81` |
| `documentation/evidence/configuration/E47_validation_and_guard_scripts.md` | R1x1, R3x1 | `85560e7ca43031e56b8998351a43c7f9979337725059a0f44f4cc04385eccefc` |
| `documentation/evidence/configuration/E48_duplicate_prevention.md` | R1x1 | `4082aeb64e25e19d2fb4effff0b97b6129ab742683362b3962779d479d350eee` |
| `documentation/evidence/configuration/E49_cmdb_ire_results.md` | R1x1 | `4822ed36d675dbeb62a059c8bf1f2898777e0afe914b025d22cd1ed8cc72ec51` |
| `documentation/evidence/configuration/E50_lab_service_desk_menu.md` | R1x1 | `219aa039259f189ba53427b13411022fc149ed1b196a87f14f954fff5681d36c` |
| `documentation/evidence/milestone-1/E60_synthetic_dataset_validation.md` | - | `cbb0e42933c019fa17db681c87528c2d461f5dba80a405b83c327cc615ea323e` |
| `documentation/evidence/milestone-1/E61_staging_loads.md` | - | `8474d9909c8b6e41cd935417d7f1d71bc7f305759c3ee56bf02d9fe50b4c4837` |
| `documentation/evidence/milestone-1/E62_product_models.md` | - | `5a9b700f307547bd5a2eb80bc05a55ae2a987b203a3c607494d82a3ee1adcab8` |
| `documentation/evidence/milestone-1/E63_preflight_and_final_integrity.md` | - | `a842938cc2f7a6a107f645530161b39d14add92757c1bb314469e022e8d6d18d` |
| `documentation/evidence/milestone-1/E64_user_import_validation.md` | - | `aca2f073a412fbf0e3286fdd4b17f9b90dc8eaa25b8d9573e3dbafb898bde525` |
| `documentation/evidence/milestone-1/E65_computer_import_validation.md` | - | `ae879a82aef505ae46fa3794eb5cf70645a043dcbe7909c21546ff0845fdc8ea` |
| `documentation/evidence/milestone-1/E66_infrastructure_ci_import_validation.md` | - | `a1b330cbc9bf529d4ccc5d8f9aaa8809cdac8886a5ea5d270aefc429014c449f` |
| `documentation/evidence/milestone-1/E67_incident_import_validation.md` | - | `b3324ee2ac96949b96424aaf4b43c9f7c44605b0ba88a7082588da2b2d03c393` |
| `documentation/evidence/milestone-1/E68_knowledge_import_validation.md` | - | `a3d3ecde98c73f1e211f62d09dd0d50a06d3b460c17fbba8cd02bbf903456f7a` |
| `documentation/evidence/milestone-1/E69_service_request_validation.md` | - | `46870283bd2f87f1540b4eb635abbfe23b5655b1c1237b0ca07a763358098a1c` |
| `documentation/evidence/milestone-2/E70_m2_baseline.md` | - | `1d27715aad9aed74dfbcc7967d4a0cdc84b0fb347bd5d6ea2677d6ee31278769` |
| `documentation/evidence/milestone-2/E71_operational_queues.md` | - | `2c7f3310960e72a115ab19611cc4cc3fd2c4b2656f9c1d8755f27c8b241ad706` |
| `documentation/evidence/milestone-2/E72_sla_definitions.md` | - | `e235a334c3e13c87b6048c65bbb5a3f9e2b8783b918cc1956c71a248785870db` |
| `documentation/evidence/milestone-2/E73_technician_account.md` | - | `eb97e1c0b1c6b8b5e95478cb584bebe03583fdcc95ba458fa15168328878d0c7` |
| `documentation/evidence/milestone-2/E74_exercise_selection.md` | - | `7ff59447b74c6a881418cb5ad954486784558bffc07ccc3468ef4e0006a26372` |
| `documentation/evidence/milestone-2/E75_M2-X2_least_privilege_remediation.md` | - | `48fc7fd067a30055fec0b54b9b51248b3bcf0d433bde2ae33a587e66e0f6d69b` |
| `documentation/evidence/milestone-2/E76_EX-01_INC0010009_password_reset.md` | - | `10f5dec523094447a8e3ab658a44aeef492bf87f43c46f53fd561e9ad4dd311d` |
| `documentation/evidence/milestone-2/E77_EX-02_INC0010003_dns.md` | - | `471235ffd9836c4e8474d4a4a9539018a8d680a120fe495f37ae8acc7617b4a5` |
| `documentation/evidence/milestone-2/E78_EX-03_INC0010012_windows_update.md` | - | `242aecffdbabd1bd1291bf293f0edfe85f48cec859f89b75c20ab2318a0090d7` |
| `documentation/evidence/milestone-2/E79_EX-04_INC0010016_outlook.md` | - | `9f3e4d72a74c2fc8df02f78d0490f7dd1074b442a065d343ce2bff542a959e04` |
| `documentation/evidence/milestone-2/E80_EX-05_INC0010032_phishing.md` | - | `597c9249dd3c7726b682370cd1819d667e1264b2e1cbd20a341218207911c341` |
| `documentation/evidence/milestone-2/E81_EX-06_RITM0010012_approval_WF-03.md` | - | `41902070857bb26bc855974f014b8e0642275e2aa800241633167553755f56e8` |
| `documentation/evidence/milestone-2/E82_EX-07_LAB_IT_Knowledge_KB0010006.md` | - | `dec1488bdb619e7887ef08642126f9c7b7800b0d9a21a83fa19c727df2ec96d7` |
| `documentation/evidence/milestone-2/E83_powershell_diagnostic_toolkit.md` | - | `1d98deeb968591054ff1431862f9acdffd16c19ed6a7a5f0c43ab998c111fda2` |
| `documentation/evidence/milestone-2/E84_sla_and_workflow_validation.md` | - | `397061eb3edb17f0af5a30fe0d6d262586ff595ed3c0cc5b27a9adaf2a6360fa` |
| `documentation/evidence/milestone-2/E86_governance_ACME_IT_knowledge_restriction.md` | - | `b94347e84b3e1b166742da52e5bbc2c7db3abfc3c10fa654294d668824f6f546` |
| `documentation/evidence/milestone-2/E87_outbound_email_verification.md` | - | `cfa3bc6cc744e375420caa0fcf493c75c563c1f242fe387f1ed56a6b1040a03d` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabApplicationDiagnostics_20261209-200518.json` | - | `9ec1a5860a8ce1576512d5ccef4e2775ecae243beb560af6b8d6cb28fefce282` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabApplicationDiagnostics_20261209-200518.txt` | - | `68a9c01653c0fff8d697a7fc13365938aba96f12833b6eb5f9df7e55031b312a` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabEndpointDiagnostics_20261209-200513.json` | - | `9b317d614979abcc68ee43a916a4ecd966348ec7102d4db7a21e4e0b7fbcfdf0` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabEndpointDiagnostics_20261209-200513.txt` | - | `57dc06ef8c2819b76cd51db541e391fb2d29010b2c74b59b2cca2e6a23b2bc98` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabIdentityDiagnostics_20261209-200452.json` | - | `e239eda89ff00e9cb652b2fc4bf7416a42a36c6bed55bbe27b8862d3b9437a68` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabIdentityDiagnostics_20261209-200452.txt` | - | `205aa13dd53c70cabd08c882fde2f31c797d673d9140ce03a136d4586657e0d9` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabNetworkDiagnostics_20261209-200508.json` | - | `80403ef4d449bf575af525e37d1b10972dfff616f59a69a1928b7d95d49a696b` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabNetworkDiagnostics_20261209-200508.txt` | - | `62608f2ea0fb01bb786a6691fc7748a36242560dddae8537460390c16015ce18` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabSecurityEventCollection_20261209-200521.json` | - | `71765a4fdb8f5aaf1ac441f998367807a684715dd75a3164205f3c8efb10ddc3` |
| `documentation/evidence/milestone-2/diagnostics/Invoke-LabSecurityEventCollection_20261209-200521.txt` | - | `b564f72ee89838c466caf38b167fbf842fa609e46dc4a5655859bbfb6816191d` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabApplicationDiagnostics_20261209-200957.json` | - | `80bd97b662fcf85ee3471cc45bee94dcb5d9ed7b9288e5a7dbbece6d44c309b1` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabApplicationDiagnostics_20261209-200957.txt` | - | `dc7419dd1336fa1a14d389e9ed2dda4be84f294c913afe6c32aafd1e384871f2` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabEndpointDiagnostics_20261209-200954.json` | - | `a5b476fa605f3c2728087019c4962832bcd8c541f662e25705e4d3b4fed79076` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabEndpointDiagnostics_20261209-200954.txt` | - | `b072cb319287fbc1bbf957c02ceb28cb468e8cb66f76fb652d576a278698cb39` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabIdentityDiagnostics_20261209-200931.json` | - | `d8dd8a4a541e07fc82cc3ebe8681a74cec50cadf15e4fc2af321b4b638a092da` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabIdentityDiagnostics_20261209-200931.txt` | - | `c709e397cbd7df1a4f9c6002a0b820a726366883edbebc7a7c4ab9b3c9a19b0b` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabIdentityDiagnostics_20261209-200947.json` | - | `ae195535b9c5cf1f8ae6797bdc24cc5af88954814435fa0a8783f029686fd8e1` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabIdentityDiagnostics_20261209-200947.txt` | - | `ea76167f1923b3276795211364907a25f8f3bebd409b5d1897d62766670edf8b` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabNetworkDiagnostics_20261209-200952.json` | - | `ace916563cf516a0a2314a9bfdc5f51c976d51b324518be7eec4f16a9fe68ddd` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabNetworkDiagnostics_20261209-200952.txt` | - | `cfe3835339f2862756a8290f7d16853e22cfaa5596c20b8dca5a15b65afa062c` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabSecurityEventCollection_20261209-201001.json` | - | `ba9f1b45b14c3f0d7e688c679b034c622acdff083e3515ba2290493850fa15b6` |
| `documentation/evidence/milestone-2/diagnostics/run2/Invoke-LabSecurityEventCollection_20261209-201001.txt` | - | `2c7f44e4da1ac9a11470c6886904a368da3ea2837902fc78d0f9be457f473167` |
| `documentation/evidence/milestone-3/E88_security_and_history_audit.md` | - | `0aaa608a75ad73635a17107ef898b5fe84ca0ec2a785df95ef3da330ff60b0ff` |
| `documentation/evidence/milestone-3/E90_reconciliation.md` | - | `552db902c85b7c24575fad2f7a62e097c61f699daead4020470dbf96c93350a2` |
| `screenshots/configuration/E08_company_transform_field_maps.jpg` | - | `16a72b49b13ef7c775b4cfda9e87141784c452d5e8ece89ad03bb9503ed8cdf7` |
| `screenshots/configuration/E09_company_transform_history_TH0001001.jpg` | - | `2c961628a611652a017a76fc48fc0717d58dcdab136b1b2ffd066db1d846b7c8` |
| `screenshots/configuration/E10_company_record_list.jpg` | - | `d7baf2fc75cd3a0b493c4abe6d2f0fa6a16bb8a698fcefa4018273a181b90380` |
| `screenshots/configuration/E11_lab_departments.jpg` | - | `ed090cb3e6466f3cc30aafc551def5353a79de022a1763506c5acc08b6b20769` |
| `screenshots/configuration/E12_lab_assignment_groups.jpg` | - | `0cd1a36d99e85b584f2db4a851b7b2ff6525726fa6b828d1b908b991b128c54e` |
| `screenshots/configuration/E46_lab_transform_maps.jpg` | - | `4f2123599480de1d7594b9f53ad8dc00fc43c7eb3289c56034d170336b0992cf` |
| `screenshots/configuration/E47a_lab_transform_scripts.jpg` | - | `4d7eec0b04b3aad2c8ddb039b9966c753c96c1770b0eaf6f87e1772b1e2ed2f1` |
| `screenshots/configuration/E47b_guard_rejection_TH0001003.jpg` | - | `06e34eb3b42688c413bc4527e2c3e9c98f889be9f7185af05b45af7633d42c5a` |
| `screenshots/configuration/E48a_single_computer_record_per_pilot.jpg` | - | `e7dcb646476124c04f9b038b48c48fe97c24f752f78ca0f88eab15ef5d9ec504` |
| `screenshots/configuration/E48b_reimport_audit_ram_update.jpg` | - | `7d151d911dc3a05fd5f97a7bd9dc05ffeba13abe5b33ff6e264d7eb60e204939` |
| `screenshots/configuration/E49_ire_cis_discovery_source_importset.jpg` | - | `af9f2688a0607304592bb578803fb4899c7432520cd67fca5744308cba69eeff` |
| `screenshots/configuration/E50_lab_service_desk_modules.jpg` | - | `2cba9718eed5c639b68681929a71e1e97b94a26cab80de93dc0a20111d500c6f` |
| `screenshots/milestone-1/E64a_user_transform_TH0001007.jpg` | - | `f23f20a71dbe0b15902551eade449c850b84f2c2f5b448da2674efb9dfdc062a` |
| `screenshots/milestone-1/E64b_lab_users_list_100.jpg` | - | `73ae250bab63fd76bed80ad37eaf019fef71f9061ef6ab3a19d16666eee0d1eb` |
| `screenshots/milestone-1/E65a_computer_transform_TH0001008.jpg` | - | `62649ddab5e35c41fc8c3888c2291a2ce36e1fdeed9098134eba9b8c2649523c` |
| `screenshots/milestone-1/E65b_lab_computers_list_100.jpg` | - | `24f098acf8d1dded9384044b5f6240a9082388d45ad93b8757a3b71468002361` |
| `screenshots/milestone-1/E66a_infra_transform_TH0001009.jpg` | - | `faed6e1d2e8041fc0bb9f944cbad72f01bc1c231c0653f5f7949a45f287bf545` |
| `screenshots/milestone-1/E66b_lab_infra_cis_list_20.jpg` | - | `46d19525d4fed6e99e9bc93f1b7faa7b813b412479ce092acafea9d104fb0e90` |
| `screenshots/milestone-1/E67a_incident_transform_TH0001010.jpg` | - | `8e0ac714203820c067dd281e77f03790011c5e25a0d09a47aa0ef46d4cfc692a` |
| `screenshots/milestone-1/E67b_lab_incidents_list_40.jpg` | - | `194057b6b1840c20e630517225864244d8ae0b63a748750a5e04073df3fe6e38` |
| `screenshots/milestone-1/E68a_kb_transform_TH0001011.jpg` | - | `545cecfa767d9223a891b08a6cf5df69e7eb5e55cd372721994dd3f89a63584a` |
| `screenshots/milestone-1/E68b_lab_kb_articles_list_10.jpg` | - | `b12fd65358ed25d8cf5db59528912aa211b4b183cbeaef1ba28d85309d790aba` |
| `screenshots/milestone-1/E69a_lab_requested_items_15.jpg` | - | `d285ffebff818a10672e8dc4499e85a5e39e880260290878c65b6e189321cf3e` |
| `screenshots/milestone-1/E69b_lab_request_approvals_8.jpg` | - | `6649cc42178e3c6dcd5f471546ce7288e0c84c38952f239ab0eabc1dbf833826` |
| `screenshots/milestone-2/E71a_queue_tier1_service_desk_14.jpg` | - | `27ae110084c2ec70edfe811dc58bcc38f0bda11574506648d4dd7528bd848133` |
| `screenshots/milestone-2/E71b_queue_tier2_technical_support_5.jpg` | - | `615c18ab4891b15bc191a08ee0924d241822018dae1ad1e89a99e9a5c2da0913` |
| `screenshots/milestone-2/E71c_queue_network_operations_4.jpg` | - | `7043bf21dad2748dff7e822d36223950d578ba6189414e93f4e213bf16b6def0` |
| `screenshots/milestone-2/E71d_queue_identity_access_mgmt_3.jpg` | - | `b058d0d45908c6663f3c45fd6a97ac42d228948508f90a6a047af1ccfc482d31` |
| `screenshots/milestone-2/E71e_queue_security_operations_10.jpg` | - | `71b03d3df26bb09e110317f663d3bf53d52b04a3bed05b755232ca1a75c2ca59` |
| `screenshots/milestone-2/E71f_queue_systems_administration_4.jpg` | - | `79b7581c76df272502c9aa479968e43e61139a0ec44e63cf806d5bd212473ca9` |
| `screenshots/milestone-2/E73a_technician_direct_roles_itil_only.jpg` | - | `9b271e5632d4f639079b0c43d516f583d903483268bf48ddb1fa8e67743e5cc6` |
| `screenshots/milestone-2/E73b_technician_group_memberships.jpg` | - | `22aa57bf6959ce53233febc20768a7534ad6974f32449ea0bf93a07f9541e4ee` |
| `screenshots/milestone-2/E73c_impersonated_technician_tier1_queue.jpg` | - | `921b937c2c46a043bbe737f596cfd5cc9b11f116e4201ffdb68cfbb11a6fc87f` |
| `screenshots/milestone-2/E75a_before_memberships_conditional_script_writer.jpg` | - | `37e3488717bdcc736522efbc3f24f9386f051d0681ca8caa3cd5905699b9e3f6` |
| `screenshots/milestone-2/E75b_before_roles_itil_and_inherited_script_writer.jpg` | - | `64a26ece843127199ef9e8deca02cf3abe41bc54c54be39d29cc5bdd19c31a6c` |
| `screenshots/milestone-2/E75c_after_membership_readded_by_platform.jpg` | - | `beb38db3dc94d2ee9de441cff229fead7181dc945430831cd21e0dec3b7c488d` |
| `screenshots/milestone-2/E75d_after_delete_audit_single_removal.jpg` | - | `ab076b87163e51e83be4a548323348867aac6b31ac1e63f2db38cd74712008f4` |
| `screenshots/milestone-2/E76a_initial_five_exercise_incidents.jpg` | - | `9e4691d521f0ba2c3025ccb105ec2978a9c3ce065d356fce807feb80ab730696` |
| `screenshots/milestone-2/E81a_RITM0010012_before_manager_approval.jpg` | - | `a807b4b726e420c7de78767f459a965dd0de0d2d534b04106c95d69f5d3f0afc` |
| `screenshots/milestone-2/E81b_RITM0010012_after_order_fulfillment.jpg` | - | `2e35f917f2c7a6a1891226a8f126230f16e317491232bcd1a6377824514c966e` |
| `screenshots/milestone-2/E81c_approval_record_approved_by_greer.jpg` | - | `874db5edf8877c30dd7aa3738ba68dd283337064d2a13f4fc4588da78da45ab8` |
| `screenshots/milestone-2/E82a_KB0010006_draft_in_LAB_IT_Knowledge_with_platform_messages.jpg` | - | `926c8f7df1dd57577dcd8aa5292a540504405d38ccaa8bc946a3da05ff09be32` |
| `screenshots/milestone-2/E82b_KB0010006_published_viewed_as_sage_wexford.jpg` | - | `ebfbdc6d3ac933d5230c76c03af2222cb518dbe7893646f8ede8806a570ccce5` |
| `screenshots/milestone-2/E83a_toolkit_run2_console.png` | - | `28cbce432aa73f98d7cb18aeff3f90e6be8816990f905d8a47e10d240fd9a877` |
| `scripts/diagnostics/Invoke-LabApplicationDiagnostics.ps1` | - | `0c808a35436629adfa28dde1f27b83dbd46d318c31aea6f155afe400bcddbe8e` |
| `scripts/diagnostics/Invoke-LabDiagnostics.ps1` | - | `5838e92308d1043b1c812de20962d880ea5defa7e4e43b8b2fed14f91cd2cb6e` |
| `scripts/diagnostics/Invoke-LabEndpointDiagnostics.ps1` | - | `b82d6b42fcadb28bc061162d86aea115190675d6493e35ab177887c1f650fcc1` |
| `scripts/diagnostics/Invoke-LabIdentityDiagnostics.ps1` | - | `4d780363717be7054337578c972f31e5447c00da213c86b1e16fecb1d2265bc4` |
| `scripts/diagnostics/Invoke-LabNetworkDiagnostics.ps1` | - | `d2be5a76c5e07dd0e15eed56b8d3e9fb59d8a77443b8663e979deb225b06502a` |
| `scripts/diagnostics/Invoke-LabSecurityEventCollection.ps1` | - | `c377893ec6f6e0aef5ac413ac6481fbcd65ff0f1623d0103f990f6dcd1959ca3` |
| `scripts/diagnostics/LabDiagCommon.ps1` | - | `2774c121f788c339f5720326109ac775ac466d5c268ac53782e33d858c476a4e` |
| `scripts/diagnostics/README.md` | - | `bb6cf906bfbc6cf4edc17b41fa430f43e871e5cfc9f98874066fedc2e578d8b3` |
| `scripts/generate_lab_data.py` | - | `35420b79f7750d554a952eab0640d19fd1398090a7de9f8569df4b354061530b` |
| `tools/build_public_candidate.py` | - | `4f9beab9484bade4a47fdb92078d854928cd3057655a34b74ecf7926461efb90` |
| `tools/validate_repository.py` | - | `f6ac3fdacd6742de55f52617282dc0ff632acdead210a08140936dc071ac2eaf` |

`.gitattributes` is added by the build. Total files: 155 (excluding this manifest).
