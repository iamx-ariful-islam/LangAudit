#!/usr/bin/env python3
__author__      = 'Md. Ariful Islam | iamx-ariful-islam'
__description__ = 'LangAudit: Multi-threaded Static Source Code Vulnerability Auditing Framework'
__version__     = '1.0'


import os
import sys
import json
import queue
import threading
from colorama import Fore, Style, init
from argparse import ArgumentParser, RawTextHelpFormatter, ArgumentTypeError

# Initialize colorama for cross-platform color support
init(autoreset=True)


# Global Terminal Layout Anchors
FG, BT, FR, FY, FC, S = Fore.GREEN, Style.BRIGHT, Fore.RED, Fore.YELLOW, Fore.CYAN, Style.RESET_ALL

# Language to Extension Matrix
EXTENSIONS = {
    'python': ['.py'],
    'react':  ['.jsx', '.ts', '.tsx'],
    'php':    ['.php'],
    'node':   ['.js', '.json'],
    'bash':   ['.sh', '.bash'],
    'java':   ['.java', '.jsp', '.jar'],
    'go':     ['.go'],
    'ccpp':   ['.c', '.cpp', '.h', '.hpp', '.cc'],
    'devops': ['dockerfile', '.yaml', '.yml', '.tf', '.conf'],
    'ruby':   ['.rb', '.erb', '.gemspec', 'gemfile'],
    'rust':   ['.rs'],
    'csharp': ['.cs', '.config', '.csproj', '.asax', '.ascx'],
    'swift':  ['.swift'],
    'kotlin': ['.kt', '.kts'],
    'sql':    ['.sql', '.db', '.sqlite']
}

LANG_MAP = {
    "1": "python", "2": "react", "3": "php", "4": "node", "5": "bash",
    "6": "java", "7": "go", "8": "ccpp", "9": "devops", "10": "ruby",
    "11": "rust", "12": "csharp", "13": "swift", "14": "kotlin", "15": "sql"
}

file_queue = queue.Queue()
print_lock = threading.Lock()
SIGNATURES = {}


def banner():
    print( BT + FC + r"     __                      ___             ___ __   ")
    print( BT + FC + r"    / /   ____ _____  ____ _/   | __  ______/ (_) /_  ")
    print( BT + FC + r"   / /   / __ `/ __ \/ __ `/ /| |/ / / / __  / / __/  ")
    print( BT + FC + r"  / /___/ /_/ / / / / /_/ / ___ / /_/ / /_/ / / /_    ")
    print( BT + FC + r" /_____/\__,_/_/ /_/\__, /_/  |_\__,_/\__,_/_/\__/    ")
    print( BT + FC + r"        Source Code/____/Vulnerability Auditing Framework " + f"{FR}v{__version__}{S}\n\n")


def load_signatures():
    global SIGNATURES
    # Get absolute path of signatures.json relative to LangAudit.py script location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    sig_file   = os.path.join(script_dir, "signatures.json")
    
    if not os.path.exists(sig_file):
        print(f"{BT}{FR}[-] Missing target configuration profile : '{sig_file}'{S}")
        sys.exit(1)
    try:
        with open(sig_file, "r", encoding="utf-8") as f:
            SIGNATURES = json.load(f)
    except Exception as e:
        print(f"{BT}{FR}[-] Critical verification error while parsing structural ruleset : {e}{S}")
        sys.exit(1)


def validate_target(path):
    # This will check if both the file and folder exist
    if not os.path.exists(path):
        raise ArgumentTypeError(f"{FR}[-] Target directory path not found : {path}{S}")
    if os.access(path, os.R_OK):
        return os.path.abspath(path)
    else:
        raise ArgumentTypeError(f"{FR}[-] Insufficient read permissions for target path{S}")


def process_file(file_path, lang_type):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.read().splitlines()
        
        header_printed = False
        
        for idx, line in enumerate(lines, start=1):
            for pattern in SIGNATURES.get(lang_type, []):
                if pattern in line:
                    clean_line = line.strip()
                    
                    with print_lock:
                        if not header_printed:
                            print(f"{BT}{FR}[{lang_type.upper()}] {S}{BT}{FG}:: {S}{FY}File(s) {S}{BT}{FC}➔ {S}{file_path}")
                            # 85 characters code column
                            print(f"{BT}{FC}┌──────┬────────────────────────────────┬───────────────────────────────────────────────────────────────────────────────────────┐{S}")
                            print(f"{BT}{FC}│ {FY}LINE{BT}{FC} │ {FY}SIGNATURE{BT}{FC}                      │ {FY}CODE{BT}{FC}                                                                                  │{S}")
                            print(f"{BT}{FC}├──────┼────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────┤{S}")
                            header_printed = True
                        
                        ln_str   = f"{idx}".rjust(4)
                        sig_raw  = f"'{pattern}'"
                        sig_str  = sig_raw[:30].ljust(30)
                        code_raw = clean_line[:85].ljust(85)

                        highlighted_code = code_raw.replace(pattern, f"{FR}{pattern}{S}{FG}")
                        print(f"{BT}{FC}│{S} {ln_str} {BT}{FC}│{S} {FR}{sig_str}{S} {BT}{FC}│{S} {FG}{highlighted_code}{S} {BT}{FC}│{S}")
                        
        if header_printed:
            with print_lock:
                print(f"{BT}{FC}└──────┴────────────────────────────────┴───────────────────────────────────────────────────────────────────────────────────────┘{S}")
                        
    except Exception:
        pass


