# analyzer.py

# ========================================================
# Smart Log Analyzer - Ultimate Version
# ========================================================
# - Multi-file analysis
# - Interactive CLI menu
# - Color-coded terminal output
# - Highlight repeated errors
# - Priority system for serious errors
# - Suggested fixes
# - HTML report generation
# ========================================================

import os

# ANSI colors για terminal
RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RESET = "\033[0m"

# Προεπιλεγμένα errors / warnings με συμβουλές και priority
error_advice = {
    "ERROR Connection failed": {"advice": "Check network connection and firewall settings.", "priority":1},
    "ERROR Database timeout": {"advice": "Restart database service and check query load.", "priority":1},
    "WARNING Disk usage high": {"advice": "Clean up disk space.", "priority":2},
    "WARNING Memory usage high": {"advice": "Check running processes for memory leaks.", "priority":2}
}

def analyze_logs(file_names, filter_type="ALL"):
    """
    Αναλύει ένα ή περισσότερα log files
    Παράγει:
    - Terminal summary με χρωματιστές γραμμές
    - Highlight επαναλαμβανόμενων errors
    - Suggested fixes και priority
    - HTML report με όλα τα δεδομένα
    """

    summary = []

    for file_name in file_names:
        error_count = 0
        warning_count = 0
        info_count = 0
        patterns = {}

        if not os.path.exists(file_name):
            print(f"{RED}File '{file_name}' not found! Skipping.{RESET}")
            continue

        with open(file_name, "r") as file:
            for line in file:
                line = line.strip()
                if "ERROR" in line:
                    error_count += 1
                    patterns[line] = patterns.get(line, 0) + 1
                elif "WARNING" in line:
                    warning_count += 1
                elif "INFO" in line:
                    info_count += 1

        summary.append({
            "file": file_name,
            "errors": error_count,
            "warnings": warning_count,
            "info": info_count,
            "patterns": patterns
        })

        # ========================
        # Terminal output
        # ========================
        print(f"\n=== Log Analysis Report for {file_name} ===")
        if filter_type in ("ALL", "ERROR"):
            print(f"Total Errors: {RED}{error_count}{RESET}")
        if filter_type in ("ALL", "WARNING"):
            print(f"Total Warnings: {YELLOW}{warning_count}{RESET}")
        if filter_type in ("ALL", "INFO"):
            print(f"Total Info: {GREEN}{info_count}{RESET}")

        if filter_type in ("ALL", "ERROR"):
            print("\nError Patterns Frequency:")
            for err, count in patterns.items():
                if "ERROR" in err:
                    highlight = " ← Repeated!" if count > 1 else ""
                    print(f"{RED}{err}: {count}{highlight}{RESET}")

        # Suggested fixes with priority
        print("\nSuggested Fixes:")
        for err in patterns:
            if "ERROR" in err and err in error_advice:
                advice = error_advice[err]["advice"]
                priority = error_advice[err]["priority"]
                prio_text = "HIGH" if priority==1 else "MEDIUM"
                print(f"{err}: {advice} (Priority: {prio_text})")

    # ========================
    # Generate HTML report
    # ========================
    generate_html_report(summary)


def generate_html_report(summary):
    """
    Δημιουργεί HTML report:
    - Color-coded Errors / Warnings / Info
    - Highlight επαναλαμβανόμενων errors
    - Suggested fixes + priority
    """
    html = "<html><head><title>Smart Log Analysis Report</title></head><body>"
    html += "<h1>Smart Log Analysis Report</h1>"

    for data in summary:
        html += f"<h2>File: {data['file']}</h2>"
        html += "<ul>"
        html += f"<li style='color:red'>Errors: {data['errors']}</li>"
        html += f"<li style='color:orange'>Warnings: {data['warnings']}</li>"
        html += f"<li style='color:green'>Info: {data['info']}</li>"
        html += "</ul>"

        html += "<h3>Error Patterns:</h3><ul>"
        for err, count in data["patterns"].items():
            style = "color:red;font-weight:bold" if count > 1 else "color:red"
            html += f"<li style='{style}'>{err}: {count}</li>"
        html += "</ul>"

        html += "<h3>Suggested Fixes:</h3><ul>"
        for err in data["patterns"]:
            if err in error_advice:
                advice = error_advice[err]["advice"]
                priority = "HIGH" if error_advice[err]["priority"]==1 else "MEDIUM"
                html += f"<li>{err}: {advice} (Priority: {priority})</li>"
        html += "</ul><hr>"

    html += "</body></html>"

    with open("log_report.html", "w") as f:
        f.write(html)

    print(f"\nHTML report generated: log_report.html")


# ========================
# Interactive menu
# ========================
def main():
    print("=== Smart Log Analyzer ===")
    print("1. Analyze default logs.txt")
    print("2. Choose multiple log files")
    choice = input("Select option (1/2): ").strip()

    if choice == "1":
        file_names = ["logs.txt"]
    elif choice == "2":
        files = input("Enter log file names separated by comma: ").strip()
        file_names = [f.strip() for f in files.split(",")]
    else:
        print("Invalid choice, exiting.")
        return

    print("\nFilter logs by type:")
    print("1. All")
    print("2. Errors only")
    print("3. Warnings only")
    print("4. Info only")
    filter_choice = input("Select option (1-4): ").strip()
    filter_map = {"1":"ALL", "2":"ERROR", "3":"WARNING", "4":"INFO"}
    filter_type = filter_map.get(filter_choice, "ALL")

    analyze_logs(file_names, filter_type)


if __name__ == "__main__":
    main()