## OTIS-Specific Configuration & Communication Flow

### 1. Additional Configuration – MODE
For **OTIS brand**, provide an extra configuration parameter in the GUI:
- **MODE:** Dropdown with options `1`, `2`, `3`, `4`  
- Each mode must have an associated explanation/help text visible to the user.

---

### 2. Heartbeat Mechanism (Multicast UDP)
- Integration utility must send a **multicast UDP heartbeat packet** every **1 second** to:
  - **Target:** DES Server IP Address
  - **Port:** Configurable (default as per OTIS DES specification)
- DES Server will respond with a **list of online DEC (Destination Entry Computer) / Terminal IPs**.

---

### 3. Online/Offline Terminal Status in GUI
- The GUI must update terminal status dynamically:
  - **Green Indicator** → Terminal is online (present in DES server response)
  - **Red Indicator** → Terminal is offline (absent from DES server response)
- Status mapping is based on **DEC/Terminal IP ↔ Floor mapping** defined in the configuration.

---

### 4. MODE Setting Command (Post Online Detection)
- As soon as a DEC/Terminal IP transitions from **offline** to **online**:
  1. Send a **MODE setting command** (configured value) via **unicast UDP** directly to that DEC/Terminal IP.
  2. Ensure the MODE is applied **before any DCS call** is attempted for that terminal.

---

### 5. Live Event–Triggered DCS Call
- On receiving a **COSEC live event** that requires a DCS action:
  - Send a **unicast UDP packet** to the target DEC/Terminal IP.
  - The payload must contain all **brand-specific OTIS protocol fields** necessary for the action.
  - Communication is **direct DEC/Terminal IP → unicast UDP**.

---

### 6. Additional Notes
- Heartbeat and status updates must run in a **background thread** to avoid blocking the GUI.
- The system must handle **packet loss** gracefully (e.g., declare terminal offline only after `n` missed responses).
- All UDP parameters (multicast group, ports, retry thresholds) must be **configurable** in the GUI.
