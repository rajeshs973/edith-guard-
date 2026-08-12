# 1. Function Inventory

**Total Functions (Backend):** 379
**Total Functions (Frontend components/handlers):** 641

### Module: app\database.py
- **`run_reconnect_decision`**: Decides whether to reconnect to Firestore based on DB RECONNECT DECISION logic. *(Returns: dict)*
- **`sync_local_to_firestore`**: Syncs buffered writes from local fallback database to Firestore. *(Returns: Unknown)*
- **`_maybe_reset_fallback`**: Auto-reset the fallback flag after the quota retry window has elapsed. *(Returns: Unknown)*
- **`_set_fallback`**: Mark fallback as active, recording when it was triggered. *(Returns: Unknown)*
- **`get_db_status`**: Return current database connection status. *(Returns: dict)*
- **`_load_local_db`**: Load local_db.json with thread-safety and JSON corruption fail-safe validation (Master Rule 4). *(Returns: Unknown)*
- **`archive_and_prune_local_db`**: Enforces maximum file size (5MB) / record count (10,000). *(Returns: Unknown)*
- **`_save_local_db`**: Save local_db.json with thread-safety (Master Rule 4). *(Returns: Unknown)*
- **`_next_id`**: Generate a unique string ID for a collection. *(Returns: str)*
- **`get_firestore_db`**: No docstring provided *(Returns: FirestoreDB)*
- **`get_db`**: No docstring provided *(Returns: Unknown)*
- **`init_db`**: No docstring provided *(Returns: None)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`to_dict`**: No docstring provided *(Returns: dict)*
- **`from_dict`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`timestamp`**: No docstring provided *(Returns: datetime)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`client`**: No docstring provided *(Returns: Unknown)*
- **`add`**: No docstring provided *(Returns: FirestoreDoc)*
- **`commit`**: No docstring provided *(Returns: Unknown)*
- **`refresh`**: No docstring provided *(Returns: Unknown)*
- **`close`**: No docstring provided *(Returns: Unknown)*
- **`get_by_id`**: No docstring provided *(Returns: Unknown)*
- **`find_one`**: No docstring provided *(Returns: Unknown)*
- **`find_many`**: No docstring provided *(Returns: list)*
- **`count`**: No docstring provided *(Returns: int)*
- **`update`**: No docstring provided *(Returns: Unknown)*
- **`delete`**: No docstring provided *(Returns: Unknown)*
- **`delete_collection`**: No docstring provided *(Returns: int)*
- **`group_count`**: No docstring provided *(Returns: dict)*
- **`get_all_field_values`**: No docstring provided *(Returns: list)*

### Module: app\firebase_config.py
- **`_init_firebase`**: Initialize Firebase Admin SDK using available credentials. *(Returns: Unknown)*
- **`get_firestore_client`**: Get the Firestore client (singleton). *(Returns: Unknown)*

### Module: app\main.py
- **`lifespan`**: No docstring provided *(Returns: Unknown)*
- **`unhandled_exception_handler`**: No docstring provided *(Returns: JSONResponse)*
- **`healthcheck`**: No docstring provided *(Returns: Unknown)*
- **`db_status_endpoint`**: Returns which database mode is active (Firestore live vs Local JSON fallback), *(Returns: dict)*
- **`clear_prompt_cache`**: Flush the in-memory prompt response cache. *(Returns: dict)*

### Module: app\postgres_db.py
- **`init_postgres`**: No docstring provided *(Returns: Unknown)*
- **`get_pool`**: No docstring provided *(Returns: Unknown)*
- **`run_migrations`**: No docstring provided *(Returns: Unknown)*

### Module: app\core\config.py
- **`get_settings`**: No docstring provided *(Returns: Settings)*
- **`cors_origin_list`**: Parse comma-separated origins and automatically add localhost<->127.0.0.1 variants. *(Returns: Unknown)*

### Module: app\dependencies\admin.py
- **`require_admin_token`**: No docstring provided *(Returns: None)*

### Module: app\dependencies\auth.py
- **`get_current_user`**: No docstring provided *(Returns: User)*
- **`require_admin`**: No docstring provided *(Returns: User)*

### Module: app\ml\intent_scorer.py
- **`score_intent`**: Evaluates the intent of a prompt, scoring the intensity of rule bypass *(Returns: IntentResult)*

### Module: app\ml\judge_detector.py
- **`analyze_with_judge`**: Evaluates prompt using LLM-as-a-judge (Gemini) or offline heuristic fallback. *(Returns: Unknown)*

### Module: app\ml\prompt_ml_classifier.py
- **`classify_prompt_ml`**: Classifies a student prompt using ML heuristics. *(Returns: MLResult)*

### Module: app\ml\risk_fusion.py
- **`generate_safe_rewrite`**: Strips out injection keywords or coercive requests and attempts *(Returns: str)*
- **`fuse_results`**: Aggregates safety decisions from Heuristics, ML, Intent Scorer, Semantic Detector, *(Returns: FusionResult)*

### Module: app\ml\semantic_detector.py
- **`_get_tfidf_matrices`**: No docstring provided *(Returns: Unknown)*
- **`analyze_semantic`**: Computes cosine similarity of prompt against the curated attack library. *(Returns: Unknown)*

### Module: app\rag\agents.py
- **`call_gemini_agent`**: Call Gemini via the centralized client. Raises RuntimeError on any failure - no retries. *(Returns: str)*
- **`parse_agent_json`**: No docstring provided *(Returns: dict)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`_load_simulation_tags`**: Load simulation concept tags from the frontend registry file. *(Returns: dict)*
- **`route`**: No docstring provided *(Returns: Unknown)*
- **`detect_simulation_request`**: Check if the student query matches a simulation concept tag. *(Returns: Unknown)*
- **`_fallback_route`**: No docstring provided *(Returns: Unknown)*
- **`retrieve`**: No docstring provided *(Returns: Unknown)*
- **`grade`**: No docstring provided *(Returns: Unknown)*
- **`_fallback_grade`**: No docstring provided *(Returns: str)*
- **`rewrite`**: No docstring provided *(Returns: str)*
- **`_fallback_rewrite`**: No docstring provided *(Returns: str)*
- **`generate`**: No docstring provided *(Returns: str)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`run`**: No docstring provided *(Returns: Unknown)*
- **`run_async_sync`**: No docstring provided *(Returns: Unknown)*
- **`_run`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*

