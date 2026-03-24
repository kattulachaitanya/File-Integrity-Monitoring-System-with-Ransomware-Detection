# FIM Ransomware Detection System

A Python-based File Integrity Monitoring (FIM) system with built-in ransomware detection capabilities. This tool monitors file changes in real-time, maintains integrity baselines using SHA-256 hashing, and detects potential ransomware attacks through multiple heuristics.

## Features

- **Real-Time File Monitoring**: Uses watchdog library to monitor file system events (create, modify, delete, rename)
- **Integrity Baseline**: Creates and maintains SHA-256 hashes of all files for integrity verification
- **Ransomware Detection**:
  - Suspicious file extension detection (covers major ransomware families)
  - Entropy analysis for encryption detection
  - Bulk modification monitoring for mass file changes
- **Database Storage**: MySQL integration for persistent hash storage
- **Logging**: Comprehensive logging to file and console with timestamps
- **Configurable Thresholds**: Adjustable detection parameters

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd fim_ransomeware
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up MySQL database:
   - Create a database named `fim_db`
   - Update database credentials in `config.py`

## Usage

### Basic Usage
```bash
python main.py
```

This will:
1. Create baseline hashes for all files in the monitored directory
2. Start real-time monitoring
3. Log all file changes and potential threats

### Command Line Options
```bash
python main.py --help
```

## Configuration

Edit `config.py` to customize:
- `MONITOR_PATH`: Directory to monitor
- `MODIFICATION_THRESHOLD`: Number of modifications to trigger alert
- `TIME_WINDOW`: Time window for bulk modification detection
- `ENTROPY_THRESHOLD`: Entropy threshold for encryption detection
- `SUSPICIOUS_EXTENSIONS`: List of suspicious file extensions

## Database Schema

The system uses a MySQL table `files` with columns:
- `path` (VARCHAR): File path
- `hash` (VARCHAR): SHA-256 hash

## Detection Logic

1. **File Changes**: Compares current hash with stored baseline
2. **Extensions**: Checks against known ransomware extensions
3. **Entropy**: Calculates Shannon entropy (>7.5 indicates potential encryption)
4. **Bulk Activity**: Monitors modification frequency within time windows

## Requirements

- Python 3.7+
- MySQL Server
- watchdog==4.0.0
- mysql-connector-python==8.3.0

## Architecture

- `main.py`: Entry point and monitoring orchestration
- `monitor.py`: File system event handling
- `detection_engine.py`: Ransomware detection logic
- `hashing.py`: SHA-256 hash calculation
- `entropy.py`: Entropy analysis
- `database.py`: MySQL operations
- `logger.py`: Logging utilities
- `config.py`: Configuration settings

## Security Notes

- Run with appropriate permissions for file system access
- Monitor sensitive directories carefully
- Regular backup of monitored data recommended
- False positives possible - review alerts manually

## License

MIT License