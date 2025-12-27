import subprocess
import sys

# Test running the executable
try:
    result = subprocess.run(
        [r'D:\Sync\selftools\usefulTools\ImageProcessor\dist\ImageProcessor.exe'],
        capture_output=True,
        text=True,
        timeout=5
    )
    
    print("Return Code:", result.returncode)
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)
    
    # Check if the executable is running by trying to list processes
    if sys.platform == 'win32':
        process_result = subprocess.run(
            ['tasklist', '/fi', 'imagename eq ImageProcessor.exe'],
            capture_output=True,
            text=True
        )
        print("Process List:", process_result.stdout)
        
        if "ImageProcessor.exe" in process_result.stdout:
            print("✓ ImageProcessor.exe is running")
        else:
            print("✗ ImageProcessor.exe is not running")
            
except subprocess.TimeoutExpired:
    print("Timeout: The executable is running but not exiting")
    # Check if it's running
    if sys.platform == 'win32':
        process_result = subprocess.run(
            ['tasklist', '/fi', 'imagename eq ImageProcessor.exe'],
            capture_output=True,
            text=True
        )
        print("Process List:", process_result.stdout)
        
        if "ImageProcessor.exe" in process_result.stdout:
            print("✓ ImageProcessor.exe is running")
        else:
            print("✗ ImageProcessor.exe is not running")
            
except Exception as e:
    print("Error running executable:", e)