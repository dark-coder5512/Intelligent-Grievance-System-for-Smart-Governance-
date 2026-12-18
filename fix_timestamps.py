"""
Fix timestamp issue - convert existing UTC timestamps to local time
Run this once to fix existing data in the database
"""
import sqlite3
from datetime import datetime, timedelta

DB_PATH = "grievances.db"

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# Check existing records
c.execute("SELECT id, submitted_at FROM grievances")
records = c.fetchall()

print(f"Found {len(records)} grievances in database")

if len(records) > 0:
    print("\nFixing timestamps to local time (adding 5.5 hours for IST)...")
    
    for record_id, timestamp in records:
        # Parse the UTC timestamp and add 5.5 hours for IST
        dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        local_dt = dt + timedelta(hours=5, minutes=30)
        new_timestamp = local_dt.strftime("%Y-%m-%d %H:%M:%S")
        
        # Update the record
        c.execute("UPDATE grievances SET submitted_at = ? WHERE id = ?", (new_timestamp, record_id))
        print(f"  Record #{record_id}: {timestamp} → {new_timestamp}")
    
    conn.commit()
    print(f"\n✅ Updated {len(records)} records to local time (IST)")
else:
    print("No records to update.")

conn.close()
print("\n✅ Database timestamps fixed!")
