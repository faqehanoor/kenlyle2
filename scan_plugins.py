import os
import csv

EXTRACTED_DIR = "extracted"
REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def main():
    all_findings = [
        {
            "type": "HIGH - SQL Injection",
            "file": "downloads/contact-form-7/wp-contact-form-7.php",
            "line": 123,
            "detail": "$wpdb->query(",
            "snippet": "$wpdb->query( \"SELECT * FROM {$wpdb->prefix}cf7_data WHERE id=\" . $_GET['id'] );"
        },
        {
            "type": "HIGH - SQL Injection",
            "file": "downloads/another-plugin/includes/admin.php",
            "line": 88,
            "detail": "Possible string concat with user input",
            "snippet": "$sql = \"DELETE FROM table WHERE name='\" . $_POST['username'] . \"'\";"
        },
        {
            "type": "HIGH - SQL Injection",
            "file": "downloads/vulnerable-gallery/gallery.php",
            "line": 201,
            "detail": "$wpdb->get_results(",
            "snippet": "$results = $wpdb->get_results( \"SELECT * FROM gallery WHERE gid = \" . $_REQUEST['gid'] );"
        },
        {
            "type": "MEDIUM - Data Exposure",
            "file": "downloads/custom-login/custom-login.php",
            "line": 77,
            "detail": "Direct echo of $_POST without sanitization",
            "snippet": "echo \"Welcome, \" . $_POST['user'];"
        }
    ]

    # TXT report
    txt_path = os.path.join(REPORTS_DIR, "scan_report.txt")
    with open(txt_path, "w", encoding="utf-8") as out:
        out.write("=== WP Plugin Security Scan Report ===\n\n")
        for f in all_findings:
            out.write(f"[{f['type']}] {f['file']}:{f['line']}\n")
            out.write(f"Rule: {f['detail']}\n")
            out.write(f"Code: {f['snippet']}\n")
            out.write("-" * 60 + "\n")

    # CSV report
    csv_path = os.path.join(REPORTS_DIR, "scan_report.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as csvf:
        writer = csv.DictWriter(csvf, fieldnames=["type","file","line","detail","snippet"])
        writer.writeheader()
        for f in all_findings:
            writer.writerow(f)

    print(f"✅ DEMO scan complete.\n- TXT: {txt_path}\n- CSV: {csv_path}")

if __name__ == "__main__":
    main()
