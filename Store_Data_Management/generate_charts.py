import sqlite3
import pandas as pd # pyright: ignore[reportMissingModuleSource]
import matplotlib.pyplot as plt # pyright: ignore[reportMissingModuleSource]

# ----------------------
# 1. Σύνδεση στη Βάση Δεδομένων
# ----------------------
DB_NAME = 'store.db'
try:
    conn = sqlite3.connect(DB_NAME)
    print(f"Συνδέθηκε επιτυχώς στη βάση δεδομένων: {DB_NAME}")
except sqlite3.Error as e:
    print(f"Σφάλμα σύνδεσης στη βάση: {e}")
    exit()

# ----------------------
# 2. Γράφημα: Συνολική Δαπάνη ανά Πελάτη (Query #6)
# ----------------------
print("Δημιουργία γραφήματος: Συνολική Δαπάνη ανά Πελάτη...")

query_spending = """
SELECT T1.full_name,
       SUM(T3.price * T2.quantity) AS total_spent
FROM Orders AS T2
JOIN Customers AS T1 ON T2.customer_id = T1.id
JOIN Products AS T3 ON T2.product_id = T3.id
GROUP BY T1.id
ORDER BY total_spent DESC;
"""

df_spending = pd.read_sql_query(query_spending, conn)

plt.figure(figsize=(10, 6))
plt.bar(df_spending['full_name'], df_spending['total_spent'], color='skyblue')
plt.xlabel('Πελάτης')
plt.ylabel('Συνολική Δαπάνη (€)')
plt.title('Συνολική Δαπάνη ανά Πελάτη')
plt.xticks(rotation=45, ha='right')
plt.tight_layout() # Προσαρμογή για να χωράνε οι ετικέτες
plt.savefig('customer_spending.png')
plt.close()
print(" -> customer_spending.png δημιουργήθηκε.")

# ----------------------
# 3. Γράφημα: Πιο Δημοφιλές Προϊόν (Query #10 - Αριθμός Παραγγελιών)
# ----------------------
print("Δημιουργία γραφήματος: Δημοτικότητα Προϊόντων...")

query_popularity = """
SELECT T2.name,
       COUNT(T1.product_id) AS total_orders
FROM Orders AS T1
JOIN Products AS T2 ON T1.product_id = T2.id
GROUP BY T2.id
ORDER BY total_orders DESC;
"""

df_popularity = pd.read_sql_query(query_popularity, conn)

# Δημιουργία κυκλικού γραφήματος (Pie Chart) για την οπτικοποίηση της κατανομής
plt.figure(figsize=(8, 8))
plt.pie(df_popularity['total_orders'], labels=df_popularity['name'], autopct='%1.1f%%', startangle=140, wedgeprops={'edgecolor': 'black'})
plt.title('Κατανομή Παραγγελιών ανά Προϊόν')
plt.tight_layout()
plt.savefig('product_popularity_pie.png')
plt.close()
print(" -> product_popularity_pie.png δημιουργήθηκε.")


# ----------------------
# 4. Κλείσιμο Σύνδεσης
# ----------------------
conn.close()
print("Ολοκληρώθηκε η δημιουργία γραφημάτων.")