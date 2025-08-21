import subprocess
import sys

def install_package(package):
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ Failed to install {package}")
        return False

packages = [
    "Django>=4.2.0",
    "djangorestframework>=3.14.0", 
    "django-cors-headers>=4.0.0"
]

print("Installing Django backend dependencies...")
for package in packages:
    install_package(package)

print("\nTesting Django installation...")
try:
    import django
    print(f"✓ Django {django.get_version()} installed successfully")
except ImportError:
    print("✗ Django installation failed")
    
print("Dependencies installation complete!")
