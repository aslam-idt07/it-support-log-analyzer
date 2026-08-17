import os
from collections import Counter

def analyze_logs(file_path):
    target_errors = ['ERROR 404', 'ERROR 500', 'CRITICAL']
    error_counter = Counter()
    extracted_logs = []

    print("Analyzing logs...\n")
    
    try:
        with open(file_path, 'r') as file:
            for line in file:
                for error in target_errors:
                    if error in line:
                        error_counter[error] += 1
                        extracted_logs.append(line.strip())
                        break 
        
        print("========== IT SUPPORT LOG SUMMARY ==========")
        print(f"Total Issues Found: {sum(error_counter.values())}")
        print("--------------------------------------------")
        for error_type, count in error_counter.items():
            print(f"[{error_type}] occurrences: {count}")
        print("============================================\n")

        print("--- Detailed Error Logs ---")
        for log in extracted_logs:
            print(f">> {log}")
            
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the path.")

if __name__ == "__main__":
    analyze_logs("server_log.txt")