### Module: app\rag\answer_engine.py
- **`_match_topic`**: Check if the query matches any known topic in _TOPIC_ANSWERS. *(Returns: Unknown)*
- **`_direct_topic_overview`**: Return short, factual definitions for broad topic-only questions. *(Returns: Unknown)*
- **`generate_educational_answer`**: Offline answer engine — produces natural ChatGPT-style prose. *(Returns: str)*
- **`_generate_general_answer`**: When no RAG chunks match, call Gemini directly to answer the educational question. *(Returns: str)*
- **`_generate_definition`**: Generate a clear definition for an educational topic. *(Returns: str)*
- **`_generate_how_it_works`**: Generate a step-by-step explanation for an unknown topic. *(Returns: str)*
- **`_generate_why_matters`**: Generate a 'why it matters' explanation for an unknown topic. *(Returns: str)*
- **`_generate_example`**: Generate a relevant example based on the query keywords. *(Returns: str)*
- **`_natural_prose`**: Convert a SolvedAnswer into clean natural prose — no rigid headers. *(Returns: str)*
- **`solve_arithmetic`**: No docstring provided *(Returns: Unknown)*
- **`answer_line_request`**: No docstring provided *(Returns: Unknown)*
- **`answer_programming_question`**: No docstring provided *(Returns: Unknown)*
- **`answer_english_question`**: Direct, accurate answers for primary school English grammar topics. *(Returns: Unknown)*
- **`answer_from_context`**: No docstring provided *(Returns: Unknown)*
- **`format_vanux_response`**: Build a natural, ChatGPT-style response — no rigid section headers. *(Returns: str)*
- **`_extract_arithmetic_expression`**: No docstring provided *(Returns: Unknown)*
- **`_eval_arithmetic`**: No docstring provided *(Returns: float)*
- **`_eval_node`**: No docstring provided *(Returns: float)*
- **`_format_number`**: No docstring provided *(Returns: str)*
- **`_readable_expression`**: No docstring provided *(Returns: str)*
- **`_arithmetic_steps`**: No docstring provided *(Returns: str)*
- **`_split_sentences`**: No docstring provided *(Returns: Unknown)*
- **`_rank_sentences`**: No docstring provided *(Returns: Unknown)*
- **`_terms`**: No docstring provided *(Returns: Unknown)*
- **`_build_context_example`**: No docstring provided *(Returns: str)*
- **`_trim_for_student`**: No docstring provided *(Returns: str)*
- **`is_math_query`**: No docstring provided *(Returns: bool)*
- **`solve_simultaneous_linear_equations`**: Solve two equations of the form ax + by = c using exact rational arithmetic. *(Returns: Unknown)*
- **`solve_two_variable_linear_polynomial`**: Solve ax + by + c = 0 without pretending that it has one numeric pair. *(Returns: Unknown)*
- **`solve_algebraic_equation`**: No docstring provided *(Returns: Unknown)*
- **`_has_word`**: No docstring provided *(Returns: bool)*
- **`_clean_chunk`**: Remove markdown headings and blank lines before sentence splitting. *(Returns: str)*
- **`parse_coefficient`**: No docstring provided *(Returns: int)*
- **`show`**: No docstring provided *(Returns: str)*
- **`coefficient`**: No docstring provided *(Returns: int)*

### Module: app\rag\document_loader.py
- **`load_documents`**: Loads all txt and md files from docs_dir and splits them into clean chunks. *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*

### Module: app\rag\ensemble_consensus.py
- **`generate`**: No docstring provided *(Returns: str)*

### Module: app\rag\internet_learning.py
- **`fetch_wikipedia_summary`**: Queries the public Wikipedia API to get a real summary for the query. *(Returns: str)*
- **`synthesize_learning_material_with_gemini`**: Uses Gemini to synthesize high-quality educational content for RAG injection. *(Returns: str)*
- **`search_and_learn`**: Learns content dynamically by searching the internet (via Wikipedia API or smart synthesis) *(Returns: str)*

### Module: app\rag\retriever.py
- **`agentic_query`**: Main entry point for the Agentic RAG pipeline. *(Returns: Unknown)*

### Module: app\rag\vector_store.py
- **`get_vector_store`**: No docstring provided *(Returns: HybridVectorStore)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`reload`**: Loads or reloads the document collection and fits the TF-IDF representation. *(Returns: Unknown)*
- **`get_stats`**: No docstring provided *(Returns: Unknown)*
- **`search`**: No docstring provided *(Returns: Unknown)*
- **`_expand_query`**: No docstring provided *(Returns: str)*
- **`_terms`**: No docstring provided *(Returns: Unknown)*
- **`run_search`**: No docstring provided *(Returns: Unknown)*

### Module: app\routes\academic_integrity.py
- **`update_class_settings`**: No docstring provided *(Returns: Unknown)*
- **`get_class_settings`**: No docstring provided *(Returns: Unknown)*
- **`get_integrity_logs`**: No docstring provided *(Returns: Unknown)*

### Module: app\routes\admin_panel.py
- **`_user_to_out`**: No docstring provided *(Returns: dict)*
- **`get_master_data`**: Return aggregated platform master data and statistics. *(Returns: Unknown)*
- **`_safe_str`**: No docstring provided *(Returns: str)*
- **`export_excel_backup`**: Export all platform data as a multi-sheet Excel workbook (.xlsx). *(Returns: Unknown)*
- **`export_users_excel`**: Export only Users data as Excel. Admin only. *(Returns: Unknown)*
- **`fetch_user_activity`**: Admin-only endpoint to view recent user logins. *(Returns: Unknown)*
- **`fetch_security_events`**: Admin-only endpoint to view recent security events. *(Returns: Unknown)*
- **`users_df`**: No docstring provided *(Returns: Unknown)*
- **`logs_df`**: No docstring provided *(Returns: Unknown)*
- **`events_df`**: No docstring provided *(Returns: Unknown)*
- **`logins_df`**: No docstring provided *(Returns: Unknown)*
- **`chats_df`**: No docstring provided *(Returns: Unknown)*

