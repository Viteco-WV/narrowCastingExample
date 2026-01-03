#!/usr/bin/env python3
"""
Test script om SkySpark connectie te testen
"""
from dotenv import load_dotenv
from pathlib import Path
from config import get_skyspark_config
from phable import open_haxall_client
import sys

# Import conversion functions from main.py
sys.path.insert(0, str(Path(__file__).parent))
from main import convert_grid_to_json, convert_haystack_value

# Load .env
backend_dir = Path(__file__).parent
env_path = backend_dir / ".env"
load_dotenv(dotenv_path=env_path)

try:
    config = get_skyspark_config()
    print(f'Connecting to: {config["uri"]}')
    print(f'Username: {config["username"]}')
    print(f'Axon expr: {config["axon_expr"]}')
    print('-' * 50)
    
    with open_haxall_client(config['uri'], config['username'], config['password']) as client:
        print('✓ Connection successful!')
        result_grid = client.eval(config['axon_expr'])
        print(f'Result type: {type(result_grid)}')
        
        # Check if it's a Grid
        if hasattr(result_grid, 'rows'):
            print(f'Grid has {len(result_grid.rows)} rows')
            if len(result_grid.rows) > 0:
                print(f'First row type: {type(result_grid.rows[0])}')
                print(f'First row: {result_grid.rows[0]}')
        
        # Try to convert
        print('-' * 50)
        print('Converting grid to JSON...')
        json_data = convert_grid_to_json(result_grid)
        print(f'✓ Converted to {len(json_data)} rows')
        
        if len(json_data) > 0:
            print(f'First row keys: {list(json_data[0].keys())}')
            print(f'First row: {json_data[0]}')
            
            # Check if it has the expected structure
            if "poles" in json_data[0] and "amountOfPoles" in json_data[0]:
                print('✓ Data is in correct format (has poles and amountOfPoles)')
                poles = json_data[0].get("poles", [])
                print(f'  Number of poles: {len(poles)}')
                if len(poles) > 0:
                    print(f'  First pole keys: {list(poles[0].keys())}')
            else:
                print('⚠ Data is in old format (needs transformation)')
                print(f'  Available keys: {list(json_data[0].keys())}')
            
except Exception as e:
    print(f'✗ ERROR: {type(e).__name__}: {str(e)}')
    import traceback
    traceback.print_exc()

