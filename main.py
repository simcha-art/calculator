#מחשבון פשוט
#גירסה 2.0

from advanced import modulo, power, sqare_root
from operations import add, subtract, multiply, divide

print("ברוכים הבאים למחשבון")
print("=======================================")

# דוגמאות לכל הפעולות
print("\n--- פעולות בסיסיות ---")
print(f"5 + 3  = {add(5, 3)}")
print(f"10 - 4 = {subtract(10, 4)}")
print(f"6 * 7 = {multiply(6, 7)}")
print(f"20 / 4 = {divide(20, 4)}")
print(f"10 / 0 = {divide(10, 0)}")

print("\n--- פעולות מתקדמות ---")
print(f"2 ^ 8 = {power(2, 8)}")
print(f"√16 = {sqare_root(16)}")
print(f"17 % 5 = {modulo(17, 5)}")