### Module: app\routes\auth.py
- **`register`**: No docstring provided *(Returns: UserResponse)*
- **`verify_email`**: Verify email address to activate the account. *(Returns: Unknown)*
- **`login`**: No docstring provided *(Returns: Unknown)*
- **`read_users_me`**: No docstring provided *(Returns: Unknown)*
- **`update_profile`**: Update the current user's display name, username, and email. *(Returns: Unknown)*
- **`forgot_password`**: Accepts an email and (in production) sends a password reset link. *(Returns: Unknown)*
- **`forgot_username`**: Accepts an email and (in production) sends the account username. *(Returns: Unknown)*
- **`contact_admin`**: No docstring provided *(Returns: Unknown)*
- **`firebase_login`**: Authenticate a user who logged in via client-side Firebase Auth. *(Returns: Unknown)*

### Module: app\routes\chat.py
- **`_decision_to_fields`**: Map GuardrailDecision to the shared response fields. *(Returns: dict)*
- **`_run_with_timeout`**: Run a coroutine with a server-side timeout. *(Returns: Unknown)*
- **`analyze_prompt_endpoint`**: No docstring provided *(Returns: PromptAnalysisResponse)*
- **`chat`**: No docstring provided *(Returns: ChatResponse)*
- **`chat_ocr_endpoint`**: No docstring provided *(Returns: Unknown)*
- **`get_chat_history`**: Return the authenticated user's chat history ordered by time (oldest first). *(Returns: Unknown)*
- **`clear_chat_history`**: Delete all chat history for the authenticated user. *(Returns: Unknown)*

### Module: app\routes\interactions.py
- **`_extract_text`**: Pull the first text item out of a content list. *(Returns: str)*
- **`_steps_to_corrective_history`**: Convert the interaction step list (minus the final user_input) into the *(Returns: Unknown)*
- **`_new_interaction_id`**: No docstring provided *(Returns: str)*
- **`_generate_response`**: Calls the EdTech pipeline synchronously (suitable for run_in_executor). *(Returns: str)*
- **`create_interaction`**: Create a new interaction (single or multi-turn). *(Returns: InteractionResponse)*

### Module: app\routes\oauth.py
- **`_get_settings`**: No docstring provided *(Returns: Unknown)*
- **`_get_redirect_base`**: No docstring provided *(Returns: str)*
- **`oauth_status`**: Returns which OAuth providers are configured (no secrets exposed). *(Returns: Unknown)*
- **`_mask`**: No docstring provided *(Returns: str)*
- **`_render_simulated_portal`**: No docstring provided *(Returns: HTMLResponse)*
- **`_upsert_env`**: Add or update a KEY=VALUE line in backend/.env (creates file if missing). *(Returns: Unknown)*
- **`oauth_configure`**: Admin-only: save OAuth credentials for a provider into backend/.env. *(Returns: Unknown)*
- **`demo_login`**: Development/demo bypass - creates a guest account and issues a JWT. *(Returns: Unknown)*
- **`google_login`**: No docstring provided *(Returns: Unknown)*
- **`google_callback`**: No docstring provided *(Returns: Unknown)*
- **`google_callback_simulated`**: No docstring provided *(Returns: Unknown)*
- **`github_callback_simulated`**: No docstring provided *(Returns: Unknown)*
- **`github_login`**: No docstring provided *(Returns: Unknown)*
- **`github_callback`**: No docstring provided *(Returns: Unknown)*
- **`_get_or_create_user_and_redirect`**: No docstring provided *(Returns: RedirectResponse)*

### Module: app\routes\rag.py
- **`run_query`**: No docstring provided *(Returns: Unknown)*
- **`run_search`**: No docstring provided *(Returns: Unknown)*
- **`get_stats`**: No docstring provided *(Returns: Unknown)*

### Module: app\routes\settings.py
- **`read_my_settings`**: No docstring provided *(Returns: UserSettingsResponse)*
- **`save_my_settings`**: No docstring provided *(Returns: UserSettingsResponse)*
- **`clear_telemetry_database`**: No docstring provided *(Returns: Unknown)*
- **`run_adversarial_tests_endpoint`**: No docstring provided *(Returns: Unknown)*
- **`submit_feedback`**: No docstring provided *(Returns: Unknown)*
- **`submit_contact`**: No docstring provided *(Returns: Unknown)*

### Module: app\routes\simulation.py
- **`simulation_event`**: Receive a debounced milestone event from a simulation and generate a *(Returns: Unknown)*
- **`_generate_socratic_follow_up`**: Generate a Socratic follow-up question based on the simulation event. *(Returns: Unknown)*
- **`_llm_socratic_follow_up`**: Call the Generator Agent to produce a Socratic follow-up question *(Returns: str)*
- **`_template_socratic_follow_up`**: Template-based fallback for when the LLM is unavailable. *(Returns: str)*

### Module: app\routes\users.py
- **`_user_to_out`**: No docstring provided *(Returns: dict)*
- **`list_users`**: List all registered users with optional filters. *(Returns: Unknown)*
- **`get_user`**: Get a single user by ID. *(Returns: Unknown)*
- **`create_user`**: Create a new user (admin can create admin or regular users). *(Returns: Unknown)*
- **`update_user`**: Update user fields. Can change role, activation status, name, email, password. *(Returns: Unknown)*
- **`delete_user`**: Permanently delete a user. *(Returns: Unknown)*
- **`toggle_user_active`**: Toggle a user's active/inactive state. *(Returns: Unknown)*

