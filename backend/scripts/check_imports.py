import sys
import os
sys.path.append(os.getcwd())

try:
    print("Attempting to import app.main...")
    from app.main import app
    print("Success importing app.main")
except Exception as e:
    print(f"Error importing app.main: {e}")
    import traceback
    traceback.print_exc()

try:
    print("Attempting to import app.core.security...")
    from app.core import security
    print("Success importing security")
except Exception as e:
    print(f"Error importing security: {e}")
    import traceback
    traceback.print_exc()
