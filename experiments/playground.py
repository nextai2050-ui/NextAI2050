import sys
import platform
import datetime

def main():
    print("=" * 40)
    print("   NextAI Experiment Playground   ")
    print("=" * 40)
    
    print(f"Time: {datetime.datetime.now()}")
    print(f"Python Version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    
    print("-" * 40)
    print("Ready to experiment. Import your libraries below!")
    
    # Placeholder for future imports
    # import openai
    # import torch
    # import tensorflow as tf

    print("Done.")

if __name__ == "__main__":
    main()