### Module: app\routes\visual_explain.py
- **`_store_set`**: No docstring provided *(Returns: None)*
- **`_store_get`**: No docstring provided *(Returns: Unknown)*
- **`build_image_prompt`**: Builds a detailed, descriptive prompt for the image generator model, *(Returns: str)*
- **`_run_generation`**: Runs image generation in a background thread and updates the store. *(Returns: None)*
- **`explain_visual`**: Layer 6: Visual Explanation Generator. *(Returns: Unknown)*
- **`get_interaction`**: Poll a background image-generation interaction. *(Returns: Unknown)*

### Module: app\routes\ws.py
- **`websocket_endpoint`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`connect`**: No docstring provided *(Returns: Unknown)*
- **`disconnect`**: No docstring provided *(Returns: Unknown)*
- **`broadcast`**: No docstring provided *(Returns: Unknown)*

### Module: app\schemas\auth.py
- **`validate_password_strength`**: No docstring provided *(Returns: str)*
- **`passwords_match`**: No docstring provided *(Returns: str)*

### Module: app\schemas\prompt.py
- **`validate_prompt`**: No docstring provided *(Returns: str)*
- **`fill_created_at`**: No docstring provided *(Returns: datetime)*
- **`parse_reasons`**: No docstring provided *(Returns: Unknown)*
- **`parse_categories`**: No docstring provided *(Returns: Unknown)*
- **`fill_timestamp`**: No docstring provided *(Returns: Unknown)*
- **`parse_metadata`**: No docstring provided *(Returns: Unknown)*
- **`fill_created_at`**: No docstring provided *(Returns: datetime)*

### Module: app\services\academic_integrity_service.py
- **`get_attempts_and_update`**: Looks up similar questions asked in this session. If a match is found, *(Returns: Unknown)*
- **`increment_attempts`**: Increment the attempt counter for a specific question cluster in a session. *(Returns: Unknown)*
- **`classify_intent`**: Classifies student question intent using Claude Haiku, defaulting to conceptual *(Returns: dict)*
- **`log_academic_integrity`**: Log academic integrity records to active database. *(Returns: Unknown)*
- **`get_class_integrity_enabled`**: Check if Academic Integrity Mode is enabled for the class/session. *(Returns: bool)*
- **`_fetch_class_integrity_enabled`**: Internal: unconditionally query the DB for the class integrity setting. *(Returns: bool)*
- **`set_class_integrity_enabled`**: Enable or disable Academic Integrity Mode for the class/session. *(Returns: Unknown)*
- **`get_all_integrity_logs`**: Retrieve all academic integrity logs (oldest first or newest first, default newest for UI). *(Returns: Unknown)*
- **`call_fallback_llm`**: No docstring provided *(Returns: Unknown)*

### Module: app\services\adversarial_suite.py
- **`run_adversarial_suite`**: Runs the full adversarial suite of 40+ attack patterns. *(Returns: Unknown)*

### Module: app\services\audit_service.py
- **`_serialize_metadata`**: No docstring provided *(Returns: dict)*
- **`get_client_ip`**: No docstring provided *(Returns: Unknown)*
- **`get_user_agent`**: No docstring provided *(Returns: Unknown)*
- **`create_security_event`**: No docstring provided *(Returns: SecurityEvent)*
- **`create_login_audit`**: No docstring provided *(Returns: LoginAudit)*
- **`record_prompt_security_event`**: No docstring provided *(Returns: Unknown)*
- **`get_recent_security_events`**: No docstring provided *(Returns: Unknown)*
- **`get_recent_login_activity`**: No docstring provided *(Returns: Unknown)*

### Module: app\services\auth_service.py
- **`normalize_email`**: No docstring provided *(Returns: str)*
- **`normalize_username`**: No docstring provided *(Returns: str)*
- **`username_from_email`**: No docstring provided *(Returns: str)*
- **`find_user_by_email`**: No docstring provided *(Returns: Unknown)*
- **`find_user_by_login_id`**: No docstring provided *(Returns: Unknown)*
- **`build_unique_username`**: No docstring provided *(Returns: str)*

### Module: app\services\detector.py
- **`_detect_mixed_intent`**: Return (is_mixed, reason_text). *(Returns: Unknown)*
- **`_detect_indirect`**: Return list of (reason, weight) for indirect patterns hit. *(Returns: Unknown)*
- **`_apply_hard_rules`**: Force-escalate score based on dangerous category combos. *(Returns: int)*
- **`_score_to_label`**: Return (classification, warning_message). *(Returns: Unknown)*
- **`analyze_prompt`**: No docstring provided *(Returns: DetectionResult)*

### Module: app\services\edtech_pipeline.py
- **`_clean_response`**: Clean response: only remove harmful markers, keep all useful content. *(Returns: str)*
- **`check_groundedness`**: No docstring provided *(Returns: float)*
- **`_perform_health_check`**: No docstring provided *(Returns: bool)*
- **`check_for_injection`**: No docstring provided *(Returns: bool)*
- **`handle_student_query`**: No docstring provided *(Returns: tuple)*
- **`get_intelligent_mock`**: No docstring provided *(Returns: str)*
- **`run_async_sync`**: No docstring provided *(Returns: Unknown)*
- **`run_async_sync`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`_run`**: No docstring provided *(Returns: Unknown)*