def worker():
    while not file_queue.empty():
        try:
            file_path, lang_type = file_queue.get_nowait()
            process_file(file_path, lang_type)
            file_queue.task_done()
        except queue.Empty:
            break


def run_scanner(target_path, language, threads_count):
    print(f"\n[*] Target Path   : {BT}{FY}{target_path}")
    print(f"[*] Audit Profile : {language.upper()}")
    print(f"[*] Thread Worker : {threads_count}{S}\n")
    
    # If the input is directly a file
    if os.path.isfile(target_path):
        filename_lower = os.path.basename(target_path).lower()
        dot_ext = os.path.splitext(filename_lower)[1]
        
        is_match = False
        for target_ext in EXTENSIONS[language]:
            if target_ext.startswith('.'):
                if dot_ext == target_ext:
                    is_match = True
                    break
            else:
                if target_ext in filename_lower:
                    is_match = True
                    break
                    
        if is_match:
            file_queue.put((target_path, language))
            
    # If the input is a folder
    elif os.path.isdir(target_path):
        for root, _, files in os.walk(target_path):
            for file in files:
                filename_lower = file.lower()
                dot_ext = os.path.splitext(filename_lower)[1]
                
                is_match = False
                for target_ext in EXTENSIONS[language]:
                    if target_ext.startswith('.'):
                        if dot_ext == target_ext:
                            is_match = True
                            break
                    else:
                        if target_ext in filename_lower:
                            is_match = True
                            break
                
                if is_match:
                    if dot_ext == '.js' and language == 'node':
                        if 'react' in root.lower() or 'component' in root.lower():
                            continue
                    full_path = os.path.normpath(os.path.join(root, file))
                    file_queue.put((full_path, language))

    total_files = file_queue.qsize()
    print(f"{BT}{FG}[+] Framework validation finished indexing. Found {total_files} target source files{S}\n")

    if total_files == 0:
        return

    threads = []
    actual_threads = min(threads_count, total_files)
    
    for _ in range(actual_threads):
        t = threading.Thread(target=worker)
        t.daemon = True
        t.start()
        threads.append(t)
        
    for t in threads:
        t.join()

    print(f"{BT}{FG}[+] Scanning pipeline execution complete{S}\n")


def main_wizard():
    items = list(LANG_MAP.items())

    for i in range(0, len(items), 3):
        row_items = items[i:i+3]
        row_str = "".join([f"[{FY}{idx.zfill(2)}{S}] {name.upper():<15}" for idx, name in row_items])
        print(row_str)
    print("")

    choice = input(f"{BT}{FC}Select target language [1-15] : {S}").strip().lstrip('0')
    if choice not in LANG_MAP:
        print(f"{BT}{FR}[-] Erroneous selector path assigned. Terminating process pipeline{S}")
        sys.exit(1)
        
    selected_lang = LANG_MAP[choice]
    
    dir_input = input(f"{BT}{FC}Enter target directory path   : {S}").strip()
    try:
        valid_dir = validate_target(dir_input)
    except ArgumentTypeError as err:
        print(f"{BT}{FR}{err}{S}")
        sys.exit(1)
        
    thread_input = input(f"{BT}{FC}Enter running processing worker thread limit [Default 4]  : {S}").strip()
    threads_count = int(thread_input) if thread_input.isdigit() else 4
    
    run_scanner(valid_dir, selected_lang, threads_count)


if __name__ == '__main__':
    banner()
    load_signatures()
    
    if len(sys.argv) == 1:
        main_wizard()
    else:
        parser = ArgumentParser(description="LangAudit CLI Overrides Platform Engine Module", formatter_class=RawTextHelpFormatter)
        parser.add_argument('-t', "--threads", help="Assign allocation metrics for structural analysis workers", default=4, type=int, metavar='')
        parser.add_argument('-l', "--language", help="Specify signature target engine context profile", type=str, required=True, choices=list(LANG_MAP.values()), metavar='')
        parser.add_argument('-d', "--dir", help="Target processing system folder structure configuration path", type=validate_target, required=True, metavar='')
        
        args = parser.parse_args()
        run_scanner(args.dir, args.language, args.threads)