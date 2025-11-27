#!/usr/bin/env python3
"""
Quick verification script to check if all notebooks are properly set up.
Run this before executing the notebooks to ensure dependencies are available.
"""

import sys

def check_imports():
    """Check if all required packages are installed."""
    required_packages = {
        'torch': 'PyTorch',
        'torchvision': 'TorchVision',
        'numpy': 'NumPy',
        'matplotlib': 'Matplotlib',
        'pandas': 'Pandas'
    }
    
    missing = []
    print("Checking required packages...")
    print("=" * 60)
    
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {name:15} installed")
        except ImportError:
            print(f"✗ {name:15} NOT installed")
            missing.append(package)
    
    print("=" * 60)
    
    if missing:
        print(f"\n❌ Missing packages: {', '.join(missing)}")
        print(f"\nInstall with:")
        print(f"  pip install {' '.join(missing)}")
        return False
    else:
        print("\n✅ All required packages are installed!")
        return True

def check_notebooks():
    """Check if all notebook files exist."""
    import os
    
    notebooks = [
        '00_theory_and_plan.ipynb',
        '01_data_and_models.ipynb',
        '02_training_experiments.ipynb',
        '03_loss_landscape_and_hessian.ipynb'
    ]
    
    print("\nChecking notebook files...")
    print("=" * 60)
    
    all_exist = True
    for nb in notebooks:
        exists = os.path.exists(nb)
        status = "✓" if exists else "✗"
        print(f"{status} {nb}")
        if not exists:
            all_exist = False
    
    print("=" * 60)
    
    if all_exist:
        print("\n✅ All notebook files found!")
    else:
        print("\n❌ Some notebook files are missing!")
    
    return all_exist

def print_instructions():
    """Print execution instructions."""
    print("\n" + "=" * 60)
    print("EXECUTION INSTRUCTIONS")
    print("=" * 60)
    print("""
1. Read the theory:
   jupyter notebook 00_theory_and_plan.ipynb

2. Setup data and models:
   jupyter notebook 01_data_and_models.ipynb
   (Run all cells)

3. Train models:
   jupyter notebook 02_training_experiments.ipynb
   (This will take ~5-10 minutes)

4. Analyze loss landscapes:
   jupyter notebook 03_loss_landscape_and_hessian.ipynb
   (This will take ~10-20 minutes)

Expected total runtime: ~20-30 minutes on CPU

Results will be saved in the 'saved_models/' directory.
""")
    print("=" * 60)

if __name__ == "__main__":
    print("\n🔍 FourKites Assignment - Environment Check")
    print("=" * 60)
    
    # Check imports
    imports_ok = check_imports()
    
    # Check notebooks
    notebooks_ok = check_notebooks()
    
    # Print instructions
    if imports_ok and notebooks_ok:
        print_instructions()
        print("\n🚀 You're ready to go! Start with notebook 00.\n")
        sys.exit(0)
    else:
        print("\n⚠️  Please fix the issues above before proceeding.\n")
        sys.exit(1)