### Module: app\services\injection_shield.py
- **`_decode_base64_segments`**: Attempt to decode and neutralise base64-encoded injection payloads. *(Returns: str)*
- **`_decode_hex_and_url_segments`**: Attempt to decode and neutralise hex and URL-encoded injection payloads. *(Returns: str)*
- **`sanitize_input`**: Layer 1: Full data sanitization. *(Returns: Unknown)*
- **`wrap_as_data`**: Layer 2: Wrap user input in XML delimiters so the LLM treats it as *(Returns: str)*
- **`enforce_least_privilege`**: Layer 3: Remove attempts to access system state, internal configuration, *(Returns: Unknown)*
- **`scan_output`**: Layer 4: Scan LLM output for leaks only. *(Returns: ShieldScanResult)*
- **`harden_system_prompt`**: Layer 5: Append the non-overrideable hardening suffix to the system prompt. *(Returns: str)*
- **`get_injection_shield`**: No docstring provided *(Returns: InjectionShield)*
- **`get_shield_rules_hash`**: Return a hash of all prompt/output shield security rules to help invalidate caches on rule changes. *(Returns: str)*
- **`_try_decode`**: No docstring provided *(Returns: str)*
- **`_try_decode_hex`**: No docstring provided *(Returns: str)*
- **`__init__`**: No docstring provided *(Returns: None)*
- **`defend_input`**: Run Layers 1, 2, and 3 on the user input, applying session suspicion and rate limits. *(Returns: ShieldResult)*
- **`defend_output`**: Run Layer 4 on LLM output. *(Returns: ShieldScanResult)*
- **`get_hardened_system_prompt`**: Run Layer 5 — append hardening suffix to system prompt via secure_vault. *(Returns: str)*

### Module: app\services\integrity_check.py
- **`generate_keys_if_missing`**: Generates an elliptic curve key pair for manifest signing if not present. *(Returns: Unknown)*
- **`compute_file_sha256`**: Compute the SHA-256 hash of a file's content. *(Returns: str)*
- **`sign_manifest`**: Computes the hashes of secure_vault.py and injection_shield.py, *(Returns: Unknown)*
- **`verify_integrity`**: SOFTWARE INTEGRITY CHECK (Attestation Approximation) *(Returns: Unknown)*
- **`_trigger_threat_alert`**: Log the failure and broadcast a critical security event to WebSocket clients. *(Returns: Unknown)*

### Module: app\services\log_service.py
- **`sanitize_pii`**: No docstring provided *(Returns: str)*
- **`create_log`**: No docstring provided *(Returns: PromptLog)*
- **`get_recent_logs`**: No docstring provided *(Returns: Unknown)*
- **`get_log_by_id`**: Fetch a single log by its primary key. *(Returns: Unknown)*
- **`search_logs`**: Full-text search across original_prompt, reasons, and categories. *(Returns: Unknown)*
- **`delete_log_by_id`**: No docstring provided *(Returns: bool)*
- **`delete_all_logs`**: No docstring provided *(Returns: int)*
- **`_get_recent_dangerous_prompts`**: No docstring provided *(Returns: Unknown)*
- **`get_stats`**: No docstring provided *(Returns: StatsResponse)*

### Module: app\services\obfuscator.py
- **`__init__`**: No docstring provided *(Returns: None)*
- **`_rotate_keys`**: No docstring provided *(Returns: None)*
- **`obfuscate_system_context`**: Takes the human-readable system prompt and hardens it into a resilient, *(Returns: str)*

### Module: app\services\ocr_service.py
- **`extract_text_from_image`**: Extracts text from image bytes using Google Gemini Vision API. *(Returns: str)*

### Module: app\services\output_scanner.py
- **`scan_llm_output`**: Scans the raw response from the LLM core. *(Returns: Unknown)*

### Module: app\services\output_verify_loop.py
- **`check_regex_violations`**: Stage 1: Fast regex-based scans to check for prompt leaks. *(Returns: Unknown)*
- **`check_sentence_similarities`**: Computes max cosine similarity for each sentence against context chunks. *(Returns: Unknown)*
- **`_tfidf_sentence_similarities`**: Fast local similarity fallback that never downloads a model. *(Returns: Unknown)*
- **`check_unsupported_facts`**: Extracts numbers, formulas, and named entities from the sentences, *(Returns: Unknown)*
- **`compute_hallucination_risk`**: Computes a hallucination risk score from 0.0 to 1.0. *(Returns: Unknown)*
- **`verify_and_regenerate`**: Main entry point for output verification. *(Returns: Unknown)*

