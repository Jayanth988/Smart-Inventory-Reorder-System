import csv
from datetime import datetime

# ==========================
# Project Configuration
# ==========================

CSV_FILE = "stock.csv"
REPORT_FILE = "restock_report.csv"
LOG_FILE = "inventory_log.txt"

HEALTHY_MULTIPLIER = 2
CRITICAL_LIMIT = 25


# ==========================
# Project Banner
# ==========================

def show_banner():

    today = datetime.now()

    print("=" * 80)
    print("SMART INVENTORY REORDER ALERT SYSTEM".center(80))
    print("=" * 80)

    print("Loading inventory data...")
    print("Checking warehouse stock levels...")
    print("Generating professional report...\n")

    print("Date :", today.strftime("%d-%m-%Y"))
    print("Time :", today.strftime("%I:%M:%S %p"))

    print("-" * 80)


# ==========================
# Load Inventory
# ==========================

def load_inventory():

    inventory = []

    try:

        with open(CSV_FILE, "r", newline="") as file:

            reader = csv.DictReader(file)

            for line_number, row in enumerate(reader, start=2):

                try:

                    product = {

                        "Item": row["Item"].strip(),
                        "Quantity": int(row["Current_Quantity"]),
                        "Threshold": int(row["Threshold"])

                    }

                    inventory.append(product)

                except (ValueError, KeyError):

                    print(f"Invalid data found at line {line_number}. Row skipped.")

    except FileNotFoundError:

        print("Error : stock.csv file not found.")
        exit()

    return inventory


# ==========================
# Analyse Inventory
# ==========================

def analyse_inventory(inventory):

    report = []

    for product in inventory:

        quantity = product["Quantity"]
        threshold = product["Threshold"]

        if quantity < threshold:

            stock_percent = round((quantity / threshold) * 100, 2)

            if stock_percent <= CRITICAL_LIMIT:
                priority = "Critical"
            else:
                priority = "Low"

            reorder = (threshold * HEALTHY_MULTIPLIER) - quantity

            report.append({

                "Item": product["Item"],
                "Quantity": quantity,
                "Threshold": threshold,
                "StockPercent": stock_percent,
                "Priority": priority,
                "Reorder": reorder

            })

    return report


# ==========================
# Display Report
# ==========================

def display_report(report):

    print()
    print("=" * 80)
    print("RESTOCK REPORT".center(80))
    print("=" * 80)

    if len(report) == 0:

        print("All inventory items are sufficiently stocked.")
        return

    total_units = 0
    critical = 0
    low = 0

    for number, product in enumerate(report, start=1):

        total_units += product["Reorder"]

        if product["Priority"] == "Critical":
            critical += 1
        else:
            low += 1

        print(f"""
Product #{number}

Item Name          : {product['Item']}
Current Quantity   : {product['Quantity']}
Threshold          : {product['Threshold']}
Stock Health       : {product['StockPercent']}%
Priority           : {product['Priority']}
Suggested Reorder  : {product['Reorder']} units

{'-'*70}
""")

    print("=" * 80)
    print("REPORT SUMMARY")
    print("=" * 80)

    print(f"Products Requiring Restock : {len(report)}")
    print(f"Critical Products          : {critical}")
    print(f"Low Priority Products      : {low}")
    print(f"Total Units to Purchase    : {total_units}")


# ==========================
# Export CSV Report
# ==========================

def export_report(report):

    with open(REPORT_FILE, "w", newline="") as file:

        fields = [

            "Item",
            "Quantity",
            "Threshold",
            "StockPercent",
            "Priority",
            "Reorder"

        ]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        writer.writerows(report)


# ==========================
# Create Log File
# ==========================

def create_log(report):

    with open(LOG_FILE, "a") as file:

        file.write("\n")
        file.write("=" * 60 + "\n")
        file.write(str(datetime.now()) + "\n")
        file.write(f"Products Requiring Restock : {len(report)}\n")

        for product in report:

            file.write(

                f"{product['Item']} | "
                f"{product['Priority']} | "
                f"Reorder {product['Reorder']} units\n"

            )


# ==========================
# Simulated Email Alert
# ==========================

def email_alert(report):

    print()
    print("=" * 80)
    print("WAREHOUSE EMAIL ALERT".center(80))
    print("=" * 80)

    print("Subject : Daily Inventory Restock Notification\n")

    print("Dear Warehouse Manager,\n")

    if len(report) == 0:

        print("Great News!")
        print("All inventory items are above their minimum threshold.")

    else:

        print("The following products require replenishment:\n")

        for product in report:

            print(

                f"• {product['Item']} | "
                f"{product['Priority']} | "
                f"Reorder {product['Reorder']} units"

            )

    print("\nRegards")
    print("Inventory Automation System")


# ==========================
# Reflection
# ==========================

def reflection():

    print()
    print("=" * 80)
    print("PROJECT REFLECTION".center(80))
    print("=" * 80)

    print("""
This application automates inventory monitoring by reading stock data
from a CSV file and generating a professional inventory report.

Future Improvements

• Automatic daily execution using Task Scheduler or Cron
• Supplier API integration
• Real email notifications
• Historical inventory analysis
• AI-based demand forecasting
""")


# ==========================
# Inventory Summary
# ==========================

def inventory_summary(inventory, report):

    print()
    print("=" * 80)
    print("INVENTORY SUMMARY".center(80))
    print("=" * 80)

    healthy = len(inventory) - len(report)

    warehouse_health = (healthy / len(inventory)) * 100

    print(f"Total Products          : {len(inventory)}")
    print(f"Need Restocking         : {len(report)}")
    print(f"Healthy Products        : {healthy}")
    print(f"Warehouse Health        : {warehouse_health:.2f}%")

    print()
    print("Files Generated Successfully")
    print("----------------------------")
    print(f"1. {REPORT_FILE}")
    print(f"2. {LOG_FILE}")


# ==========================
# Main Function
# ==========================

def main():

    show_banner()

    inventory = load_inventory()

    report = analyse_inventory(inventory)

    display_report(report)

    export_report(report)

    create_log(report)

    email_alert(report)

    reflection()

    inventory_summary(inventory, report)


# ==========================
# Program Entry
# ==========================

if __name__ == "__main__":
    main()