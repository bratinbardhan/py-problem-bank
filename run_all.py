import os, subprocess, sys

def main():
    ran = 0
    for root, _, files in os.walk('.'):
        for f in sorted(files):
            if f.endswith('.py') and f != 'run_all.py':
                path = os.path.join(root, f)
                subprocess.run([sys.executable, path], check=True, stdout=subprocess.DEVNULL)
                ran += 1
    print(f'Passed {ran} problem scripts.')

if __name__ == '__main__':
    main()