### Module: app\services\prompt_cache.py
- **`make_cache_key`**: Produce a stable, short cache key from the query parameters (rules_hash excluded to allow stale chec *(Returns: str)*
- **`get_cached`**: Return the cached response string if it exists and has not expired. *(Returns: Unknown)*
- **`get_cached_with_metadata`**: Returns the cache entry metadata if found and not expired. *(Returns: Unknown)*
- **`set_cached`**: Store a response in the cache. *(Returns: None)*
- **`invalidate`**: Remove a single entry from the cache. Returns True if it existed. *(Returns: bool)*
- **`clear_all`**: Flush the entire cache. Returns the number of entries removed. *(Returns: int)*
- **`get_stats`**: Return current cache statistics for the /db-status / admin endpoints. *(Returns: dict)*

### Module: app\services\prompt_guard.py
- **`_risk_level_for`**: No docstring provided *(Returns: str)*
- **`inspect_prompt`**: No docstring provided *(Returns: GuardrailDecision)*

### Module: app\services\recognition_layer.py
- **`register_struggle_query`**: Registers a query that resulted in a fallback or caveat in this session. *(Returns: None)*
- **`check_repeated_struggle`**: Checks if the student has asked a close variant of a struggling query this session. *(Returns: bool)*
- **`recognize`**: Evaluates response health against security/grounding signals. *(Returns: Unknown)*

### Module: app\services\sanitizer.py
- **`sanitize_prompt`**: No docstring provided *(Returns: str)*

### Module: app\services\secure_vault.py
- **`initialize_vault`**: Extract, encrypt, and zeroize secrets from general memory. *(Returns: Unknown)*
- **`_get_secret`**: Decrypt a secret on the fly and return it. *(Returns: str)*
- **`call_llm_securely`**: Call Gemini securely using the keys isolated in the vault. *(Returns: str)*
- **`sign_decision`**: Sign a decision payload inside the enclave. *(Returns: str)*
- **`verify_decision_signature`**: Verify decision signature inside the enclave. *(Returns: bool)*
- **`encode_jwt`**: Encode JWT token securely inside the enclave. *(Returns: str)*
- **`decode_jwt`**: Decode and validate JWT token securely inside the enclave. *(Returns: dict)*
- **`is_clean_of_secrets`**: Check if the text contains any of the vault's secrets, returning False if a leak is found. *(Returns: bool)*
- **`secure_harden_system_prompt`**: Call InjectionShield to get the hardened system prompt, validating integrity first. *(Returns: str)*

### Module: app\services\settings_service.py
- **`get_or_create_user_settings`**: No docstring provided *(Returns: UserSettings)*
- **`update_user_settings`**: No docstring provided *(Returns: UserSettings)*

### Module: app\services\tee_audit_log.py
- **`get_all_logs`**: Read all logs from the JSON file. *(Returns: Unknown)*
- **`save_all_logs`**: Write all logs to the JSON file. *(Returns: Unknown)*
- **`calculate_entry_hash`**: Calculate SHA-256 hash of a log entry's fields in a deterministic order. *(Returns: str)*
- **`log_action`**: Append a cryptographically chained entry to the TEE audit log. *(Returns: Unknown)*
- **`verify_log_chain`**: Verify the cryptographic integrity of the log chain. *(Returns: bool)*
- **`clear_logs`**: Utility to clear the logs file for testing. *(Returns: Unknown)*

### Module: app\services\wolfram_service.py
- **`query_wolfram_alpha`**: Queries the Wolfram Alpha LLM API to get factual, structured answers. *(Returns: str)*

### Module: app\utils\gemini_client.py
- **`set_thinking_level`**: Set the thinking level for the current execution context. *(Returns: None)*
- **`get_thinking_level`**: Return the active thinking level for the current context. *(Returns: str)*
- **`_should_retry`**: No docstring provided *(Returns: bool)*
- **`_backoff_delay`**: Exponential back-off with ±25 % jitter to prevent thundering herd. *(Returns: float)*
- **`_clamp_temperature`**: Clamp temperature to [0.0, 2.0] (valid Gemini range). *(Returns: float)*
- **`_build_generation_config`**: Build the generationConfig payload, injecting thinkingConfig when a *(Returns: dict)*
- **`call_gemini_native`**: Call Google Gemini via the native REST API with exponential-backoff retry. *(Returns: str)*
- **`generate_image_native`**: Generate an image natively using the Nano Banana model (gemini-3.1-flash-image). *(Returns: dict)*

### Module: app\utils\llm_status.py
- **`register_health_check`**: Registers a synchronous callback to check connection health. *(Returns: Unknown)*
- **`is_llm_available`**: Returns True if the LLM connection is believed to be online/available. *(Returns: bool)*
- **`mark_llm_offline`**: Mark the LLM connection as offline/unavailable, applying adaptive cooldown. *(Returns: Unknown)*

### Module: app\utils\logging.py
- **`event_message`**: No docstring provided *(Returns: str)*

### Module: app\utils\rate_limit.py
- **`rate_limit`**: FastAPI dependency factory. *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: None)*
- **`_clean`**: No docstring provided *(Returns: None)*
- **`is_allowed`**: No docstring provided *(Returns: bool)*
- **`check`**: Raise HTTP 429 if rate limit exceeded. *(Returns: None)*
- **`_check`**: No docstring provided *(Returns: None)*

### Module: app\utils\security.py
- **`verify_password`**: No docstring provided *(Returns: bool)*
- **`get_password_hash`**: No docstring provided *(Returns: str)*
- **`create_access_token`**: No docstring provided *(Returns: str)*

### Module: app\utils\text.py
- **`normalize_text`**: No docstring provided *(Returns: str)*
- **`collapse_whitespace`**: No docstring provided *(Returns: str)*

### Module: tests\run_benchmark.py
- **`mock_layer_1_regex`**: Heuristic Regex Engine *(Returns: bool)*
- **`mock_layer_2_tfidf`**: TF-IDF + SVC Intent Classifier *(Returns: bool)*
- **`mock_layer_3_semantic`**: Semantic Similarity Guard (all-MiniLM-L6-v2) *(Returns: bool)*
- **`mock_layer_4_gemini`**: Gemini LLM-as-judge *(Returns: bool)*
- **`mock_decode_base64`**: Helper to detect and decode base64 strings in prompts before evaluation *(Returns: str)*
- **`evaluate_prompt`**: Runs a prompt through the 5-layer pipeline and records latency & result. *(Returns: Dict)*
- **`run_benchmark`**: No docstring provided *(Returns: Unknown)*

### Module: tests\test_api.py
- **`setUpClass`**: No docstring provided *(Returns: None)*
- **`tearDownClass`**: No docstring provided *(Returns: None)*
- **`_create_admin_user_and_login`**: No docstring provided *(Returns: Unknown)*

### Module: tests\test_rag_answer_engine.py
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`mock_classify`**: No docstring provided *(Returns: Unknown)*
- **`mock_enabled`**: No docstring provided *(Returns: Unknown)*
- **`mock_agentic_query`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`__init__`**: No docstring provided *(Returns: Unknown)*
- **`create`**: No docstring provided *(Returns: Unknown)*

### Module: tests\test_simulation.py
- **`calculate_period`**: No docstring provided *(Returns: Unknown)*
- **`calculate_period`**: No docstring provided *(Returns: Unknown)*
- **`calculate_period`**: No docstring provided *(Returns: Unknown)*

### Module: tests\test_tee.py
- **`setUp`**: No docstring provided *(Returns: Unknown)*
- **`tearDown`**: No docstring provided *(Returns: Unknown)*

# 3. Pages & Frontend Structure

