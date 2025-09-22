# Project Code Structure

## File Tree

```
config.py
db_config.json
main.py
main.spec
requirements.txt
core/
    cosec_client.py
    dcs_config_manager.py
    fujitec_dcs_client.py
data/
ui/
    live_ui.py
utils/
    mapping_utils.py
        ...
```

---

## Code Structure

### config.py

- **Global Variables**
  - `CONFIG_JSON_PATH`
  - `DB_CREDENTIALS`
  - `TABLES`
  - `POLL_INTERVAL_SECONDS`
  - `LOGGING_ENABLED`
- **Functions**
  - `get_connection_string()`: Builds MSSQL connection string using credentials from `db_config.json`.

---

### db_config.json

- **JSON Configuration**
  - Database credentials for MSSQL connection.

---

### main.py

- **Imports**
  - [`ui.live_ui.DCSConfigGUI`](ui/live_ui.py)
- **Main Execution**
  - Instantiates and runs `DCSConfigGUI` if run as main.

---

### main.spec

- **PyInstaller Specification**
  - Defines build process, data files, hidden imports, and packaging details.

---

### requirements.txt

- **Dependencies**
  - Lists required Python packages.

---

### core/cosec_client.py

- **Imports**
  - `pyodbc`
  - [`config.get_connection_string`](config.py)
  - [`config.TABLES`](config.py)
- **Classes**
  - `CosecClient`
    - **Attributes**
      - `connection`
    - **Methods**
      - `connect()`: Connects to MSSQL database.
      - `close()`: Closes DB connection.
      - `fetch_users()`: Fetches users from DB.
      - `fetch_devices()`: Fetches devices from DB.
      - `fetch_all_device_columns()`: Fetches all columns from devices table.
      - `_execute_query(query)`: Executes SQL query and returns results.

---

### core/dcs_config_manager.py

- **Global Variables**
  - `CONFIG_DIR`
  - `CONFIG_PATTERN`
  - `DEFAULT_BRANDS`
- **Classes**
  - `ConfigManager`
    - **Methods**
      - `__init__()`: Ensures config directory and default brand configs exist.
      - `ensure_default_brand_configs()`: Creates placeholder configs if missing.
      - `_get_config_path(brand)`: Returns config file path for brand.
      - `load_config(brand)`: Loads config for brand.
      - `save_config(brand, config_data)`: Saves config for brand.
      - `delete_config(brand)`: Deletes config for brand.
      - `get_available_brands()`: Lists available brands with configs.

---

### core/fujitec_dcs_client.py

- **Imports**
  - `socket`
  - `struct`
- **Classes**
  - `FujitecDCSClient`
    - **Attributes**
      - `ip`
      - `port`
      - `trans_id`
    - **Methods**
      - `__init__(ip, port)`
      - `_safe_char(val)`: Converts character to ASCII integer.
      - `elevator_call(card_reader_id, user_type, dest_floor, access_floors)`: Sends elevator call packet to DCS.

---

### data/config_fujitec.json, config_kone.json, config_mitsubishi.json, config_otis.json

- **JSON Configuration**
  - Stores DCS brand-specific configuration (IP, port, mappings).

---

### data/user_floor_mappings.json

- **JSON Mapping**
  - Maps user IDs to floor IDs.

---

### ui/live_ui.py

- **Imports**
  - `socket`, `tkinter`, `ttk`, `messagebox`, `re`, `json`, `os`, `threading`, `uuid`, `Queue`, `Empty`, `datetime`
  - [`core.dcs_config_manager.ConfigManager`](core/dcs_config_manager.py)
  - [`core.cosec_client.CosecClient`](core/cosec_client.py)
  - [`core.fujitec_dcs_client.FujitecDCSClient`](core/fujitec_dcs_client.py)
  - [`utils.mapping_utils.build_mid_to_terminal_mapping`](utils/mapping_utils.py)
  - [`utils.mapping_utils.load_user_to_floor_mapping`](utils/mapping_utils.py)
- **Classes**
  - `DCSConfigGUI (tk.Tk)`
    - **Attributes**
      - GUI state variables, config manager, COSEC client, device/user lists, mappings, event queue, etc.
    - **Methods**
      - `__init__()`: Initializes GUI and loads data.
      - `setup_ui()`: Sets up tabs and UI layout.
      - `setup_config_tab()`, `setup_mapping_tab()`, `setup_live_tab()`: Tab-specific UI setup.
      - `start_listener()`, `stop_listener()`, `listen_to_events()`, `handle_client()`, `update_event_display()`: TCP event listener logic.
      - `on_tab_changed(event)`: Handles tab change events.
      - `get_device_options()`: Returns device options for dropdown.
      - `load_floor_ids_from_config()`: Loads floor IDs from config.
      - `load_config_brands()`: Loads available brands.
      - `load_existing_config(event)`: Loads config for selected brand.
      - `add_terminal_row(preset)`: Adds a terminal mapping row.
      - `add_user_row(user, floor_ids, selected_floor)`: Adds a user mapping row.
      - `is_valid_ip(ip)`, `is_valid_port(port)`: Input validation.
      - `save_config()`, `delete_config()`: Save/delete brand config.
      - `save_user_mappings()`, `load_user_mappings()`, `delete_user_mappings()`: User-floor mapping persistence.

---

### utils/mapping_utils.py

- **Imports**
  - `re`
  - `json`
- **Functions**
  - `extract_mid_from_device(device_str)`: Extracts MID from device string.
  - `build_mid_to_terminal_mapping(mappings)`: Builds MID-to-terminal mapping dict.
  - `load_user_to_floor_mapping(user_mapping_file)`: Loads user-floor mapping from file.

---

## Relationships

- [`ui.live_ui.DCSConfigGUI`](ui/live_ui.py) uses:
  - [`core.dcs_config_manager.ConfigManager`](core/dcs_config_manager.py) for config management.
  - [`core.cosec_client.CosecClient`](core/cosec_client.py) for database access.
  - [`core.fujitec_dcs_client.FujitecDCSClient`](core/fujitec_dcs_client.py) for DCS communication.
  - [`utils.mapping_utils`](utils/mapping_utils.py) for mapping utilities.
- [`core.cosec_client.CosecClient`](core/cosec_client.py) depends on [`config.py`](config.py) for DB connection and table config.
- [`core/dcs_config_manager.py`](core/dcs_config_manager.py) manages brand configs in [`data/`](data/).
- [`main.py`](main.py) launches the GUI via [`ui.live_ui.DCSConfigGUI`](ui/live_ui.py)