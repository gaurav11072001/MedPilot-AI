import os
import sys
import subprocess
import time
import signal
from pathlib import Path

def main():
    root_dir = Path(__file__).resolve().parent
    venv_dir = root_dir / ".venv"
    
    # Resolve python interpreter inside venv
    if sys.platform == "win32":
        python_exe = venv_dir / "Scripts" / "python.exe"
    else:
        python_exe = venv_dir / "bin" / "python"
        
    if not python_exe.exists():
        print(f"Error: Virtual environment python not found at {python_exe}")
        print("Please run package installation first.")
        sys.exit(1)
        
    print("=" * 60)
    print("STARTING AI MEDICAL KNOWLEDGE ASSISTANT")
    print("=" * 60)
    
    processes = []
    
    # 1. Start FastAPI Backend
    print("[START] Launching FastAPI backend on http://localhost:8000...")
    backend_cmd = [
        str(python_exe), 
        "-m", "uvicorn", 
        "backend.app.main:app", 
        "--host", "127.0.0.1", 
        "--port", "8000"
    ]
    
    # On Windows, we run without shell to allow clean subprocess termination
    backend_process = subprocess.Popen(
        backend_cmd,
        cwd=str(root_dir),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )
    processes.append(("Backend", backend_process))
    
    # Wait a moment for backend to initialize
    time.sleep(3)
    
    # 2. Start Streamlit Frontend
    print("[START] Launching Streamlit frontend on http://localhost:8501...")
    frontend_cmd = [
        str(python_exe),
        "-m", "streamlit",
        "run", "frontend/app.py",
        "--server.port", "8501",
        "--server.address", "127.0.0.1"
    ]
    
    frontend_process = subprocess.Popen(
        frontend_cmd,
        cwd=str(root_dir)
    )
    processes.append(("Frontend", frontend_process))
    
    print("\n[PASS] Services running. Press Ctrl+C in this terminal to shut down.")
    print("=" * 60)
    
    # Monitor processes and stream backend logs to console
    try:
        # Set stdout to non-blocking
        if sys.platform == "win32":
            # For Windows, we can read stdout line-by-line safely
            while True:
                line = backend_process.stdout.readline()
                if line:
                    print(f"[Backend] {line.strip()}")
                if backend_process.poll() is not None or frontend_process.poll() is not None:
                    break
                time.sleep(0.1)
        else:
            # Unix non-blocking read
            import selectors
            sel = selectors.DefaultSelector()
            sel.register(backend_process.stdout, selectors.EVENT_READ)
            while True:
                events = sel.select(timeout=0.1)
                for key, mask in events:
                    line = backend_process.stdout.readline()
                    if line:
                        print(f"[Backend] {line.strip()}")
                if backend_process.poll() is not None or frontend_process.poll() is not None:
                    break
    except KeyboardInterrupt:
        print("\n[STOP] Stopping services...")
    finally:
        # Graceful shutdown
        for name, proc in processes:
            if proc.poll() is None:
                print(f"Terminating {name}...")
                if sys.platform == "win32":
                    # On Windows, taskkill is more reliable for shutting down process groups
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    proc.terminate()
                    proc.wait()
        print("[DONE] Services successfully stopped.")

if __name__ == "__main__":
    main()