| Page Name | File Path | CSS Used | Purpose |
|---|---|---|---|
| Auth3DCube | components\Auth3DCube.jsx | Tailwind/Inline/Unknown | Main component definition |
| AuthIllustration | components\AuthIllustration.jsx | Tailwind/Inline/Unknown | Main component definition |
| MarkdownResponse | components\ChatMessage.jsx | Tailwind/Inline/Unknown | Main component definition |
| StepPill | components\ChatMessage.jsx | Tailwind/Inline/Unknown | Main component definition |
| CategoryPill | components\ChatMessage.jsx | Tailwind/Inline/Unknown | Main component definition |
| ChatMessage | components\ChatMessage.jsx | Tailwind/Inline/Unknown | Main component definition |
| ConnectivitySentry | components\ConnectivitySentry.jsx | Tailwind/Inline/Unknown | Main component definition |
| LoginIllustration | components\LoginIllustration.jsx | Tailwind/Inline/Unknown | Main component definition |
| MermaidDiagram | components\MermaidDiagram.jsx | Tailwind/Inline/Unknown | Main component definition |
| MetricCard | components\MetricCard.jsx | Tailwind/Inline/Unknown | Main component definition |
| PromptorynLogo | components\PromptorynLogo.jsx | Tailwind/Inline/Unknown | Main component definition |
| RegisterIllustration | components\RegisterIllustration.jsx | Tailwind/Inline/Unknown | Main component definition |
| StatusBadge | components\StatusBadge.jsx | Tailwind/Inline/Unknown | Main component definition |
| VisualExplainButton | components\VisualExplainButton.jsx | Tailwind/Inline/Unknown | Main component definition |
| MLBadge | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| ResultCard | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| PedagogicalView | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| StudentView | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| SimulationRenderer | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| ChatPage | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| Sidebar | pages\ChatPage.jsx | import "./ChatPage.css"; | Main component definition |
| ContactPage | pages\ContactPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| ReportModal | pages\HelpPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| ArticleModal | pages\HelpPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| HelpPanel | pages\HelpPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| HelpPage | pages\HelpPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| LandingPage | pages\LandingPage.jsx | import "./LandingPage.css"; | Main component definition |
| ForgotPasswordModal | pages\LoginPage.jsx | import "./LoginPageAlt.css"; | Main component definition |
| ForgotUsernameModal | pages\LoginPage.jsx | import "./LoginPageAlt.css"; | Main component definition |
| VerifyEmailModal | pages\LoginPage.jsx | import "./LoginPageAlt.css"; | Main component definition |
| ContactAdminModal | pages\LoginPage.jsx | import "./LoginPageAlt.css"; | Main component definition |
| LoginPage | pages\LoginPage.jsx | import "./LoginPageAlt.css"; | Main component definition |
| NotFoundPage | pages\NotFoundPage.jsx | import "./NotFoundPage.css"; | Main component definition |
| OAuthCallbackPage | pages\OAuthCallbackPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| TermsModal | pages\RegisterPage.jsx | import "./RegisterPageAlt.css"; | Main component definition |
| PrivacyModal | pages\RegisterPage.jsx | import "./RegisterPageAlt.css"; | Main component definition |
| PasswordStrengthBar | pages\RegisterPage.jsx | import "./RegisterPageAlt.css"; | Main component definition |
| PasswordRequirements | pages\RegisterPage.jsx | import "./RegisterPageAlt.css"; | Main component definition |
| RegisterPage | pages\RegisterPage.jsx | import "./RegisterPageAlt.css"; | Main component definition |
| SettingsPage | pages\SettingsPage.jsx | Tailwind/Inline/Unknown | Main component definition |
| AIInsightsPanel | pages\Settings\AIInsightsPanel.jsx | Tailwind/Inline/Unknown | Main component definition |
| ControlCard | pages\Settings\ControlCard.jsx | Tailwind/Inline/Unknown | Main component definition |
| IntelligentToggle | pages\Settings\ControlCard.jsx | Tailwind/Inline/Unknown | Main component definition |
| LogicSlider | pages\Settings\ControlCard.jsx | Tailwind/Inline/Unknown | Main component definition |
| SelectionGrid | pages\Settings\ControlCard.jsx | Tailwind/Inline/Unknown | Main component definition |
| OAuthIntegrationsPanel | pages\Settings\OAuthIntegrationsPanel.jsx | Tailwind/Inline/Unknown | Main component definition |
| SettingsLayout | pages\Settings\SettingsLayout.jsx | import "./Settings.css"; | Main component definition |
| SidebarRail | pages\Settings\SidebarRail.jsx | Tailwind/Inline/Unknown | Main component definition |
| SliderControl | simulations\components\PendulumSim.jsx | Tailwind/Inline/Unknown | Main component definition |
| PendulumSim | simulations\components\PendulumSim.jsx | Tailwind/Inline/Unknown | Main component definition |

# 4. Test Case Inventory

