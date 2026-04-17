"""
Customer Churn Analysis - Setup Script

This script sets up the project by:
1. Installing required Python dependencies
2. Creating the database schema
3. Inserting sample data
4. Verifying the setup

Usage:
    python setup.py
"""

import subprocess
import sys
import os


def run_command(command, description, allow_failure=False):
    """Run a command and handle errors."""
    print(f"\n{'=' * 60}")
    print(f"Step: {description}")
    print(f"{'=' * 60}")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        if result.stdout:
            print(result.stdout)
        print(f"[OK] {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        if allow_failure:
            print(f"[WARNING] {description} had issues but continuing...")
            if e.stdout:
                print(e.stdout[:500])  # Limit output to avoid overwhelming
            return True
        else:
            print(f"[ERROR] {description} failed")
            if e.stderr:
                print(f"Error: {e.stderr[:500]}")  # Limit error output
            return False


def main():
    """Main setup process."""
    print("=" * 60)
    print("Customer Churn Analysis - Project Setup")
    print("=" * 60)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    python_dir = os.path.join(base_dir, 'python')

    # Step 1: Install dependencies
    if not run_command(
        f'pip install -r {os.path.join(python_dir, "requirements.txt")}',
        "Installing Python dependencies",
        allow_failure=True  # Allow continuation if packages already installed
    ):
        print("\n❌ Setup failed: Could not install dependencies")
        return 1

    # Step 2: Create database schema
    if not run_command(
        f'cd {python_dir} && python schema.py',
        "Creating database schema"
    ):
        print("\n[ERROR] Setup failed: Could not create database schema")
        return 1

    # Step 3: Insert sample data
    if not run_command(
        f'cd {python_dir} && python insert_data.py',
        "Inserting sample data"
    ):
        print("\n[ERROR] Setup failed: Could not insert sample data")
        return 1

    # Step 4: Verify setup
    if not run_command(
        f'cd {python_dir} && python database_utils.py',
        "Verifying database setup"
    ):
        print("\n[WARNING] Setup completed but verification failed")

    print("\n" + "=" * 60)
    print("[SUCCESS] Setup completed successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run SQL analysis: cd python && python run_queries.py")
    print("2. Start Jupyter notebook: cd python && jupyter notebook churn_analysis.ipynb")
    print("3. Run churn model: cd python && python churn_model.py")
    print("\nFor more information, see README.md")

    return 0


if __name__ == "__main__":
    sys.exit(main())