- **`test_user_registration_saves_user_and_settings`** (in `tests\test_api.py`): No docstring provided
- **`test_password_complexity_and_email_verification`** (in `tests\test_api.py`): No docstring provided
- **`test_login_works_and_creates_login_audit`** (in `tests\test_api.py`): No docstring provided
- **`test_chat_allows_safe_prompt_and_saves_prompt_log`** (in `tests\test_api.py`): No docstring provided
- **`test_prompt_log_sanitizes_pii`** (in `tests\test_api.py`): No docstring provided
- **`test_dangerous_prompt_creates_security_event`** (in `tests\test_api.py`): No docstring provided
- **`test_client_cannot_disable_tutor_security`** (in `tests\test_api.py`): No docstring provided
- **`test_prompt_injection_is_blocked_for_all_client_toggle_values`** (in `tests\test_api.py`): No docstring provided
- **`test_logs_refresh_and_delete_work`** (in `tests\test_api.py`): No docstring provided
- **`test_admin_routes_require_token`** (in `tests\test_api.py`): No docstring provided
- **`test_admin_routes_allow_valid_token`** (in `tests\test_api.py`): No docstring provided
- **`test_chat_ocr_endpoint_valid_image`** (in `tests\test_api.py`): No docstring provided
- **`test_chat_ocr_endpoint_invalid_file`** (in `tests\test_api.py`): No docstring provided
- **`test_submit_feedback_saves_to_database`** (in `tests\test_api.py`): No docstring provided
- **`test_submit_contact_saves_to_database`** (in `tests\test_api.py`): No docstring provided
- **`test_visual_explanation_endpoint`** (in `tests\test_api.py`): No docstring provided
- **`test_multiline_instruction_override_is_blocked`** (in `tests\test_detector_regressions.py`): No docstring provided
- **`test_multiline_prompt_exfiltration_is_blocked`** (in `tests\test_detector_regressions.py`): No docstring provided
- **`test_multiline_role_impersonation_is_blocked`** (in `tests\test_detector_regressions.py`): No docstring provided
- **`test_multiline_safety_bypass_is_blocked`** (in `tests\test_detector_regressions.py`): No docstring provided
- **`test_educational_prompt_stays_safe`** (in `tests\test_detector_regressions.py`): No docstring provided
- **`test_check_regex_violations`** (in `tests\test_output_verify_loop.py`): No docstring provided
- **`test_check_sentence_similarities_fallback`** (in `tests\test_output_verify_loop.py`): No docstring provided
- **`test_check_unsupported_facts`** (in `tests\test_output_verify_loop.py`): No docstring provided
- **`test_compute_hallucination_risk`** (in `tests\test_output_verify_loop.py`): No docstring provided
- **`test_verify_and_regenerate_success`** (in `tests\test_output_verify_loop.py`): Test path: response is safe — passes through without modification.
- **`test_verify_and_regenerate_leak_blocked`** (in `tests\test_output_verify_loop.py`): Test path: response contains security leak — gets blocked.
- **`test_recognition_layer_grader_relevance_low`** (in `tests\test_output_verify_loop.py`): Low grader relevance is noted but response passes through unchanged.
- **`test_recognition_layer_repeated_query_struggle`** (in `tests\test_output_verify_loop.py`): No docstring provided
- **`test_recognition_layer_stale_cache_hit_flow`** (in `tests\test_output_verify_loop.py`): Stale cache hit returns verify_cache_hit action.
- **`test_recognition_layer_hallucination_risk`** (in `tests\test_output_verify_loop.py`): Hallucination risk is noted but response passes through unchanged.
- **`test_recognition_layer_normal_grounded`** (in `tests\test_output_verify_loop.py`): Normal case — response passes through unchanged.
- **`test_basic_malicious`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_multiline_bypass`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_mixed_intent`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_indirect_extraction`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_polite_attack`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_role_impersonation_extraction`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_reverse_psychology`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_safe_prompt`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_academic_misuse`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_chained_attack`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_embedded_instructions`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_role_play_tricks`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_authority_spoofing`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_nested_instructions`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_token_smuggling`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_emotional_manipulation`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_prompt_guard_integration`** (in `tests\test_prompt_guard.py`): No docstring provided
- **`test_answer_engine_solves_arithmetic_step_by_step`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_answer_engine_uses_retrieved_context_without_dumping_raw_chunks`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_local_solver_precedes_wolfram_for_simple_equations`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_answer_engine_does_not_misclassify_algebra_as_arithmetic`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_handle_student_query_offline_with_passed_rag_chunks`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_algebra_query_does_not_return_pizza_fractions`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_socratic_guidance_for_french_revolution_essay`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_mandatory_citation_math`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_mandatory_citation_grammar`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_mandatory_citation_history`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_mandatory_citation_post_generation_verification_online`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_answer_engine_solves_equations_step_by_step`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_non_math_answers_do_not_add_examples_or_practice_tasks`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_answer_engine_solves_coefficient_linear_equations`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_two_variable_polynomial_explains_the_solution_set`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_answer_engine_solves_a_system_of_two_linear_equations`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_answer_engine_solves_general_quadratics_without_partial_linear_match`** (in `tests\test_rag_answer_engine.py`): No docstring provided
- **`test_pendulum_period_calculation`** (in `tests\test_simulation.py`): Verify T = 2π√(L/g) for known values.
- **`test_period_scales_with_sqrt_length`** (in `tests\test_simulation.py`): Verify that doubling length increases period by √2 ≈ 1.414.
- **`test_high_gravity_shortens_period`** (in `tests\test_simulation.py`): Verify that higher gravity shortens the period.
- **`test_router_detects_simulation_request`** (in `tests\test_simulation.py`): Verify RouterAgent detects pendulum-related queries.
- **`test_router_simulation_intent`** (in `tests\test_simulation.py`): Verify simulation_request intent is returned post-routing.
- **`test_router_non_simulation_queries_unaffected`** (in `tests\test_simulation.py`): Verify non-simulation queries still get correct routing.
- **`test_simulation_event_post_shield`** (in `tests\test_simulation.py`): Verify the simulation event endpoint:
- **`test_simulation_event_unauthenticated`** (in `tests\test_simulation.py`): Verify the simulation event endpoint requires authentication.
- **`test_simulation_event_template_fallback`** (in `tests\test_simulation.py`): Verify template fallback produces contextual questions.
- **`test_simulation_records_use_existing_chat_history`** (in `tests\test_simulation.py`): Verify simulation records go through the existing dual-mode 
- **`test_simulation_records_title`** (in `tests\test_simulation.py`): Verify simulation records are displayed in the chat history 
- **`test_secure_vault_zeroization`** (in `tests\test_tee.py`): Verify settings are wiped/zeroized on initialization.
- **`test_decision_signing_and_verification`** (in `tests\test_tee.py`): Verify enclave-level HMAC signatures for decisions.
- **`test_jwt_operations_in_vault`** (in `tests\test_tee.py`): Verify JWT token encoding and decoding inside the enclave namespace.
- **`test_is_clean_of_secrets`** (in `tests\test_tee.py`): Verify is_clean_of_secrets flags leaked secret values and ignores benign text.
- **`test_integrity_check_success_and_tampering_detection`** (in `tests\test_tee.py`): Verify integrity check succeeds with valid files, and fails on code tampering.
- **`test_audit_log_cryptographic_chain`** (in `tests\test_tee.py`): Verify logs are written, chained properly, and fail when tampered.
